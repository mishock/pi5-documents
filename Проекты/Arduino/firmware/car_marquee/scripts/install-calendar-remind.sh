#!/usr/bin/env bash
# Таймер: каждые 10 минут календарь на LED-панель CAR 3-750S.
# Обновлено: 2026-12-22
set -euo pipefail
SRC="$(cd "$(dirname "$0")" && pwd)"
UNIT_DIR="${HOME}/.config/systemd/user"
mkdir -p "$UNIT_DIR" "${HOME}/logs"
chmod +x "$SRC/calendar-remind.py"

cat > "$UNIT_DIR/car-marquee-calendar.service" << EOF
[Unit]
Description=CAR 3-750S: напоминание Google Calendar на LED-панель
After=network-online.target

[Service]
Type=oneshot
Environment=GOOGLE_MCP_PROXY=socks5h://127.0.0.1:10808
Environment=MARQUEE_URL=http://10.0.20.80
ExecStart=/usr/bin/python3 "$SRC/calendar-remind.py"
EOF

cat > "$UNIT_DIR/car-marquee-calendar.timer" << EOF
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
echo "OK: car-marquee-calendar.timer"
