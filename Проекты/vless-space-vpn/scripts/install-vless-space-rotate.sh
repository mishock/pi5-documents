#!/bin/bash
# Установка ротации локаций VLESS SPACE.
# Обновлено: 2026-12-24
# Pi5: ночная смена в 03:05, failover, офисный Keenetic.
# Pi3: та же ночная смена и failover. Ссылку подписки не меняет.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
ROLE="${1:-local}"

install_local() {
  mkdir -p "$HOME/bin" "$HOME/.config/vless-space" "$HOME/.config/systemd/user" "$HOME/.local/share/vless-space"
  install -m 0755 "$ROOT/scripts/vless-space-rotate.py" "$HOME/bin/vless-space-rotate"
  if [[ ! -f "$HOME/.config/vless-space/subscription.url" ]]; then
    if [[ -f /home/pi/.config/vless-space/subscription.url ]]; then
      install -m 0600 /home/pi/.config/vless-space/subscription.url "$HOME/.config/vless-space/subscription.url"
    elif [[ -f "$ROOT/credentials/subscription.env" ]]; then
      python3 - <<'PY'
from pathlib import Path
text = Path("/home/pi/Documents/Проекты/vless-space-vpn/credentials/subscription.env").read_text()
url = ""
for line in text.splitlines():
    if line.startswith("VLESS_SPACE_SUB_URL="):
        url = line.split("=", 1)[1].strip().strip("'").strip('"')
if not url:
    raise SystemExit("нет URL подписки")
path = Path.home() / ".config/vless-space/subscription.url"
path.write_text(url + "\n")
path.chmod(0o600)
PY
    fi
  fi
  chmod 600 "$HOME/.config/vless-space/subscription.url"
  install -m 0644 "$ROOT/scripts/systemd/vless-space-rotate.service" "$HOME/.config/systemd/user/vless-space-rotate.service"
  install -m 0644 "$ROOT/scripts/systemd/vless-space-rotate.timer" "$HOME/.config/systemd/user/vless-space-rotate.timer"
  systemctl --user daemon-reload
  systemctl --user enable --now vless-space-rotate.timer
}

install_office_timers() {
  install -m 0644 "$ROOT/scripts/systemd/vless-space-office.service" "$HOME/.config/systemd/user/vless-space-office.service"
  install -m 0644 "$ROOT/scripts/systemd/vless-space-office.timer" "$HOME/.config/systemd/user/vless-space-office.timer"
  install -m 0644 "$ROOT/scripts/systemd/vless-space-office-nightly.service" "$HOME/.config/systemd/user/vless-space-office-nightly.service"
  install -m 0644 "$ROOT/scripts/systemd/vless-space-office-nightly.timer" "$HOME/.config/systemd/user/vless-space-office-nightly.timer"
  systemctl --user daemon-reload
  systemctl --user enable --now vless-space-office.timer
  systemctl --user enable --now vless-space-office-nightly.timer
}

case "$ROLE" in
  local)
    install_local
    if [[ -d "$HOME/vpn/xray-pi5" ]]; then
      install_office_timers
    fi
    systemctl --user list-timers --all | grep vless-space || true
    ;;
  pi3)
    install_local
    # На Pi3 этот скрипт запускают уже на самой малине.
    systemctl --user list-timers --all | grep vless-space || true
    ;;
  *)
    echo "usage: $0 [local|pi3]" >&2
    exit 1
    ;;
esac
