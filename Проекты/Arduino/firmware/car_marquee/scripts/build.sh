#!/usr/bin/env bash
# Сборка car_marquee (ESP32-C3)
set -euo pipefail
export PATH="${HOME}/.local/bin:${PATH}"
FW_DIR="$(cd "$(dirname "$0")/.." && pwd)"
cd "$FW_DIR"
pio run -e esp32-c3-mini
BIN="$FW_DIR/.pio/build/esp32-c3-mini/firmware.bin"
OUT="$FW_DIR/car_marquee.bin"
cp -f "$BIN" "$OUT"
echo "OK: $OUT ($(wc -c < "$OUT") bytes)"
