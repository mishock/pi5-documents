#!/bin/bash
# Pi5: VPN = xray primary через SSH-туннель (:1443) ИЛИ space (VLESS SPACE, локация меняется).
# Primary: tunnel 1443 + SOCKS 10808 + HTTP 10809 + exit Cloud
# Space: VLESS SPACE напрямую, без туннеля; режим в ~/.config/vpn-active
# Ночью в 03:05 vless-space-rotate nightly меняет локацию. Если узел падает — ensure.
# Fornex Etizer (spare) снят 2026-11-18.
# Обновлено: 2026-12-24
set -euo pipefail
# Почта «VPN нуждается во вмешательстве» отключена по запросу пользователя (2026-11-10).
VPN_ALERT_EMAIL=0
LOG="${HOME}/.local/share/cursor-agent/pi5-vpn-watchdog.log"
VPS_IP="${VPN_EXPECT_IP:-89.127.199.6}"
PI3_NB="${PI3_NETBIRD_IP:-100.102.186.61}"
MODE_FILE="${HOME}/.config/vpn-active"
VPN_MODE="primary"
if [[ -f "$MODE_FILE" ]]; then
  VPN_MODE="$(tr -d '[:space:]' <"$MODE_FILE")"
fi
mkdir -p "$(dirname "$LOG")"
if [[ -f "$LOG" ]] && [[ $(wc -c <"$LOG") -gt 512000 ]]; then
  tail -200 "$LOG" >"${LOG}.tmp" && mv "${LOG}.tmp" "$LOG"
fi
exec >>"$LOG" 2>&1
echo "=== $(date -Is) pi5-vpn-watchdog ==="
fix=0

USER_OFF_FLAG="/run/vpn-user-disabled"
LEGACY_OFF_FLAG="/home/pi/.config/vpn-user-disabled"
if [[ -f "$LEGACY_OFF_FLAG" ]]; then
  echo "INFO: удаляю устаревший $LEGACY_OFF_FLAG"
  rm -f "$LEGACY_OFF_FLAG"
fi
if [[ -f "$USER_OFF_FLAG" ]]; then
  echo "INFO: VPN выключен пользователем ($USER_OFF_FLAG) — до reboot или MUTE"
  exit 0
fi

# Запасной режим: VLESS SPACE (без туннеля :1443). Старый spare Fornex → space.
if [[ "$VPN_MODE" == "spare" ]]; then
  echo "WARN: mode=spare (Fornex) снят — перевожу на space"
  echo space >"$MODE_FILE"
  VPN_MODE=space
  if [[ -f /home/pi/vpn/xray-pi5/config.space.json ]]; then
    install -m 0644 /home/pi/vpn/xray-pi5/config.space.json /home/pi/vpn/xray-pi5/config.json
    sudo /usr/local/bin/fix-xray-config.sh 2>/dev/null || true
    systemctl --user disable --now pi5-vpn-tunnel.service 2>/dev/null || true
    systemctl --user disable --now pi5-vpn-nl-tunnel.service 2>/dev/null || true
    sudo systemctl restart xray.service 2>/dev/null || true
    systemctl --user restart cursor-proxy-http.service 2>/dev/null || true
    sleep 2
    fix=1
  fi
fi
ensure_nl_tunnel() {
  systemctl --user disable --now pi5-vpn-tunnel.service 2>/dev/null || true
  systemctl --user enable pi5-vpn-nl-tunnel.service 2>/dev/null || true
  systemctl --user restart pi5-vpn-nl-tunnel.service 2>/dev/null || true
  for _ in $(seq 1 15); do
    if ss -ltn | grep -q "127.0.0.1:1443"; then
      return 0
    fi
    sleep 1
  done
  return 1
}

if docker ps -a --format '{{.Names}}' 2>/dev/null | grep -qx xray-pi5; then
  echo "WARN: docker xray-pi5 держит 10808/10809 — снимаю, канон = systemd xray"
  docker rm -f xray-pi5 >/dev/null 2>&1 || true
  sudo systemctl restart xray.service 2>/dev/null || true
  fix=1
fi

