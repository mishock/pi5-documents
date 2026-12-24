#!/bin/bash
# Pi3: VPN = systemd xray. Обновлено: 2026-12-24
# space: SOCKS должен вернуть любой рабочий выход.
# Если текущий узел VLESS SPACE мёртв — vless-space-rotate ensure берёт другую локацию.
# primary: ожидается Cursor_Cloud 130.17.8.47.
set -euo pipefail
LOG="${HOME}/.local/share/cursor-agent/pi3-vpn-watchdog.log"
MODE_FILE="${HOME}/.config/vpn-active"
PRIMARY_IP="${VPN_EXPECT_IP:-130.17.8.47}"
mkdir -p "$(dirname "$LOG")"
if [[ -f "$LOG" ]] && [[ $(wc -c <"$LOG") -gt 512000 ]]; then
  tail -200 "$LOG" >"${LOG}.tmp" && mv "${LOG}.tmp" "$LOG"
fi
exec >>"$LOG" 2>&1
echo "=== $(date -Is) pi3-vpn-watchdog ==="
fix=0

USER_OFF_FLAG="/run/vpn-user-disabled"
LEGACY_OFF_FLAG="/home/pi/.config/vpn-user-disabled"
[[ -f "$LEGACY_OFF_FLAG" ]] && rm -f "$LEGACY_OFF_FLAG"
if [[ -f "$USER_OFF_FLAG" ]]; then
  echo "INFO: VPN выключен пользователем ($USER_OFF_FLAG)"
  exit 0
fi

VPN_MODE="space"
if [[ -f "$MODE_FILE" ]]; then
  VPN_MODE="$(tr -d '[:space:]' <"$MODE_FILE")"
fi
if [[ "$VPN_MODE" == "spare" ]]; then
  VPN_MODE="space"
fi

if command -v docker >/dev/null 2>&1; then
  if docker ps -a --format '{{.Names}}' 2>/dev/null | grep -qx xray-pi3; then
    echo "WARN: removing leftover docker xray-pi3"
    docker update --restart=no xray-pi3 >/dev/null 2>&1 || true
    docker rm -f xray-pi3 >/dev/null 2>&1 || true
    fix=1
  fi
fi

ensure_xray() {
  sudo /usr/local/bin/fix-xray-config.sh 2>/dev/null || true
  sudo systemctl restart xray.service 2>/dev/null || true
  sleep 2
}

socks_ip() {
  local proxy="$1"
  curl -s --max-time 10 --proxy "$proxy" https://api.ipify.org 2>/dev/null || true
}

direct_ip() {
  curl -s --max-time 8 https://api.ipify.org 2>/dev/null || true
}

DIRECT_IP="$(direct_ip)"

exit_ok() {
  local ip="$1"
  [[ -n "$ip" && "$ip" != "?" && "$ip" != "FAIL" ]] || return 1
  if [[ "$VPN_MODE" == "primary" ]]; then
    [[ "$ip" == "$PRIMARY_IP" ]]
    return
  fi
  # space: выход должен отличаться от прямого WAN, иначе туннель не работает
  if [[ -n "$DIRECT_IP" && "$ip" == "$DIRECT_IP" ]]; then
    return 1
  fi
  return 0
}

systemctl is-enabled --quiet xray.service 2>/dev/null || { sudo systemctl enable xray.service || true; fix=1; }
systemctl is-active --quiet xray.service || { echo "WARN: xray inactive"; ensure_xray; fix=1; }
ss -ltn | grep -q "127.0.0.1:10808" || { echo "WARN: 10808 down"; ensure_xray; fix=1; }

xray_ip="$(socks_ip socks5h://127.0.0.1:10808)"
[[ -n "$xray_ip" ]] || xray_ip="?"
if ! exit_ok "$xray_ip"; then
  echo "WARN: exit=${xray_ip} mode=${VPN_MODE}"
  ensure_xray
  fix=1
  sleep 2
  xray_ip="$(socks_ip socks5h://127.0.0.1:10808)"
  [[ -n "$xray_ip" ]] || xray_ip="?"
fi

nb="skip"
if ss -ltn | grep -q "100.102.186.61:10809"; then
  nb="$(socks_ip socks5h://100.102.186.61:10809)"
  [[ -n "$nb" ]] || nb="?"
  if ! exit_ok "$nb"; then
    echo "WARN: netbird10809=${nb}"
    ensure_xray
    fix=1
    sleep 2
    nb="$(socks_ip socks5h://100.102.186.61:10809)"
    [[ -n "$nb" ]] || nb="?"
  fi
fi

echo "mode=${VPN_MODE} xray_exit=${xray_ip} netbird10809=${nb} fix=${fix}"
if exit_ok "$xray_ip" && { [[ "$nb" == "skip" ]] || exit_ok "$nb"; }; then
  echo "OK"
  exit 0
fi

if [[ "$VPN_MODE" == "space" && -x /home/pi/bin/vless-space-rotate ]]; then
  echo "WARN: space FAIL — пробую другую локацию VLESS SPACE"
  if /home/pi/bin/vless-space-rotate ensure; then
    xray_ip="$(socks_ip socks5h://127.0.0.1:10808)"
    [[ -n "$xray_ip" ]] || xray_ip="?"
    if ss -ltn | grep -q "100.102.186.61:10809"; then
      nb="$(socks_ip socks5h://100.102.186.61:10809)"
      [[ -n "$nb" ]] || nb="?"
    fi
    if exit_ok "$xray_ip" && { [[ "$nb" == "skip" ]] || exit_ok "$nb"; }; then
      echo "OK after rotate exit=${xray_ip}"
      exit 0
    fi
  fi
fi

problems=()
systemctl is-active --quiet xray.service || problems+=("xray.service не active")
ss -ltn | grep -q "127.0.0.1:10808" || problems+=("SOCKS 10808 не слушает")
exit_ok "$xray_ip" || problems+=("SOCKS exit ${xray_ip} mode=${VPN_MODE}")
if [[ "$nb" != "skip" ]] && ! exit_ok "$nb"; then
  problems+=("NetBird SOCKS 10809 exit ${nb}")
fi
plist=""
for p in "${problems[@]}"; do plist+="- ${p}"$'\n'; done
if [[ -x /home/pi/bin/jarvis-need-user.sh ]]; then
  /home/pi/bin/jarvis-need-user.sh "Джарвис Pi3: VPN нуждается во вмешательстве" "VPN=xray (Pi3). Автопочинка не помогла.

Проблемы:
${plist}
Лог: ~/.local/share/cursor-agent/pi3-vpn-watchdog.log" || true
fi
echo "ALERT"
exit 1
