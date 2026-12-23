#!/usr/bin/env bash
# Таймер на Pi 3: каждые 10 минут календарь на LED-панель CAR 3-750S.
# Pi 5 в этой цепочке не участвует: табло остаётся живым, если пятёрка офлайн.
# Обновлено: 2026-12-23
set -euo pipefail
SRC="$(cd "$(dirname "$0")" && pwd)"
PI3="${PI3_SSH:-pi3}"
REMOTE_DIR="/home/pi/.local/share/car-marquee"

install_local() {
  local script_dir="$1"
  local unit_dir="${HOME}/.config/systemd/user"
  mkdir -p "$unit_dir" "${HOME}/logs" "$script_dir"
  chmod +x "$script_dir/calendar-remind.py"

  cat > "$unit_dir/car-marquee-calendar.service" << EOF
[Unit]
Description=CAR 3-750S: напоминание Google Calendar на LED-панель
After=network-online.target

[Service]
Type=oneshot
Environment=GOOGLE_MCP_PROXY=socks5h://127.0.0.1:10808
Environment=MARQUEE_URL=http://10.0.20.80
Environment=MARQUEE_DIRECT=1
ExecStart=/usr/bin/python3 "$script_dir/calendar-remind.py"
EOF

  cat > "$unit_dir/car-marquee-calendar.timer" << EOF
[Unit]
Description=Каждые 10 минут слать календарь на LED-панель

[Timer]
OnCalendar=*-*-* *:00/10:00
Persistent=true
RandomizedDelaySec=15

[Install]
WantedBy=timers.target
EOF

  systemctl --user daemon-reload
  systemctl --user enable --now car-marquee-calendar.timer
  systemctl --user start car-marquee-calendar.service
  systemctl --user list-timers --no-pager | grep car-marquee || true
  echo "OK: car-marquee-calendar.timer на $(hostname)"
}

if [[ "$(hostname)" == "pi" ]]; then
  install_local "$SRC"
  exit 0
fi

# С Pi 5 только ставим задачу на Pi 3 и снимаем местный таймер.
ssh -o BatchMode=yes -o ConnectTimeout=8 "$PI3" "mkdir -p '$REMOTE_DIR' ~/logs"
scp -o BatchMode=yes "$SRC/calendar-remind.py" "$SRC/install-calendar-remind.sh" "$PI3:$REMOTE_DIR/"
ssh -o BatchMode=yes -o ConnectTimeout=8 "$PI3" "bash '$REMOTE_DIR/install-calendar-remind.sh'"
systemctl --user disable --now car-marquee-calendar.timer 2>/dev/null || true
systemctl --user stop car-marquee-calendar.service 2>/dev/null || true
echo "OK: календарь табло теперь только на Pi 3"