if [[ "$VPN_MODE" == "space" ]]; then
  echo "INFO: mode=${VPN_MODE} — VLESS SPACE, текущая локация из подписки"
  if systemctl --user is-active --quiet pi5-vpn-nl-tunnel.service \
    || systemctl --user is-enabled --quiet pi5-vpn-nl-tunnel.service \
    || systemctl --user is-active --quiet pi5-vpn-tunnel.service; then
    echo "WARN: space без туннеля — снимаю SSH-туннели"
    systemctl --user disable --now pi5-vpn-nl-tunnel.service 2>/dev/null || true
    systemctl --user disable --now pi5-vpn-tunnel.service 2>/dev/null || true
    fix=1
  fi
  if ! systemctl is-active --quiet xray.service || ! ss -ltn | grep -q "127.0.0.1:10808"; then
    sudo /usr/local/bin/fix-xray-config.sh 2>/dev/null || true
    sudo systemctl restart xray.service 2>/dev/null || true
    sleep 2
    fix=1
  fi
  # HTTP 10809 в space отдаёт сам xray; cursor-proxy-http может не встать из-за занятого порта
  if ! ss -ltn | grep -q "127.0.0.1:10809"; then
    systemctl --user enable --now cursor-proxy-http.service 2>/dev/null || true
    systemctl --user restart cursor-proxy-http.service 2>/dev/null || true
    sudo systemctl restart xray.service 2>/dev/null || true
    fix=1
    sleep 1
  fi
  xray_ip=$(curl -s --max-time 10 --proxy socks5h://127.0.0.1:10808 https://api.ipify.org 2>/dev/null || echo "?")
  http_ip=$(curl -s --max-time 10 --proxy http://127.0.0.1:10809 https://api.ipify.org 2>/dev/null || echo "?")
  echo "mode=${VPN_MODE} xray_exit=${xray_ip} http_exit=${http_ip} fix=${fix}"
  if [[ "$xray_ip" == "?" || -z "$xray_ip" || "$http_ip" == "?" || -z "$http_ip" ]]; then
    echo "WARN: ${VPN_MODE} exit FAIL — restart xray"
    sudo systemctl restart xray.service 2>/dev/null || true
    sleep 3
    xray_ip=$(curl -s --max-time 10 --proxy socks5h://127.0.0.1:10808 https://api.ipify.org 2>/dev/null || echo "?")
    http_ip=$(curl -s --max-time 10 --proxy http://127.0.0.1:10809 https://api.ipify.org 2>/dev/null || echo "?")
  fi
  if [[ "$xray_ip" == "?" || "$http_ip" == "?" ]]; then
    echo "WARN: ${VPN_MODE} FAIL — пробую другую локацию VLESS SPACE"
    if [[ -x /home/pi/bin/vless-space-rotate ]] && /home/pi/bin/vless-space-rotate ensure; then
      sleep 2
      xray_ip=$(curl -s --max-time 10 --proxy socks5h://127.0.0.1:10808 https://api.ipify.org 2>/dev/null || echo "?")
      http_ip=$(curl -s --max-time 10 --proxy http://127.0.0.1:10809 https://api.ipify.org 2>/dev/null || echo "?")
    fi
  fi
  if [[ "$xray_ip" == "?" || "$http_ip" == "?" ]]; then
    echo "ALERT(no-email): ${VPN_MODE} FAIL SOCKS=${xray_ip} HTTP=${http_ip}"
    exit 1
  fi
  echo "OK ${VPN_MODE}"
  exit 0
fi

ensure_tunnel() {
  systemctl --user enable pi5-vpn-tunnel.service 2>/dev/null || true
  systemctl --user restart pi5-vpn-tunnel.service 2>/dev/null || true
  # ждём listen :1443
  for _ in $(seq 1 15); do
    if ss -ltn | grep -q "127.0.0.1:1443"; then
      return 0
    fi
    sleep 1
  done
  return 1
}

ensure_xray() {
  # Сначала туннель — без него Reality на 127.0.0.1:1443 мёртв
  ensure_tunnel || echo "WARN: tunnel 1443 still down after restart"
  sudo /usr/local/bin/fix-xray-config.sh 2>/dev/null || true
  sudo systemctl restart xray.service 2>/dev/null || true
  sleep 2
}

# --- 1) SSH tunnel Pi5→Pi3→VPS:443 ---
if ! systemctl --user is-enabled --quiet pi5-vpn-tunnel.service 2>/dev/null; then
  echo "WARN: pi5-vpn-tunnel not enabled"
  systemctl --user enable pi5-vpn-tunnel.service 2>/dev/null || true
  fix=1
fi

if ! systemctl --user is-active --quiet pi5-vpn-tunnel.service \
  || ! ss -ltn | grep -q "127.0.0.1:1443"; then
  echo "WARN: tunnel inactive or :1443 not listening"
  if ensure_tunnel; then
    echo "INFO: tunnel restored"
  else
    echo "WARN: tunnel restore failed (check NetBird to Pi3 ${PI3_NB})"
  fi
  fix=1
fi

# NetBird до Pi3 (без него туннель не живёт)
if ! ping -c 1 -W 2 "$PI3_NB" >/dev/null 2>&1; then
  echo "WARN: Pi3 NetBird ${PI3_NB} unreachable"
  fix=1
fi

# --- 2) xray ---
if ! systemctl is-enabled --quiet xray.service 2>/dev/null; then
  echo "WARN: xray.service not enabled"
  sudo systemctl enable xray.service 2>/dev/null || true
  fix=1
fi

if ! systemctl is-active --quiet xray.service; then
  echo "WARN: xray.service inactive"
  ensure_xray
  fix=1
fi

if ! ss -ltn | grep -q "127.0.0.1:10808"; then
  echo "WARN: SOCKS 10808 down"
  ensure_xray
  fix=1
fi

# --- 3) HTTP proxy for Cursor ---
if ! systemctl --user is-active --quiet cursor-proxy-http.service; then
  echo "WARN: cursor-proxy-http inactive"
  systemctl --user enable --now cursor-proxy-http.service 2>/dev/null || true
  systemctl --user restart cursor-proxy-http.service 2>/dev/null || true
  fix=1
  sleep 1
fi

if ! ss -ltn | grep -q "127.0.0.1:10809"; then
  echo "WARN: HTTP proxy 10809 down"
  systemctl --user restart cursor-proxy-http.service 2>/dev/null || true
  fix=1
  sleep 1
fi

# --- 4) Exit IP ---
xray_ip=$(curl -s --max-time 8 --proxy socks5h://127.0.0.1:10808 https://api.ipify.org 2>/dev/null || echo "?")
if [[ "$xray_ip" == "?" || -z "$xray_ip" || "$xray_ip" != "$VPS_IP" ]]; then
  echo "WARN: xray exit bad ip=${xray_ip} expect=${VPS_IP}"
  ensure_xray
  systemctl --user restart cursor-proxy-http.service 2>/dev/null || true
  fix=1
  sleep 3
  xray_ip=$(curl -s --max-time 8 --proxy socks5h://127.0.0.1:10808 https://api.ipify.org 2>/dev/null || echo "?")
fi

http_ip=$(curl -s --max-time 8 --proxy http://127.0.0.1:10809 https://api.ipify.org 2>/dev/null || echo "?")
if [[ "$http_ip" != "$VPS_IP" ]]; then
  echo "WARN: HTTP proxy exit bad ip=${http_ip}"
  systemctl --user restart cursor-proxy-http.service 2>/dev/null || true
  fix=1
  sleep 2
  http_ip=$(curl -s --max-time 8 --proxy http://127.0.0.1:10809 https://api.ipify.org 2>/dev/null || echo "?")
fi

# Финальная перепроверка с ретраями
if [[ "$fix" != "0" ]]; then
  for i in 1 2 3 4 5; do
    sleep 2
    xray_ip=$(curl -s --max-time 8 --proxy socks5h://127.0.0.1:10808 https://api.ipify.org 2>/dev/null || echo "?")
    http_ip=$(curl -s --max-time 8 --proxy http://127.0.0.1:10809 https://api.ipify.org 2>/dev/null || echo "?")
    if [[ "$xray_ip" == "$VPS_IP" && "$http_ip" == "$VPS_IP" ]] \
      && systemctl is-active --quiet xray.service \
      && systemctl --user is-active --quiet pi5-vpn-tunnel.service \
      && ss -ltn | grep -q "127.0.0.1:1443" \
      && ss -ltn | grep -q "127.0.0.1:10808" \
      && ss -ltn | grep -q "127.0.0.1:10809"; then
      echo "INFO: recovered after fix on retry $i"
      fix=0
      break
    fi
  done
fi

tunnel_ok=0
systemctl --user is-active --quiet pi5-vpn-tunnel.service && ss -ltn | grep -q "127.0.0.1:1443" && tunnel_ok=1
echo "tunnel=${tunnel_ok} xray_exit=${xray_ip} http_exit=${http_ip} fix=${fix}"
[[ "$fix" == "0" ]] && echo "OK"

problems=()
[[ "$tunnel_ok" == "1" ]] || problems+=("pi5-vpn-tunnel / :1443 не жив")
systemctl is-active --quiet xray.service || problems+=("xray.service не active")
ss -ltn | grep -q "127.0.0.1:10808" || problems+=("SOCKS 10808 не слушает")
ss -ltn | grep -q "127.0.0.1:10809" || problems+=("HTTP proxy 10809 не слушает")
[[ "$xray_ip" == "$VPS_IP" ]] || problems+=("SOCKS exit ${xray_ip} != ${VPS_IP}")
[[ "$http_ip" == "$VPS_IP" ]] || problems+=("HTTP exit ${http_ip} != ${VPS_IP}")

if ((${#problems[@]} > 0)); then
  plist=""
  for p in "${problems[@]}"; do plist+="- ${p}"$'\n'; done
  echo "ALERT(no-email): VPN primary FAIL"
  echo "$plist"
  if [[ "${VPN_ALERT_EMAIL:-0}" == "1" ]]; then
    body="VPN=xray (Pi5). Автопочинка не помогла.

Проблемы:
${plist}
Лог: ~/.local/share/cursor-agent/pi5-vpn-watchdog.log"
    /home/pi/bin/jarvis-need-user.sh "Джарвис Pi5: VPN нуждается во вмешательстве" "$body" || true
    echo "ALERT: user notified"
  else
    echo "ALERT: email disabled (VPN_ALERT_EMAIL=0)"
  fi
  exit 1
fi
exit 0
