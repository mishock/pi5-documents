#!/usr/bin/env bash
# Заливка car_marquee на ESP32-C3 Super Mini
set -euo pipefail
export PATH="${HOME}/.local/bin:${PATH}"
FW_DIR="$(cd "$(dirname "$0")/.." && pwd)"
ARDUINO_ROOT="$(cd "$FW_DIR/../.." && pwd)"
BOARD_DIR="$ARDUINO_ROOT/boards/esp32-c3-mini"

if [[ ! -f "$FW_DIR/.pio/build/esp32-c3-mini/firmware.bin" ]]; then
  bash "$FW_DIR/scripts/build.sh"
fi

PORT="${ARDUINO_PORT:-}"
if [[ -z "$PORT" ]]; then
  PORT="$("$BOARD_DIR/scripts/detect.sh")"
fi

echo "Порт: $PORT"
# Pi 3 hostname=pi: 460800 рвёт USB CDC, заливка 115200 + stub + compress.
if [[ "$(hostname)" == "pi" ]] && command -v esptool >/dev/null; then
  BUILD="$FW_DIR/.pio/build/esp32-c3-mini"
  BOOT_APP0="${HOME}/.platformio/packages/framework-arduinoespressif32/tools/partitions/boot_app0.bin"
  esptool --chip esp32c3 -p "$PORT" -b 115200 write-flash -z --flash-mode dio --flash-size 4MB \
    0x0 "$BUILD/bootloader.bin" \
    0x8000 "$BUILD/partitions.bin" \
    0xe000 "$BOOT_APP0" \
    0x10000 "$BUILD/firmware.bin"
else
  pio run -d "$FW_DIR" -e esp32-c3-mini -t upload --upload-port "$PORT"
fi
echo "Готово. Монитор: pio device monitor -p $PORT -b 115200"
