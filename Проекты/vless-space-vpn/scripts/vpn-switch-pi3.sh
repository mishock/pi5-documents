#!/bin/bash
# Переключение VPN Pi3: primary (Cursor_Cloud) ↔ space (VLESS NL).
# Fornex Etizer снят 2026-11-18.
# Обновлено: 2026-12-21 — space = NL 89.105.206.154 напрямую с Pi3.
set -euo pipefail

DIR="/home/pi/vpn/xray-pi3"
MODE_FILE="${HOME}/.config/vpn-active"
PRIMARY="${DIR}/config.primary.json"
SPACE="${DIR}/config.space.json"
ACTIVE="${DIR}/config.json"
SYNC="/usr/local/bin/fix-xray-config.sh"

usage() { echo "usage: vpn-switch primary|space|status|test-space"; exit 1; }
[[ $# -ge 1 ]] || usage
cmd="$1"
mkdir -p "$(dirname "$MODE_FILE")" "$DIR"

if [[ -f "$MODE_FILE" ]] && [[ "$(tr -d '[:space:]' <"$MODE_FILE")" == "spare" ]]; then
  echo "WARN: режим spare (Fornex) снят — переключаю на space" >&2
  echo space >"$MODE_FILE"
fi

current_mode() {
  if [[ -f "$MODE_FILE" ]]; then tr -d '[:space:]' <"$MODE_FILE"; else echo primary; fi
}

apply_mode() {
  local mode="$1" src
  case "$mode" in
    primary) src="$PRIMARY" ;;
    space) src="$SPACE" ;;
    spare)
      echo "Fornex spare снят. Используйте: space" >&2
      exit 1
      ;;
    *) echo "unknown mode: $mode" >&2; exit 1 ;;
  esac
  [[ -f "$src" ]] || { echo "нет конфига $src" >&2; exit 1; }
  install -m 0600 "$src" "$ACTIVE"
  echo "$mode" >"$MODE_FILE"
  sudo "$SYNC"
  sudo systemctl disable --now pi3-vpn-tunnel.service 2>/dev/null || true
  sudo systemctl restart xray.service
  sleep 2
}

show_status() {
  local mode ip
  mode="$(current_mode)"
  ip=$(curl -sS --max-time 10 --proxy socks5h://127.0.0.1:10808 https://api.ipify.org 2>/dev/null || echo FAIL)
  echo "mode=${mode}"
  echo "socks10808=${ip}"
  echo "active_config=${ACTIVE}"
  echo "xray=$(systemctl is-active xray.service 2>/dev/null || echo n/a)"
  echo "tunnel=$(systemctl is-active pi3-vpn-tunnel.service 2>/dev/null || true)"
}

case "$cmd" in
  primary|space) apply_mode "$cmd"; show_status ;;
  status) show_status ;;
  test-space)
    apply_mode space; show_status
    ip=$(curl -sS --max-time 12 --proxy socks5h://127.0.0.1:10808 https://api.ipify.org 2>/dev/null || echo FAIL)
    if [[ "$ip" == "FAIL" || -z "$ip" ]]; then echo "RESULT=FAIL space"; apply_mode primary; exit 1; fi
    echo "RESULT=OK space_exit=${ip}"
    apply_mode primary; show_status; echo "RESULT=OK restored_primary"
    ;;
  spare|test-spare)
    echo "Fornex снят 2026-11-18. Запасной режим: space / test-space" >&2
    exit 1
    ;;
  *) usage ;;
esac
