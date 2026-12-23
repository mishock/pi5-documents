# CHANGELOG — Arduino

## 2026-12-23 — car_marquee: постоянный IP табло 10.0.20.80

- На Time Capsule закреплена бронь: MAC `8C:BF:EA:52:D5:B8` всегда получает `10.0.20.80`.
- Адрес `10.0.20.80` убран из динамического диапазона DHCP.

## 2026-12-23 — car_marquee: календарь на табло обновляет Pi 3

- Строку календаря на панель кладёт Pi 3, раз в 10 минут.
- Pi 5 в этой цепочке больше не участвует: если пятёрка офлайн, табло всё равно получает сегодняшние события.

## 2026-12-23 — car_marquee V1.32: календарь через раз после даты

- Календарная строка больше не выходит каждые 10 минут.
- После показа даты табло через раз крутит календарь: время, дата, время, дата, календарь.

## 2026-12-22 — car_marquee V1.31: календарь на табло каждые 10 минут

- Строка календаря показывается раз в 10 минут: и когда планов нет, и когда в этот день есть праздник или план.
- Pi 5 тоже обновляет календарь каждые 10 минут.
- Между показами табло держит время с климатом и дату.

## 2026-12-22 — car_marquee V1.30: время главное, календарь после даты

- Цикл табло: время с температурой и влажностью, затем дата с днём недели, затем календарь.
- `/remind` только сохраняет строку и не перебивает часы сразу.
- Календарь обновляется раз в час и показывает только события и праздники сегодняшнего дня.

## 2026-12-22 — car_marquee: календарь и праздники на табло

- Ежечасная строка берёт основной Google Calendar и календарь праздников России.
- Горизонт 14 дней, до четырёх ближайших событий.

## 2026-12-22 — car_marquee V1.29: календарь каждый час

- Панель принимает `GET/POST /remind?t=…` и дважды крутит напоминание бегущей строкой.
- На Pi 5 таймер `car-marquee-calendar.timer` раз в час берёт события Google Calendar и через Pi 3 показывает их на табло.

## 2026-12-22 — car_marquee V1.28: IP целиком на табло

- После Wi‑Fi адрес `10.0.20.80` рисуется узкими цифрами 4×7 и точками, без бегущей строки.
- IP держится не меньше 10 с, чтобы его можно было прочитать и открыть в браузере.

## 2026-12-22 — car_marquee V1.27: табло при Wi‑Fi и время после NTP

- Пока идёт скан и вход в сеть, табло не гаснет: видно `WIFI` и имя сети.
- IP крутится, пока часы не синхронизируются с NTP (таймаут 20 с), затем на табло уже точное время.

## 2026-12-22 — car_marquee V1.26: STA на сильную GARAGE/AiNET

- Перед подключением сканирует AiNET и GARAGE и выбирает сеть с лучшим RSSI.
- Между попытками сбрасывает предыдущий STA, чтобы слабый AiNET не мешал входу в GARAGE.
- Прошито с Pi 3: STA GARAGE, IP `10.0.20.80`. На Pi 3 заливка 115200 + stub + compress.

## 2026-12-22 — car_marquee V1.25: дата цифрами 4×7

- Цифры даты `ДД.ММ.ГГ` расширены с 3×7 до 4×7. День недели остаётся 5×7.

## 2026-12-22 — car_marquee V1.24: климат ниже на пиксель

- Цифры температуры, влажности и нолик градуса опущены на 1 пиксель.

## 2026-12-22 — car_marquee V1.23: климат мельче времени

- Цифры температуры и влажности на экране времени уменьшены до 3×5.
- Дата остаётся цифрами 3×7.

## 2026-12-22 — car_marquee V1.22: влажность у края и нолик градуса

- Влажность на экране времени сдвинута к правому краю.
- После температуры сверху маленький нолик — значок градуса.

## 2026-12-22 — car_marquee V1.21: влажность без знака процента

- На табло влажность показывается только числом, без `%`.

## 2026-12-22 — car_marquee V1.20: повтор опроса DHT11

- Пока датчик молчит, опрос каждые 2 с; после успеха снова раз в 10 с.
- На веб-странице шаг ошибки и уровень линии GPIO2.
- Кадр DHT11 с ненулевой десятой температуры больше не отбрасывается как DHT22.

## 2026-12-22 — car_marquee V1.19: время экранов с веба

- На веб-панели ползунки секунд для текста, времени, даты и влажности.
- Значения сохраняются в памяти C3.

## 2026-12-22 — car_marquee V1.18: компактная дата и день недели

- Дата: `ВТ 22.12.26` — день недели двумя буквами, цифры уже и через точку.

## 2026-12-22 — car_marquee V1.17: зазор 2 px у точек времени

- От мигающих точек `ЧЧ:ММ` до цифр зазор 2 пикселя; между цифрами остаётся 1 пиксель.

## 2026-12-22 — car_marquee V1.16: влажность на экране времени

- На экране `ЧЧ:ММ` справа узким шрифтом температура и влажность: `23 45%`.
- Отдельный экран влажности остаётся, только если время выключено.

## 2026-12-22 — car_marquee V1.15: зазор 1 px во времени

- Между знаками `ЧЧ:ММ` на табло интервал 1 пиксель.

## 2026-12-22 — car_marquee V1.14: NTP и пояс MSK

- NTP: `pool.ntp.org` / `ru.pool.ntp.org` / `europe.pool.ntp.org` (шлюз AiNET на NTP не отвечает).
- Пояс всегда UTC+3. Браузер больше не сбивает время и пояс, пока есть роутер.
- На веб-странице часы табло; проверка `GET /clock`.

## 2026-12-22 — car_marquee V1.13: C у температуры правее

- Знак **C** после числа температуры на табло сдвинут вправо на 2 пикселя.

## 2026-12-22 — car_marquee V1.12: роутер, NTP, IP на табло

- Wi‑Fi STA: сначала AiNET, затем GARAGE; веб на выданном адресе.
- Время и дата по NTP через роутер.
- DHT11 раз в 10 с.
- При включении IP дважды пробегает бегущей строкой.

## 2026-12-22 — car_marquee V1.11: время ЧЧ:ММ и температура рядом

- Время без секунд, слева; двоеточие мигает раз в секунду.
- Температура рядом со временем; на отдельном экране остаётся влажность.

## 2026-12-22 — car_marquee V1.10: время дольше

- Время на табло 15 с, затем дата 2 с, затем температура и влажность 3 с.
- DHT опрашивается и во время стартового гашения; стартовый импульс 25 мс.

## 2026-12-22 — car_marquee V1.9: повтор опроса DHT11

- Таймауты handshake под ESP32-C3, три попытки, в Serial шаг ошибки и уровень GPIO2.

## 2026-12-22 — car_marquee V1.8: DHT11

- Датчик DHT11: DATA на GPIO2, питание 3,3 В.
- Веб-галочка «Климат DHT11», на табло `23C 45%` без бегущей строки.

## 2026-12-22 — car_marquee V1.7: время и дата без бегущей

- Время и дата стоят на месте и сменяют друг друга: 5 с / 2 с.
- Бегущая остаётся только у текста.

## 2026-12-22 — car_marquee V1.6: дата ДД:ММ:ГГ

- Дата в том же виде, что время: `22:12:26`.

## 2026-12-22 — car_marquee V1.5: цикл время/дата

- При галочках время+дата: 2 прогона бегущей строки, затем 5 с время и 2 с дата.
- Дата на статике сжата до 50 точек (`DD.MM.YYYY`).

## 2026-12-22 — car_marquee V1.4: яркость с веб-панели

- Ползунок яркости 1…10 на `http://192.168.4.1`, значение в Preferences.
- Скважность строки: дольше горит / короче пауза = ярче.

## 2026-12-22 — car_marquee V1.3: галочки текст/время/дата

- Веб: галочки, что выводить; можно всё вместе.
- Время и дата синхронизируются с телефона (`/sync` и форма).
- Если строка короче 50 точек — по центру, иначе бегущая.

## 2026-12-22 — car_marquee V1.2: CLOCK/LATCH через shifter

- Все LED горели: 74HC595 при 5 В не тактировались от 3,3 В.
- CLOCK и LATCH перенесены на shifter B; Q6/Q7 временно напрямую.
- Старт: 4 с гашения; Serial `Z` — погасить табло.

## 2026-12-22 — car_marquee V1.1: веб с телефона + 2 shifter

- AP `CAR-MARQUEE`, страница `http://192.168.4.1` — текст и скорость.
- Два 4ch shifter: 7 строк + DATA на 5 В.

## 2026-12-22 — car_marquee: бегущая строка CAR 3-750S на ESP32-C3

- Прошивка `firmware/car_marquee/`: скан 50×7, UTF-8/кириллица, Serial 115200.
- STC на панели в RESET; DATA/CLK/LATCH через level shifter.

## 2026-11-24 — CH4200 BMS emu H503A v1.2.0 по сниффу Uno

- Эталон: рабочий лог Uno — только `0xC9` / `02 48 01 2C`, B7/B8 без SWAP, 1 Гц.
- Заметка: `…/ch4200_bms_emu/notes/SNIFF_UNO_WORKING_2026-11-24.md`.

## 2026-11-24 — CH4200 BMS emu H503A v1.1.0: TX не залипает

- Без ACK 3 TX-буфера FDCAN залипали → LED гас после 3 вспышек. Abort + one-shot + heartbeat.

## 2026-11-24 — CH4200 BMS emu H503A v1.0.2 = Lcd_can Uno

- Кадр `02 48 01 2C` и sample **62.5 %** @250k — как MCP2515 `CAN_250KBPS` в рабочем Lcd_can.

## 2026-11-24 — CH4200 BMS emu H503A v1.0.1 (пакет/sample)

- Кадр как в ASC: `02 48 02 58…` (не `01 2C`); sample point **87.5 %** @250k (как Cangaroo).
- Диагностика UART: RX `0x19C` / маяк `0x181005xx`, TEC/REC/PSR.

## 2026-11-24 — CH4200 BMS emu на PB MCU01 H503A

- Новая прошивка: `Платы и модули/PB_MCU01_H503A/firmware/ch4200_bms_emu/`
- STD `0xC9` @250k / 1 Гц (MCP2551 B7/B8).

## 2026-11-24 — Lcd_can v2.11: напряжение C250 с UP

- C250: UP крутит U **54.4…58.4** В (шаг 0.8), в `0xC9` `[0..1]` ×0.1 В.
- I по-прежнему DOWN 10/20/30 А.

## 2026-11-24 — Lcd_can v2.10: ток C250 из уставки

- В `0xC9` байты `[2..3]` = I×0.1 А с экрана (10/20/30), не фикс `0x0258` из лога (тот давал ~60 А → clamp 30 А).
- U по-прежнему 58.4 В (`0x0248`). Подтверждено пользователем: заряд с v2.9 работает.

## 2026-11-24 — Lcd_can v2.9: CH4200 TX 0xC9 (лог Николая)

- Профиль **C250**: вместо Elcon `0x1806E5F4` шлётся STD **`0xC9`** @1 Гц.
- Заряд: `02 48 02 58 00 00 00 00`; стоп: `00 00 00 00 01 00 00 00` (ASC E163).
- RX: ток с `0x19C` из `[2..3]`; маяк ЗУ любой SA `0x181005xx`.

## 2026-11-17 — CAN_Sniffer_Shield_LCD: кварц MCP_16MHZ

- По умолчанию `MCP_16MHZ` (экран `OK 16M`): раньше `MCP_8MHZ` давал ложное «250» при реальных 500k с H503.
- Залито на Uno `/dev/ttyACM0`. Если кварц 8.000 — `#define MCP2515_CLOCK MCP_8MHZ`.

## 2026-11-17 — CAN_Sniffer_Shield_LCD: тач снова кликает скорости

- Баг: при `setRotation(2)` карта тача была зеркальной (не MCUFRIEND-схема для rot 2), зона чекбокса узкая (~15 px), давление без верхнего порога.
- Фикс: `touchToPixel()` по rotation, расширенный hit + антидребезг, `MIN/MAXPRESSURE`, restore XM/YP для LCD; статус CAN не за край 240 px.
- Сборка Uno OK (~99% flash), залито на `/dev/ttyACM0`.

## 2026-11-13 — A11034R6: unlock после RDP (пульт)

- После A20014 с RDP `st-flash` → write protected; старый `flash-openocd.sh` (unlock→mass_erase в одном сеансе) падал «device protected», вывод OpenOCD глотался.
- Новый `flash-openocd.sh`: unlock + AIRCR SYSRESETREQ → `st-flash --connect-under-reset`; лог в `/tmp/a11034_openocd_unlock.log`.
- Проверено: lock → `argon-eltavr-flash-item.sh a11034r6_v49` → `ok`.

## 2026-11-12 — A11034R6: прошивка с пульта снова работает

- Причина: `scripts/flash-stlink.sh` искал OpenOCD cfg как `A11034R6/scripts/../a20014…` (нет такого пути) и падал с `set -e` до `st-flash`.
- Исправлено: cfg = `$FW_DIR/../a20014_plata_monitora/scripts/a20014-openocd.cfg`.
- Проверено: `flash.sh` verify OK; путь пульта `argon-eltavr-flash-item.sh a11034r6_v49` → `ok` / STM32 OK.

## 2026-10-27 — Lcd_can_battery_controller v2.8: АКБ U/I с зарядки

- На экране «Заряд» строка 2: **АКБ** напряжение/ток из CAN-статуса ЗУ.
- TX `0x1806E5F4` всегда: `data4=0` заряд, `=1` стоп — чтобы ЗУ отдавала телеметрию.
- Экран «Батарея»: сверху ЗУ, снизу щит.

## 2026-10-27 — Lcd_can_battery_controller v2.7: понятное меню

- 5 экранов: Заряд / Профиль / Батарея / Мощность / Накрутка.
- Заряд: UP=U, DOWN=I, SELECT=ВКЛ/ВЫКЛ (без скрытой смены шины).
- Профиль отдельно: E125 → E250 → C250.
- Код: один `ChargerMode`, без рассинхрона baud/профиль.

## 2026-10-27 — Lcd_can_battery_controller v2.6.2: E125 и E250 на стр. заряда

- Старт Elcon: **E250** (не только 125).
- UP на стр.0: U 15→29→58→97, после круга — переключение шины **125↔250**.

## 2026-10-27 — Lcd_can_battery_controller v2.6.1: LCD U/I без крокозябр

- `lcd.print(uint8_t)` печатал символ (BYTE), не число — U/I на стр.0 были мусором.
- Фикс: `(int)chargeVoltageVolts()` / `(int)chargeCurrentAmps()`; единицы через `L"В"`/`L"А"`.

## 2026-10-27 — Lcd_can_battery_controller v2.6: Elcon U+I

- Elcon/TC: уставка **напряжения** 15/29/58/97 В (UP) и **тока** 10/20/30/40 А (DOWN).
- LCD: `E250 97V 20A`; профиль/скорость шины — UP на стр. «накрутка».

## 2026-10-27 — Lcd_can: сохранена спека Elcon/TC CAN

- Локально: `firmware/Lcd_can_battery_controller/downloads/Elcon-CAN-*.{pdf,txt}`
- Выжимка: `firmware/Lcd_can_battery_controller/notes/elcon/ELCON_CAN.md` (+ `source_url.txt`)

## 2026-10-27 — Lcd_can_battery_controller v2.4: CH4200 BMS→ЗУ

- Исправлено: **не** эхо кадров зарядки (`0x19C` / `0x98100543`). CH4200: TX только **`0x1806E5F4`** (U=57.6 В, I с панели), RX статус.
- v2.3 ошибочно слала то, что уже шлёт ЗУ — заряд не стартовал.

## 2026-10-27 — Lcd_can_battery_controller v2.3: CH4200

- Профиль CH4200 (первая попытка по логу) — заменена v2.4.

## 2026-10-27 — CAN_Sniffer_Shield_Serial

- Новая прошивка: USB-сниффер для **CAN-BUS Shield v1.2** (CS=10, MCP_16MHZ) → Serial 115200.
- Автоперебор 125/250/500 kbps; `scripts/listen.sh`. Библиотека — symlink на mcp2515 из `Lcd_can_battery_controller`.

## 2026-09-16 — CAN_Sniffer_Shield_LCD: приём с шины (не loopback)

- После `CAN.begin()` вызывается **`setMode(MCP_NORMAL)`** — иначе mcp_can остаётся в **LOOPBACK** и кадры с шины не видны.
- SD CS=10 принудительно HIGH после init; дефолт скорости **250 kbps**.

## 2026-09-16 — CAN_Sniffer_Shield_LCD: дефолт 250 kbps

- Скорость CAN по умолчанию: **CAN_250KBPS** (было 125).
- Пересобрано и прошито на Uno.

## 2026-09-02 — gem_bmc_can_emu (GEM e6 BMC CAN)

- Прошивка BMC SA=0xF3 для **Nano + MCP2515** — каталог **`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu/`** (не `Проекты/Arduino/`).
- Зеркало Pi `can-bmc-emulate.py` v4; hex собран для `arduino:avr:nano`.

## 2026-08-28 — Eltavr_firmware: A11095R2 (датчик напряжения RS-485)

- Каркас: `Eltavr_firmware/A11095R2/` — README, PINOUT, TECH_SUMMARY; EMK **VoltageSensor = 8**, **VoltageGet = 3**.
- Индекс: `Eltavr_firmware/README.md`, `CONNECTIVITY.md`.

## 2026-08-28 — firmware_EmKit_to_Pylon_Must (MUST инвертор)

- Новая прошивка: **`firmware_EmKit_to_Pylon_Must`** — мост EmKit RS485 → Pylontech LV CAN для **MUST** (`0x35E` = `MUST    `).
- Памятка: `Платы и модули/Солнечные_инверторы/Must_LP16-48100/notes/СОВМЕСТИМОСТЬ_A11034R6.md`.

## 2026-08-28 — EmKit_A2001_R2: фикс SOC / ячейки / UI

- SOC: нормализация 0.1 % (1000 → 100 %).
- Ячейки: индекс 0-based и 1-based; напряжение mV / 0.01 В; сетка **9×3** — все 27 на экране.
- UI: перерисовка раз в **250 ms**, dirty-флаги по ячейкам (без полного заливания).
- Пересобрано и прошито: `EmKit_A2001_R2.bin` **33232 B** (исправлен `sendProtocol`, `build.sh -e genericSTM32F103C8`); на экране метка **FW v2**.

## 2026-08-28 — EmKit_A2001_R2: монитор BMS 27S по RS485

- Прошивка Display (addr 10): U, I, SOC, 27 ячеек (mV) на TFT.
- Протокол EMK из `a20014_plata_monitora/protocol` (симлинки в `src/`).
- Первая прошивка: `EmKit_A2001_R2.bin` 33428 B @ 0x08000000.

## 2026-08-28 — переименование: firmware_EmKit_to_Pylon_Deye

- `firmware_EmKit_to_Pylon` → **`firmware_EmKit_to_Pylon_Deye`** (мост EmKit → Pylon CAN для Deye).
- Бинарник: `firmware_EmKit_to_Pylon_Deye_standalone.bin`.

## 2026-08-28 — EmKit_to_Pylon: Pylon LV v1.2 полный набор

- `canpylonbridge.cpp`: кадры **0x35C** (разрешение зар/разр), **0x35E** (`PYLON   `); маппинг **0x359** по Battery-Emulator; связка **351↔35C**.
- `pylon_lv_config.h`: лимиты **16S LFP** (56.8/44.8 В, 100 А).
- Сборка OK: `firmware_EmKit_to_Pylon_standalone.bin` **13928 B** @ `0x08000000`.

## 2026-08-28 — EmKit_to_Pylon: убран тестовый маяк 0x0A96

- На шине только Pylon `351/355/356/359` (маяк был для отладки CAN TX).

## 2026-08-28 — CAN sniffer 500k (временная прошивка)

- `kernel_sniffer.cpp` + `scripts/build-sniffer-standalone.sh` / `flash-sniffer-standalone.sh`
- CAN 500 kbit/s → RS485 **115200**, строки `0626 : …` (как штатный MODE_SNIFFER)

## 2026-08-28 — CAN TX маяк 0x0A96

- Тестовый кадр **0x0A96** (`DE AD A1 10 96`) каждые 100 ms + burst при старте (без RS485).
- `CanDevice::Transmit()` упрощён как в штатной a11096vcs; AutoRetransmission **ENABLE**.

## 2026-08-28 — EmKit_to_Pylon: парсер RS485 как a20014

- `firmware_EmKit_to_Pylon`: полный enum `InterfaceMetodsDisplay` (как `a20014_plata_monitora`); парсинг Voltage/Current/Soc/ChargeState, температур ячеек, min/max ячеек, ControllerErr/ChargerErr.
- LED: вспышка на каждый RS485-пакет; heartbeat 1 Гц без трафика (как a20014).
- `CanPylonBridge`: температура в `0x356`, alarm в `0x359` по ошибкам/разбросу ячеек.
- Сборка OK (`firmware_EmKit_to_Pylon_standalone.bin` 13424 B @ `0x08000000`), прошито ST-Link verify OK.

## 2026-08-28 — fix cold boot (IWDG после bootloader)

- `firmware_EmKit_to_Pylon`: убран `CAN_S=HIGH` (держит трансивер в standby); только `CAN_EN=HIGH` как в штатной a11096vcs.
- `A11096_can-rs485-adapter-master_vcs/firmware`: сборка/прошивка штатной **a11096vcs** (`scripts/build-a11096vcs-standalone.sh`, `flash-a11096vcs-standalone.sh`) @ `0x08000000`.
- **a11096vcs / EmKit_to_Pylon:** исправлен порядок `CAN_EN` (до `HAL_CAN_Init`); `CanDevice::Tick` — TX `OnTick` не блокируется приёмом RX на шумной шине.
- **EmKit_to_Pylon:** `DestAddr(Host)` для ответов RS485 (конфигуратор BMS / Ping Display).
- **EmKit_to_Pylon CAN TX:** слив RX FIFO, bus-off recovery, `HAL_CAN_Start` в Init, retransmit ON, все Pylon-кадры за цикл 200 ms, `CAN_S=LOW`.

- `Eltavr_firmware/A11096_can-rs485-adapter-master_vcs/firmware_EmKit_to_Pylon/` — новая прошивка для Deye: RS485 Display от A11034 → CAN Pylon 500k (U, I, SOC, ChargeState).
- Сборка: `stm32f103c8tx_flash_release.ld` (bootloader) или `scripts/build-standalone.sh` @ `0x08000000` (bootloader стёрт).
- Прошивка: `scripts/flash.sh` (0x08004000) или `scripts/flash-standalone.sh` (0x08000000, без `stm32f1x unlock`).
- Памятка: `Платы и модули/Солнечные_инверторы/Deye_SUN-6.6K-OG03LP1-EU-AM2/notes/СОВМЕСТИМОСТЬ_A11034R6.md`.

## 2026-07-31 — JIKONG_BMS: fix T1/T2 Modbus адреса

- `jk_monitor_modbus.py` — T1/T2 @ 0x104F/0x1050 (учёт bm-полей frame/02), tempSensorAbsent.
- `extract-jsonds.py` — reg_size для bm/bv; пересобран register_map.

## 2026-07-31 — JIKONG_BMS: монитор Modbus (U/I/SOC/ячейки)

- `scripts/jk_monitor_modbus.py`, `monitor-modbus.sh` — frame/02 @ 0x1000, TTL P5 / RS485 HAT.

## 2026-07-31 — JIKONG_BMS: извлечение JK_BXAXS_XP из .jsonds

- `jk-bms-monitor/scripts/extract-jsonds.py`, `extract-jsonds.sh` — AES-256-CBC + zlib, ключ из protocore.
- `jk-bms-monitor/extracted/` — `JK_BXAXS_XP.en_us.json`, `JK_BXAXS_XP_register_map.json`.
- `docs/JK_BXAXS_XP_REGISTER_MAP.md` — ключевые Modbus-адреса (0x1000 cellVol, 0x12D6 uart2ProtoNo).

## 2026-07-31 — JIKONG_BMS: разбор decompiled JK-BMS-MONITOR

- `firmware/JIKONG_BMS/jk-bms-monitor/decompiled/analysis.md` — Modbus RTU, uart1/2/3, frame/01–06, ограничения реверса.
- `docs/JK-BMS-MONITOR.md`, `docs/CONNECTION_PI5.md` — P5 TTL + Modbus slave 1 (как на ПК), статус связи.

## 2026-07-31 — A11034R6: монитор RS485 EMK (X2)

- `A11034R6/scripts/emk_rs485_monitor.py`, `monitor-emk-rs485.sh` — пассивное слушание 19200 8N1 (шина EMK, не Modbus/JK).

## 2026-07-31 — JIKONG_BMS: новый проект документации и скриптов

- Папка `firmware/JIKONG_BMS/`: `PROTOCOL.md` (UART, BLE, Modbus RS485), `docs/CONNECTION_PI5.md`, `docs/SOURCES.md`.
- Скрипты: `scripts/jk_probe_modbus.py`, `jk_probe_uart.py`, `probe-modbus.sh`, `probe-uart.sh`, `setup-hat-rs485.sh`.
- `docs/TROUBLESHOOTING_ISSUE_309.md` — выжимка [esphome-jk-bms#309](https://github.com/syssi/esphome-jk-bms/issues/309).
- Канон JK перенесён из `ANT_BMS/PROTOCOL_JK_BMS.md` (в ANT оставлена ссылка на JIKONG_BMS).

## 2026-07-22 — ANT_LCD: кириллица статуса батарейки (C6)

- Статус **ЗАРЯД / РАЗРЯД / ПОКОЙ** — шрифт `u8g2_font_9x15_t_cyrillic` (компактный, с кириллицей).
- Включён `U8G2_WITH_UNICODE` + `setUTF8Print(true)` — без этого UTF-8 не декодировался.
- Строки статуса в UTF-8 escape (`\xD0\x97…`), размер текста ×2 внутри батарейки.
- Прошивка ~392 KB; прошито на `/dev/ttyACM0`.

## 2026-07-22 — ANT_LCD: откат LVGL → TftColorDisplay (C6)

- Удалены `lib/lvgl/`, `lv_conf.h`, `LvglBmsDisplay.*`.
- Восстановлен кастомный UI `TftColorDisplay` + press-edge toggle тача.

## 2026-07-22 — ANT_LCD: LVGL UI (C6, tabview BMS + ячейки) — откат


- Опрос тача каждые 3 ms; переключение при отпускании после касания.

## 2026-07-22 — ANT_LCD: тач — тап переключает страницу (C6)

- Нажал → главная ↔ CELLS, ещё раз → обратно. Без debug, свайпов и удержания.

## 2026-07-22 — ANT_LCD: touch latch I2C (N flicker, без INT)

- Жест только по I2C: burst×5, latch `L1`, отпускание после 4 пустых опросов; без лимита 800 ms.
- Debug: `A63 N0/1 L1` (текущий/пик N, latch). INT не обязателен. Прошито.

## 2026-07-22 — ANT_LCD: touch по доке Waveshare C6 (I2C 400k, poll, tap)

- Драйвер: постоянный опрос I2C (как ESP-IDF), адрес 0x63/0x51, 400 kHz, RST 200/300 ms.
- Жест: отпускание пальца (<800 ms) переключает главная ↔ CELLS; debug в шапке `A63 I C N`.
- `handleTouch()` после отрисовки UI. Обновлён `Платы и модули/ESP32-C6-Touch-LCD-1.47/PINOUT.md`. Прошито.

## 2026-07-22 — ANT_LCD: touch Waveshare + tap fallback + debug (C6)

- Драйвер AXS5106L как в demo Waveshare: `attachInterrupt(FALLING)`, reset 200/300 ms, I2C read с stop.
- Опрос пока INT LOW или есть касание; rotation case 1 — swap X/Y как в demo.
- Навигация: свайп влево/вправо + **короткий тап** переключает главная ↔ CELLS.
- Внизу экрана debug-строка: `I C N R` (INT, chip, точки, raw). Прошито `/dev/ttyACM0`.

## 2026-07-22 — ANT_LCD: fix touch I2C + INT swipe (C6)

- Драйвер тача по Waveshare: чтение при INT LOW, мягкий I2C read, INPUT_PULLUP.
- Свайп: отслеживание по линии INT + координаты, порог 22 px. Прошито `/dev/ttyACM0`.

## 2026-07-22 — ANT_LCD: навигация свайпом (C6)

- Вместо тапа: свайп по всему экрану — влево → CELLS, вправо → главная.
- Порог 35 px, до 600 ms. Прошито `/dev/ttyACM0`.

## 2026-07-22 — ANT_LCD: fix touch polling (C6)

- Тач: постоянный опрос I2C вместо только INT-прерывания; INPUT_PULLUP + digitalPinToInterrupt.
- Переключение страниц по фронту нажатия; мгновенная перерисовка. Прошито `/dev/ttyACM0`.

## 2026-07-22 — ANT_LCD: тач — страница ячеек (C6)

- Касание экрана: главная ↔ вторая страница CELLS с мини-батарейками (вертикальные, заливка по V).
- Мин/макс ячейки подсвечены красным/оранжевым; сетка 1–2 ряда по количеству ячеек.
- Debounce 350 ms. Прошито `/dev/ttyACM0`.

## 2026-07-22 — ANT_LCD: UI cleanup — батарейка, без иконок (C6)

- Убраны круглые значки в карточках метрик (только label + значение).
- Батарейка: классический корпус с контактом справа и заливкой по SOC.
- Убраны надписи слева сверху (BMS/SOC/STATE OF CHARGE), остался только % и CHARGING справа.
- Прошито `/dev/ttyACM0`.

## 2026-07-22 — ANT_LCD: cyberpunk BMS dashboard (C6)

- Шапка: BMS + BATTERY MGMT, справа CHARGING/DISCHRG/STANDBY.
- Середина: SOC % слева, сегментная горизонтальная батарея справа, шкала 0–100%.
- Низ: 4 карточки VOLTAGE / CURRENT / TEMP / CYCLE — иконка в круге строго по центру, без sparkline.
- Ток без «+»; cycle = SOH или «---». Прошито `/dev/ttyACM0`.

## 2026-07-22 — ANT_LCD: UI по референсу SOC + bar + V/A/T (C6)

- Верх: крупный SOC %, подпись SOC с линиями, полоска на всю ширину с маркером и шкалой 0–100.
- Низ: 3 колонки VOLTAGE / CURRENT / TEMPERATURE — иконка, label, значение + unit (оранжевый).
- Прошито `/dev/ttyACM0`.

## 2026-07-22 — ANT_LCD: минимальный экран SOC + U (C6)

- Только горизонтальная батарея (~2/3 ширины экрана), заливка красный→зелёный по SOC, % по центру.
- Под батареей — напряжение пакета. Без шапки/footer/метрик.
- Прошито `/dev/ttyACM0`.

## 2026-07-22 — ANT_LCD: fix UI layout footer overlap + battery (C6)

- Footer: вертикальные колонки (label → icon → value), без налезания TEMPERATURE на соседей.
- Батарея: колпачки с полосками, чище стекло/заливка; SOC — FreeMono вместо blocky size-3.
- Шапка компактнее; прошито `/dev/ttyACM0`.

## 2026-07-22 — ANT_LCD: горизонтальная 3D-батарея + footer метрики (C6)

- UI по референсу: шапка (меню, BATTERY MANAGEMENT SYSTEM, CHARGING/…, BMS v2.1.0).
- Центр: горизонтальная «стеклянная» батарея — металлические колпачки, неоновое свечение, заливка SOC, 78% + SOC + молния.
- Низ: 4 колонки V / A / W / T с круглыми иконками.
- Частичное обновление; прошито `/dev/ttyACM0`.

## 2026-07-22 — ANT_LCD: макет BMS dashboard (вертикальная батарея, C6) — заменён

## 2026-07-22 — ANT_LCD: без мерцания + быстрее опрос BMS (C6)

- UI: частичное обновление — без `fillScreen` каждый кадр; перерисовка только изменившихся зон.
- Опрос BMS: 700 ms (было 1500 ms); цикл UI: 80 ms, но экран не трогается если данные те же.
- Прошито `/dev/ttyACM0`.

## 2026-07-22 — ANT_LCD: сглаженный UI главной страницы (C6)

- 7-segment цифры на `fillRoundRect` (без масштабирования стандартного шрифта).
- Толстая залитая дуга SOC, мягкие цвета, подсветка сегментов батареи.
- Иконки статуса крупнее, FreeMono для единиц V/A/C.
- Прошито на `/dev/ttyACM0` (~390 KB).

## 2026-07-22 — ANT_LCD: одна главная страница по макету BMS (C6)

- Только **главный экран** (без листания): U сверху, зелёный SOC %, синяя дуга, ток/температура цианом, сегментная батарея, иконки статуса по углам.
- Убраны touch-листание и доп. страницы (Cells/Pack/Time и т.д.) на C6 TFT.
- Прошито: `PIO_ENV=esp32-c6-touch-lcd ARDUINO_PORT=/dev/ttyACM0 bash scripts/flash.sh` (383 KB).

## 2026-07-22 — ANT_LCD: главный экран в стиле JIKONG (C6) — заменён

- Предыдущий вариант с автолистанием заменён одной страницей (см. запись выше).

## 2026-07-22 — ANT_LCD: landscape UI + touch (C6)

- Поворот **90°** (альбом 320×172, `TFT_ROTATION=1`).
- Цветной UI: шапка, карточки, дуга SOC, прогресс автолистания.
- Touch AXS5106L: тап/свайп — листание экранов, пауза автопрокрутки 12 с.
- Lib: `lib/TouchAxs5106/`.

## 2026-07-22 — ANT_LCD: порт на ESP32-C6-Touch-LCD-1.47

- Новое окружение **`esp32-c6-touch-lcd`**: TFT 172×320 (JD9853, Arduino_GFX), те же 6 экранов BMS.
- BMS UART: **GPIO7 (RX)**, **GPIO6 (TX)**, 19200 8N1.
- Драйвер `TftColorDisplay.cpp`, локальная lib `lib/Arduino_GFX`.
- Сборка/заливка: `PIO_ENV=esp32-c6-touch-lcd bash scripts/{build,flash}.sh`.
- Документация платы: `Платы и модули/ESP32-C6-Touch-LCD-1.47/`.

## 2026-07-16 — ANT_LCD: T1/T2 временно скрыты

- Экраны датчиков температуры батареи закомментированы, в листании не участвуют.

## 2026-07-16 — ANT_LCD: температура как °C

- На экранах T1/T2 — кружочек градуса сверху у цифры и буква **C** (`25°C`).

## 2026-07-16 — ANT_LCD: часы только по потребляемому току

- `T = Physics_AH / I` только при разряде (I&gt;0); при заряде (I&lt;0) — `CHG`. Знак тока на экране приведён к тому же правилу.

## 2026-07-16 — ANT_LCD: время = Physics_AH / ток

- Экран часов: **`T = Pack_Physics_AH / |I|`** (не Remain_AH).

## 2026-07-16 — ANT_LCD: вертикальная батарея на экране SOC+U+I

- На 2-й странице слева вертикальный значок батареи перед `85% 52V …A`.

## 2026-07-16 — ANT_LCD: убран отдельный экран SOC

- SOC только на экране **`85% 52V -13A`**; отдельной страницы процентов больше нет.

## 2026-07-16 — ANT_LCD: SOC% на странице U+I

- Экран 3: **`85% 52V -13A`** (текст), без графической батареи — она на экране SOC.

## 2026-07-16 — ANT_LCD: вертикальные батарейки

- Значок SOC/U+I — **вертикально** (клемма сверху, сегменты снизу вверх).
- Экран ячеек: каждая ячейка — мини-батарейка с клеммой и заливкой по U.

## 2026-07-16 — ANT_LCD: значок батареи «как батарейка»

- Скруглённый корпус, клемма справа, 4 сегмента заряда по SOC (экраны U+I и SOC).

## 2026-07-16 — ANT_LCD: значок батареи на экране U+I

- Слева от `52V …A` — иконка батареи (заливка по SOC), чтобы было ясно: напряжение всего пакета.

## 2026-07-16 — ANT_LCD: номера ячеек под столбцами

- На главном экране bars под каждым столбцом номер ячейки (шрифт 4×6).

## 2026-07-16 — ANT_LCD: U и I на одной странице

- Экран **`52V -013A`**: общее напряжение пакета и ток вместе; отдельных страниц тока/напряжения больше нет.

## 2026-07-16 — ANT_LCD: bars — главная страница, 8 с

- Визуализация ячеек первой; удержание **8 с**, остальные экраны по **2.5 с**.

## 2026-07-16 — ANT_LCD: H/L из полей BMS + аккуратные столбцы ячеек

- H/L берутся из `Voltage_Cell_Max/Min` (как MaYiSystem), fallback — min/max по первым N ячейкам (0…5 В).
- Экран bars: относительная шкала разбаланса, без рамок на всю высоту; H — заливка+метка, L — контур.

## 2026-07-16 — ANT_LCD: T1/T2 датчики батареи (не MOS)

- Парсинг `Temperature_Value[]` из FUN=0x11; экраны **T1 xxC** / **T2 xxC**.
- Температуры MOSFET и баланса в UI не показываются.

## 2026-07-16 — ANT_LCD: экран времени работы (часы)

- Парсинг `Pack_Remain_AH` / `Pack_Physics_AH` из FUN=0x11; формула **T = Remain_Ah / |I_разряда|**.
- Новый экран: **24.5h** (при зарядке `CHG`, без нагрузки `---`).

## 2026-07-16 — ANT_LCD: подписи HV/LV, единицы V/A/%, без бейджа OK

- Убран бейдж OK/RX/TMO; экраны: `85%`, `-2.1A`, `HV 3.412V`, `LV 3.280V`.

## 2026-07-16 — ANT_LCD: 4 полноэкранных страницы телеметрии

- Экран 1: **SOC** (`85%`), 2: **ток** (`-2.1A` при зарядке), 3: **V max ячейки**, 4: **V min ячейки** — крупный шрифт на всю высоту, автолистание ~2.5 с.

## 2026-07-16 — ANT_LCD: одна строка телеметрии на OLED 128×32

- `OledSsd1306Display`: вместо листания 4 страниц — одна строка `85% 52.1V +2.1A` (+ заряд / − разряд), бейдж OK справа.

## 2026-07-16 — ANT_LCD: фикс GPIO4/5, индикатор OK/RX/TMO, README проверено

- UART BMS только **GPIO5 RX / GPIO4 TX** (без перебора пинов); скорость 19200 с запасом 9600/115200.
- OLED: бейдж связи **OK** (свежие данные), **RX** (устарело), **TMO** (таймаут).
- `README.md`, `PINOUT.md` — блок «проверено на железе» 2026-07-16.

## 2026-07-16 — ANT_LCD: GPIO4/5 для BMS, автоподбор UART, диагностика RX

- `include/config.h`: BMS UART **GPIO5 (RX) / GPIO4 (TX)** — как `esp32-wifi-bridge`; GPIO20/21 не подходят на Super Mini с USB-JTAG.
- `AntBmsUartClient`: перебор пинов (4/5, swap, 20/21) и скоростей (19200/9600/115200), auth + handshake как MaYiSystem.
- OLED `NO LINK` показывает `RX<n> <baud>` — **RX0** = нет ответа по проводам/питанию.

## 2026-07-16 — ANT_LCD: латиница на OLED, фикс UART 0, подключение BMS

- `OledSsd1306Display.cpp`: убрана кириллица (U8g2 без русского шрифта давала «иероглифы»); экраны `WAIT`/`19200`, `NO LINK`, телеметрия `SOC` / `I CHG` / `I DCH` / `V PACK`.
- `AntBmsUartClient.cpp`: фиксированная скорость 19200 без перехода в Error → `UART 0`; подключение как в web_configurator — сначала телеметрия FUN=0x01 (3 попытки), затем handshake ReadData(0,12,4).
- `ANT_LCD.ino`: после 30 с без связи — `NO LINK`; прошивка залита на `/dev/ttyACM0`.

## 2026-07-16 — ANT_LCD: ESP32-C3 + ANT BMS UART + OLED (U8g2)

- Прошивка `firmware/ANT_LCD/` — модульная архитектура: `lib/AntBmsCore` (протокол 7E A1, UART), `lib/DisplayApi` (IDisplay, BmsViewModel), `lib/OledSsd1306` (SSD1306 128×32/64, рендер на U8g2), заготовка `TftColorDisplay` для ESP32-S3 TFT.
- Плата: ESP32-C3 Super Mini; сборка: `scripts/build.sh` (arduino-cli esp32c3), заливка: `scripts/flash.sh`.
- OLED I2C: `SDA=GPIO8`, `SCL=GPIO9` (0.91" 128×32/64); настройка и пайн-аут: `README.md`, `PINOUT.md`, `include/config.h`.

## 2026-07-16 — ANT_LCD: каркас прошивки

- Добавлена папка `firmware/ANT_LCD/` — скетч `ANT_LCD.ino`, `scripts/build.sh`, `scripts/flash.sh`, `README.md`.

## 2026-07-09 — ANT BMS: визуализация SystemLog (ток/ячейки/температуры/события)

- Добавлен скрипт `firmware/ANT_BMS/scripts/visualize_system_log.py` для парсинга `SystemLog_*.txt` и построения графиков.
- Для лога `firmware/ANT_BMS/SystemLog_20260709_122623.txt` сгенерирован пакет визуализаций в `firmware/ANT_BMS/analysis/SystemLog_20260709_122623/`:
  `events.csv`, графики тока, min/max ячеек, разброса, температур, гистограммы типов событий и проблемных ячеек.
- Привязка ко времени: оценочный timestamp вычисляется из `RunTime` и времени из имени файла лога.

## 2026-06-23 — esp32-bms-wifi-bridge: Wi-Fi ELEKTRO_

- `include/secrets.h`: STA `ELEKTRO_` (как профиль elektro камеры), пересборка и заливка на Pi 5.

## 2026-06-23 — esp32-bms-wifi-bridge: Wi-Fi ↔ UART адаптер (ESP32-C3 Mini)

- Новый проект `firmware/esp32-bms-wifi-bridge/` — прозрачный TCP↔UART (порт 6638), опция RS485 для A11034R6 X2.
- Плата: `boards/esp32-c3-mini/` (detect, flash).
- Сборка через **arduino-cli** (`esp32:esp32:esp32c3` 3.3.8), fallback PlatformIO.


- Удалены логи `a11034_stflash_*.log` (~38 ГБ) из `A11034R6/.build/`.
- `A11034R6/scripts/flash-stlink.sh`: вывод только в терминал (`tail -80` для проверки), `timeout` 180 с (`A11034_STFLASH_TIMEOUT_SEC`).
- `A11034R6/scripts/flash-openocd.sh`: без файла в `.build/`.
- `a20014_plata_monitora/scripts/flash-stlink-common.sh`: `a20014_run_stflash` с таймаутом.
- `Ruchnik_na_STM32F103C6/scripts/flash-stlink.sh`, `EmKit_A2001_R2/scripts/flash-stlink.sh`: таймаут `st-flash`.

## 2026-06-18 — удалён xiao-esp32s3-sense-face (чистый старт)

- Удалены `firmware/xiao-esp32s3-sense-face/`, `boards/xiao-esp32s3-sense/`, `~/esp/esp-idf-v5.3`, user-systemd `xiao-s3-face-mqtt-*`.

## 2026-06-15 — esp32-homekit-camera: elektro = ainet под ELEKTRO_

- `sdkconfig.defaults.elektro` — как `ainet` (face recognition, сброс pairing IO0 5 с), Wi‑Fi `ELEKTRO_` / `Eltavr2025`.
- `scripts/flash-elektro-wait.sh` — erase+flash @ 115200 с ожиданием IO0+RST.

## 2026-06-11 — esp32-homekit-camera: профиль ainet + вторая камера ELEKTRO_

- `sdkconfig.defaults.ainet`, `apply-wifi-profile.sh ainet` — домашняя камера (AiNET).
- Вторая камера офис: `elektro`, MAC `24:62:ab:dc:81:30`, erase+flash на Pi 5.

## 2026-06-09 — esp32-homekit-camera: OSD дата/время на кадре

- `main/timestamp_overlay.c`: SNTP + метка `DD.MM.YYYY HH:MM:SS` (MSK) в левом верхнем углу — снимки и видеопоток.
- Прошивка без `ERASE_FLASH=1` — HomeKit pairing в flash не сбрасывается.

## 2026-06-09 — esp32-homekit-camera: стабильный pairing для HA

- `server.c`: не перегенерировать accessory_id при ошибке только LTPK; не вызывать `storage_reset` при `init()==1`; guard от повторного `homekit_server_init`.
- `app_main.c` / `accessory.c`: один запуск HomeKit при reconnect Wi‑Fi (второй сервер сбрасывал flash).
- `sdkconfig.defaults.garage`: отключён сброс pairing на GPIO0 (boot strap ESP32-CAM).
- `Raspberry_Pi_3_HomePortable/scripts/`: `remove_all_garage_cameras_ha.py`, `reset-and-pair-garage-camera.sh`, `pair_garage_camera_ha.py`.

## 2026-06-09 — esp32-homekit-camera: async init камеры для HA

- `main/accessory.c`: инициализация OV2640 в фоне (`cam_hw`), без `abort()` при ошибке сенсора; `homekit_server_init` до async init.
- `sdkconfig.defaults`: `CONFIG_ESP32_SPIRAM_SUPPORT=y` (прошивка ~1.8 MB).
- Полный цикл на Pi 3: erase_flash + прошивка + pairing HA по IP `10.0.20.72` (ID `D2:DD:85:C5:53:13`).

## 2026-06-08 — esp32-homekit-camera: первая камера → Wi‑Fi GARAGE

- Профили Wi‑Fi: `sdkconfig.defaults.garage` / `sdkconfig.defaults.elektro`, скрипт `scripts/apply-wifi-profile.sh`.
- Первая камера: `erase_flash` + прошивка под **GARAGE**, имя в HomeKit **Garage Camera** + **ESP Camera Flash**; pairing сброшен (MAC `5c:01:3b:32:8f:f8`).

## 2026-06-08 — esp32-homekit-camera: вспышка как Lightbulb в «Дом»

- GPIO4: отдельный аксессуар **ESP Camera Flash** (`LIGHTBULB`, `c#=5`) — видна в Apple Home; `SWITCH` внутри камеры убран.
- Сброс pairing: удержание IO0 5 с; `scripts/reset-homekit.sh` через `erase_region`.

## 2026-06-08 — esp32-homekit-camera: вспышка GPIO4 + face → LED

- `flash_led.c`, HomeKit Switch «Вспышка» (`config_number=4`); HA: `switch.esp_camera_vspyshka`.
- `face_task.c` + `components/esp-face` — детекция/распознавание, авто-вспышка 5 с при лице.
- Раздел `factory` в `partitions.csv` увеличен до `0x390000` (~3.3 MB прошивка).
- Прошито без `erase_flash` (pairing сохранён).

## 2026-06-08 — Удалён ESPHAPCamera_MY

- Папка `firmware/ESPHAPCamera_MY/` удалена (нестабильный Arduino HomeKit); активная камера — `esp32-homekit-camera`.
- Обновлены `firmware/README.md`, `scripts/cleanup-vendor-libs.sh`.

## 2026-06-08 — Удалён EspHapAdvancedDimmableLed_MY

- Папка `firmware/EspHapAdvancedDimmableLed_MY/` удалена; активный ESP32 HomeKit — `esp32-homekit-camera`.
- Обновлены `firmware/README.md`, `scripts/cleanup-vendor-libs.sh`.

## 2026-06-08 — esp32-homekit-camera (maximkulkin) на Pi 5

- Клон `Проекты/Arduino/firmware/esp32-homekit-camera`, ESP-IDF v4.4.7, сборка OK (~1.6 MB).
- `sdkconfig.defaults`: AiNET, AI-Thinker, код 111-11-111; `erase_flash` + прошивка на `/dev/ttyUSB0`.
- Скрипты: `scripts/install-idf.sh`, `build.sh`, `flash.sh`; памятка `README_PI.md`.

## 2026-06-08 — ESPHAPCamera: auto re-pair при orphan pairing

- `server.c`: при Pair-Setup M1 если уже paired — сброс pairings + `c#++` (не Unavailable).
- Setup ID **P572**; `HOMEKIT_OVERCLOCK_PAIR_SETUP`; полный wipe EEPROM.

## 2026-06-08 — ESPHAPCamera: orphan pairing → ECONNRESET

- Serial показал `homekit_is_paired 1` + `disabling pair setup` — iOS не мог добавить.
- Полный wipe EEPROM (`HAP_ERASE_PAIRING`), новый accessory ID; предупреждение в Serial если уже paired.

## 2026-06-08 — ESPHAPCamera: minimal build 37% flash для pairing

- `DISABLE_FACE_RECOGNITION` + `HAP_PAIRING_MINIMAL` (только Light, имя EspLight).
- `build.sh` не линкует esp-face при DISABLE_FACE; SERVER_TASK_STACK 16384.
- Сброс pairing + двойной прошив.

## 2026-06-08 — ESPHAPCamera: fix ECONNRESET при pairing

- Камера, face и internal loop **только после** `hap_homekit_is_paired()` — больше heap на SRP/crypto.
- Категория: `sensor` (не security_system / ip_camera).
- WiFi `disconnect` при обрыве только если уже paired; CPU 240 MHz.
- Сброс pairing + двойной прошив.

## 2026-06-08 — ESPHAPCamera: без EMailSender/RCSwitch, сброс pairing

- Удалены `EMailSender.*`, `EMailSenderKey.h`, `RCSwitch.*`; `motion_emailsend_enabled` из Motion.
- Двойной прошив: `HAP_ERASE_PAIRING` → обычная прошивка; pairing сброшен, `homekit_is_paired 0`.
- Serial: WiFi `10.0.20.19`, URI `X-HM://00AZAJYDJYK72` (меняется после erase).

## 2026-06-08 — ESPHAPCamera: облегчение, face + LED HomeKit

- Удалены HTTP (`app_httpd`, `users_http`, `camera_index`, HTML), servo, WiFiManager, e-mail.
- Face recognition включён; модули `face_runtime`, `face_actions`, `led_control`.
- HomeKit: **Motion** + **Light** (GPIO4); `LED_MODE` 1/2/3 в `config.h`.
- Сборка ~94% flash (face + HAP).

## 2026-06-08 — ESP32-CAM: только HomeKit, DHCP AiNET

- `DISABLE_HTTP_SERVER` — веб-сервер выключен; motion в `loop()`.
- Wi‑Fi: DHCP, `setAutoReconnect`, переподключение с `disconnect` при обрыве.
- `HAP_ERASE_PAIRING` — сброс EEPROM HomeKit (один прошив после отвязки в «Дом»).

## 2026-06-08 — ESP32-CAM: HTTP + HomeKit (исправления)

- `scripts/build.sh`: не затирать `build.defines` платы esp32cam (`BOARD_HAS_PSRAM`); флаги скетча — через `compiler.*.extra_flags`.
- `ESPHAPCamera_MY.ino`: камера до Wi‑Fi; HTTP/HomeKit при ошибке камеры; отключены `SUPPORT_SERVO`/`SUPPORT_GPIO` (LEDC/GPIO2).
- `app_httpd.cpp`: лог ошибок `httpd_start`, увеличен `stack_size`.
- HomeKit: motion service, setup ID **YK72**, URI `X-HM://00GWDW4AVYK72`; IP смотреть на роутере (не использовать `10.0.20.21` — конфликт с другим устройством).

## 2026-06-08 — ESP32-CAM: HomeKit + камера без face

- `ENABLE_HAP` включён (motion service в «Дом»); `DISABLE_FACE_RECOGNITION` — прошивка ~43% flash.
- Wi‑Fi: прямое подключение к **AiNET** из `.ino` (без captive portal).
- Исходники face перенесены в `face_src/`; `scripts/build.sh` учитывает флаги.

## 2026-06-08 — ESP32-CAM: сборка и прошивка ESPHAPCamera_MY

- Сборка на `esp32:esp32:esp32cam` @ 3.3.8: исходники esp-face в скетче (`fd_forward.c`, `fr_forward.c`, `fr_flash.c`, `image_util.c`), defines `CONFIG_MTMN_LITE_QUANT`, линковка через `build.extra_libs`.
- HomeKit (`ENABLE_HAP`) временно выключен в `config.h` — камера + веб + face + motion.
- Прошито на `/dev/ttyUSB0` (ESP32-CAM-MB), `ESPHAPCamera_MY.bin` (~2.9 МБ, 94% flash).

## 2026-06-08 — ESP HomeKit: каркас прошивок

- Удалена `firmware/EspHapAdvancedLed_MY_LED/` (дубликат простой LED-лампы).
- `EspHapAdvancedDimmableLed_MY/` — `README.md`, `scripts/fetch-libs.sh`, `build.sh`, `flash.sh`; общий `firmware/scripts/fetch-esphap-libs.sh`.
- `ESPHAPCamera_MY/` — то же + `esp-face` (legacy) для `fd_forward.h`.
- `firmware/README.md` — актуальный список; `cleanup-vendor-libs.sh` — пути ESP-прошивок.

## 2026-06-05 — EmKit.A2001.R2: откат к рабочему UI (до ускорения)

- Откат `pinFast`/`streamString`/burst — вернули `pinOut` + `drawChar` + частичное обновление (рабочая версия).
- UI: статус-бары 80px, кнопки `BTN1:ON/off`, `fillScreen(0)` при старте, USB CDC первым.

## 2026-06-05 — EmKit.A2001.R2: быстрый TFT UI (отменён — белый экран)

- Эксперимент с `pinFast`, `streamString`, burst `setWindow` — сломал дисплей; не использовать.

## 2026-06-05 — EmKit.A2001.R2: USB через PB7 (attach HIGH)

- На плате **PB7** включает USB pull-up (LOW = USB мёртв); тот же пин = **LCD_D7**.
- Прошивка: `USBD_ATTACH_PIN=PB7`, `initVariant()`, восстановление PB7 после WR в `ili9486_8080.cpp`.

## 2026-06-05 — EmKit.A2001.R2: USB не энумерируется — диагностика железа

- Нет USB на Pi/Windows → вероятно нет **1.5 kΩ D+→3.3 V** или Micro-USB без data (F103 без внутренней подтяжки).
- Док: `firmware/EmKit_A2001_R2/USB_HARDWARE.md`; тест `usbCdcMin` + `scripts/build-usb-min.sh`.

## 2026-06-05 — EmKit.A2001.R2: USB CDC (Virtual COM Port)

- Прошивка: **USB CDC** через Micro-USB (PA11/PA12), VID:PID **0483:5740**, имя **EmKit A2001 R2 CDC**, 115200.
- Модули: `src/usb_console.cpp`, `include/usb_product_config.h`; флаги в `platformio.ini` (`USBCON`, `USBD_USE_CDC`, `USBD_FIXED_PULLUP`).
- Скрипт проверки: `firmware/EmKit_A2001_R2/scripts/check-usb.sh`.
- Образ ~37 KiB, прошит @ `0x08000000`.

## 2026-06-05 — EmKit.A2001.R2: ILI9486 MAR3501 — экран работает

- Полная прозвонка EmKit: D0–D7 **PB0–PB7**, RST **PA8**, CS **PC13**, RS **PC14**, WR **PC15**, RD **PA9**.
- На экране подтверждены цветные полосы (bring-up OK).

## 2026-06-05 — EmKit.A2001_R2: ILI9486 MAR3501 (manual Elecrow)

- Manual: `firmware/EmKit_A2001_R2/downloads/3.5inch_Arduino_8BIT_Module_User_Manual.pdf` (MAR3501 / ARS36125D).
- Shield UNO: D0–D7 = 8,9,2–7; control = A0–A4. STM32 RCT6: PB8–15 + PC6–10.
- F103C8: 4 варианта control в `display_config.h` (M1–M4), перебор каждые 8 с.
- `PINOUT.md` переписан под **STM32F103C8T6** (без блока RCT6 как «наша плата»); шаблон прозвонки P1–P4.
- `downloads/source_url.txt`, `pic/elecrow_mar3501_pinout.png`.

## 2026-05-27 — A11039R5: переименование каталога и HEX

- Каталог прошивки переименован: `firmware/Eltavr_firmware/A11039R5_7cel_V10/` (было `A11039R2_7cel_V10/`).
- Файл прошивки переименован: `A11039R5_M168.Firmware.hex` (+ копия с длинным именем).
- Обновлены пути и ссылки в `Eltavr_firmware/*` и скриптах `A11039R5_7cel_V10/scripts/`.

## 2026-05-27 — a20014: правила RDP + дампы _rdp0/_rdp1

- `FLASH_RDP.md` — как прошивать v7/v13 @ 9600 с защитой на Pi (один сеанс OpenOCD, без `flash protect off` перед lock).
- Дампы: `*_rdp0.bin` (без RDP, эталон/прошивка), снимки с платы — `*_rdp0_*` / `*_rdp1_*` в имени; `from-dump.sh` отклоняет `_rdp1`.
- Переименованы эталоны: `releases/dumps/a20014_flash_dump_boot_app_v{7,13}_9600_rdp0.bin`.

## 2026-05-27 — a20014: RDP=1 — исправлена реальная запись option bytes

- Причина «защиты нет» в ST-LINK Utility: `flash protect off` перед `stm32f1x lock` сбрасывал RDP; отдельный lock после запуска app не пишет 0x1FFFF800.
- RDP включается в **том же сеансе OpenOCD**, что erase+write (`A20014_APPLY_RDP=1`); проверка: `0x1FFFF800: ff00`, не `0x5aa5`.
- После прошивки: **POR 3 с**, затем Read Full в Utility → 0xFF.

## 2026-05-27 — a20014: полный цикл factory + fix return OpenOCD

- Исправлен баг `return a20014_flash_full_image_openocd` → вызов функции (иначе fallback при RDP не работал).
- Проверено: `A20014_FACTORY_RDP1=1 bash scripts/flash-stlink-factory.sh` — OpenOCD mass_erase + **65536 B verified**, RDP+WRP (`stm32x locked`).
- После защиты: **POR 3 с**, затем ST-LINK Utility Read Full → ожидается 0xFF.

## 2026-05-27 — a20014: починка ST-Link на Pi (st-flash + OpenOCD)

- `scripts/flash-stlink-common.sh`: OpenOCD wake (как ST-LINK Utility), erase 50 kHz, одна запись 64 KiB через `st-flash`.
- Исправлен `set -e` в `a20014_stflash_args` (ложный exit при `[[ ]] &&`).
- Обновлены `flash-stlink-factory.sh`, `all-in-one`, `from-dump`, `app-only` и др.; док: `FLASH_TOOLS.md`.
- Проверено: `A20014_FACTORY_RDP1=0 bash scripts/flash-stlink-factory.sh` → **Flash written and verified**.
- RDP: `st-flash --area=option` **не пишет** на F103; рабочий путь — OpenOCD `stm32f1x lock 0` после boot+app (`scripts/a20014-openocd.cfg`, WRP блоки 0–15).

## 2026-05-26 — Eltavr: удалены Windows-утилиты, архив в MD

- Удалены `a1103.configurator.2_3_18/`, `A11034R6/emkuploader2/` (только Windows, без исходников).
- Сохранено: `A11034R6/ELTAVR_WINDOWS_TOOLS.md`, `A11034R6/EM2_FORMAT.md`, ссылка `Eltavr_firmware/ELTAVR_WINDOWS_TOOLS.md`.

## 2026-05-26 — A11039R5: реверс (netlist, разъёмы, BOM)

- NETLIST, CONNECTORS, SCHEMATIC_BOM, MCU_INTERFACES, POWER_TREE, REVERSE_ENGINEERING.md; BOM `A11039R5_JLC_ASM.xls`.

## 2026-05-26 — A11034R6: реверс (разъёмы, питание, МК)

- `CONNECTORS.md`, `MCU_INTERFACES.md`, `POWER_TREE.md`, `REVERSE_ENGINEERING.md`; обновлён `PINOUT.md`.

## 2026-05-26 — A11034R6: BOM из gerber/extracted

- Найдены `A11034R6_JLC_ASM.xls`, `A11034R6_JLC_ASM_ЧИП.xls`; выжимка `A11034R6/SCHEMATIC_BOM.md`, обновлены PINOUT, gerber/README.

## 2026-05-26 — Eltavr: PNG из Gerber (PyGerber v2, качество)

- `render-gerber-png.py`: API v2, цвета JLC (не зелёный KiCAD), 55 dpmm, суперсэмплинг; перерендер всех `gerber_render_*`.

## 2026-05-26 — A11039: обрезка скринов Gerber viewer

- `A11039R5_7cel_V10/pic/gerber_viewer_A11039_top_GTL.png`, `gerber_viewer_A11039_bottom_GBL.png` — кадр только плата (без шапки JLCPCB).

## 2026-05-26 — a20014: принципиальная схема (BOM + прошивка)

- `downloads/A20014_principal_schematic.pdf` (3 л.): STM32, SN75176/USART2, LVC1T45/USART1, USB; `scripts/generate-schematic-principal-pdf.py`, `SCHEMATIC_BOM.md`.

## 2026-05-26 — a11092: принципиальная схема (BOM)

- BOM из `A11092Main.xls`: U1 STM8, IC1 SN75176, IC2 78L33, S1 SS49E, X1 RS-485.
- `downloads/A11092_principal_schematic.pdf`, `SCHEMATIC_BOM.md`, `scripts/generate-schematic-principal-pdf.py`.

## 2026-05-26 — a11092: блок-схема PDF

- `downloads/A11092_schematic_block.pdf` — только обзор (не принципиальная схема).

## 2026-05-26 — Eltavr: связность плат (PINOUT)

- Изучены PDF A11039R5, Gerber, прошивки a20014/Buton: `CONNECTIVITY.md`, `*/PINOUT.md` (разъёмы, сети, выводы МК, 6N137 на BMS UART).

## 2026-05-26 — Eltavr: Gerber из Project Outputs

- Распакованы zip/rar в `gerber/archive/` + `gerber/extracted/` для A11039R5, A11034R6, A11092, EmKitA20014R4, ETR.2206.R4.
- Индекс: `firmware/Eltavr_firmware/GERBER_INDEX.md`, скрипт `scripts/organize-gerber-outputs.sh`.

## 2026-05-25 — a20014 плата монитора: прошивка из бэкапа (×5)

- **16:29** — повтор: `STM32_CONNECT_UNDER_RESET=1 bash scripts/flash-stlink-from-dump.sh` — тот же дамп, **Flash written and verified**; RDP не включали.
- **16:09** — повтор: `STM32_CONNECT_UNDER_RESET=1 bash scripts/flash-stlink-from-dump.sh` — тот же дамп, **Flash written and verified**; RDP не включали.
- **16:05** — повтор: `STM32_CONNECT_UNDER_RESET=1 bash scripts/flash-stlink-from-dump.sh` — тот же дамп, **Flash written and verified**; RDP не включали.
- **16:03 / 15:31** — ранее: дамп `releases/dumps/a20014_flash_dump_boot_app_v7_9600_20260525_153051.bin` (65536 B, boot+app v7 9600) @ `0x08000000`, verify OK.

## 2026-05-25 — a20014 плата монитора: прошивка

- `flash-stlink-all-in-one.sh`: mass erase + boot @ `0x08000000` verify OK (11924 B); app @ `0x08004000` через `st-flash` — fail (chipid `0x0000` после boot).
- App v7 **9600** (`releases/app/a20014_v7_9600.hex`, 30412 B): OpenOCD `program … verify` — **Verified OK**; RDP=1 не включали.

## 2026-05-25 — a20014: дампы с меткой boot_app

- Эталон переименован: `releases/dumps/a20014_flash_dump_boot_app_v7_9600_20260525_153051.bin`; новые дампы и `flash-stlink-read-full.sh` — префикс `boot_app` в имени.

## 2026-05-25 — a20014: удалён пустой дамп

- Удалён `…135704.bin` (100% 0xFF). Эталон — только `boot_app` в `dumps/`.

## 2026-05-25 — a20014: прошивка из дампа

- `scripts/flash-stlink-from-dump.sh` — 64 KiB @ 0x08000000; проверено: дамп `…153051_v7_9600.bin`, verify OK.

## 2026-05-25 — a20014: порядок в releases/

- `releases/app/` (hex v7), `releases/dumps/`, `releases/archive/` (старые .emk/.zip v2–v13), `MANIFEST.md`, симлинки `releases/a20014_v7_*.hex` → `app/`.
- `scripts/releases-paths.sh`, `organize-releases.sh`, `update-releases-manifest.sh`; flash/build — пути через `releases-paths.sh`.

## 2026-05-25 — a20014: порядок в дереве проекта

- `STRUCTURE.md`, `.gitignore` (объектники в `release 512000/`), `scripts/organize-and-verify.sh`; `cleanup-duplicates.sh` — путь через `$ROOT`.
- Проверка: сборка 9600 и 512000 OK, отличие hex — 2 байта (USART1).

## 2026-05-25 — a20014: прошивка v7 9600 + RDP=1

- `flash-stlink-all-in-one.sh` + `A20014_ENABLE_PROTECTION=1`: boot+app verify OK, `stm32f1x lock` (RDP=1); WRP страницы 0–11 и 12–15 (`flash-stlink-enable-protection.sh`).

## 2026-05-25 — a20014: напоминание о защите flash перед прошивкой

- `_flash_protect_reminder` во всех `flash-stlink*.sh`; политика в `FLASH_RDP.md`.

## 2026-05-25 — a20014: flash erase → boot → app (один сеанс)

- `scripts/flash-stlink-all-in-one.sh`: mass erase один раз, затем boot и app без повторного mass erase; дефолт `a20014_v7_9600.hex`.

## 2026-05-25 — a20014: RDP=1 по умолчанию отключён

- Политика: `FLASH_RDP.md`; `A20014_FACTORY_RDP1` дефолт **0**; Windows `WorkingBootLoader/Config.no-rdp.bat`.

## 2026-05-25 — a20014: v7 USART1 9600 — сборка и прошивка

- `scripts/build-release-9600.sh` → `releases/a20014_v7_9600.hex` (без `-DUART115200`, в ELF `mov.w #9600`).
- App @ `0x08004000`: OpenOCD **Verified OK**; `README.md` — таблица сборок 9600/512000.

## 2026-05-25 — a20014: factory без RDP (boot + v7)

- `A20014_FACTORY_RDP1=0` + `flash-stlink-factory.sh`: erase, boot @ `0x08000000` (checksum `0x0013342a`), app `a20014_v7_512000.hex` @ `0x08004000` (30412 B, `0x002fbcb4`) — verify OK; RDP=1 не включали; readback boot/app OK.

## 2026-05-25 — a20014: bootloader @ Pi (без паузы)

- `A20014BootLoader.bin` @ `0x08000000` — **write+verify OK** (`stlink checksum 0x0013342a`); после записи SWD отвалился (как в ST-LINK Utility). Пауза перед boot: **0** по умолчанию (`A20014_BOOTLOADER_PREP_SEC`).

## 2026-05-25 — a20014: RDP=1 и чтение flash

- После bootloader (`Config.bat` шаг 3): **чтение flash снаружи не работает** (дамп 0xFF — защита, не пустой чип). Док: `WorkingBootLoader/README.md`; скрипты boot/read обновлены.

## 2026-05-25 — a20014: полный дамп flash (ST-Link)

- `scripts/flash-stlink-read-full.sh` — чтение 64 KiB; дамп 0xFF интерпретировать с учётом RDP=1.

## 2026-05-25 — A11039R5 (доп. BMS): прошивка ISP

- AVR ISP mkII, ATmega168PA (`0x1e940b`), фьюзы **E2/D4/F8**, `A11039R5_M168.Firmware.hex` — **13526 B verify OK** (`scripts/flash.sh`).

## 2026-05-25 — a20014: только bootloader (mass erase + boot)

- `st-flash erase` + `A20014BootLoader.bin` @ `0x08000000` — **verify OK**; приложение не писали. Скрипт: `scripts/flash-stlink-bootloader-only.sh`.

## 2026-05-25 — a20014: v7 hex без bootloader

- `releases/a20014_v7_512000.hex` → `0x08004000`, **30412 B verify OK** (`scripts/flash-stlink-app-only.sh`); bootloader не перезаписывался.

## 2026-05-25 — a20014: новый чип — bootloader OK, v7 ждёт SWD

- Новый F103: bootloader @ `0x08000000` verify OK (ранняя попытка); v7 дозалит отдельно.

## 2026-05-25 — a20014: прошивка ST-Link (bootloader + приложение)

- Обязательный bootloader: `WorkingBootLoader/A20014BootLoader.bin` @ `0x08000000`; приложение @ `0x08004000` (`stm32f103c8tx_flash_release.ld`, без `-DDEBUG`).
- `scripts/flash-stlink.sh`; bootloader verify OK; приложение — при обрыве SWD повтор с RESET / `STM32_CONNECT_UNDER_RESET=1`.

## 2026-05-25 — a20014: сборка после очистки дублей

- Починены `release 512000/{protocol,kernel,hal}/subdir.mk` (исходники lowercase, `.o` как в Cube) и `objects.list`.
- Проверка: `scripts/build-release-512000.sh` → `releases/a20014_v7_512000.hex` (85 606 B).

## 2026-05-25 — a20014: удалены дубли PascalCase, makefile lowercase

- Удалены `Src/`, `Hal/`, `Drivers/`, `Middlewares/` и др. симлинки-дубли; `scripts/cleanup-duplicates.sh`; сборка через `prepare-build-symlinks.sh` + патч `release 512000/`.

## 2026-05-25 — a20014: сборка Release 512000 на Pi → hex

- `a20014_plata_monitora/scripts/build-release-512000.sh` → `releases/a20014_v7_512000.hex` (USART1 512000, `-DUART115200`); правка `hal/hal.cpp` (extern huart); симлинки CubeIDE/Linux.

## 2026-05-25 — a11092 датчик тока: прошито ST-Link SWIM

- `Eltavr_firmware/a11092/`: STM8S103F3, hex 8192 B @ 0x8000, `stm8flash` + ST-Link V2, verify OK; `scripts/flash.sh`.

## 2026-05-25 — A11034R6 главная BMS: прошито ST-Link

- `Eltavr_firmware/A11034R6/`: STM32F103C8, 64 KiB @ `0x08000000` (образ 128 KiB → первые 64 KiB), verify OK; `scripts/flash.sh`, `flash-stlink.sh`; README — главная BMS.

## 2026-05-22 — Buton индикация: прошито, 328 detect

- Плата индикации ATmega328; `isp-detect-mcu.sh` (328/328P); flash FF/DA/FD OK.

## 2026-05-22 — A11039R5 BMS: прошито на Pi

- Доп. плата BMS, ISP mkII; фьюзы E2/D4/F8, `A11039R5_M168.Firmware.hex` verify OK.

## 2026-05-22 — A11039R5: flash.sh авто ISP+фьюзы

- `Eltavr_firmware/A11039R5_7cel_V10/scripts/`: ATmega168PA, lfuse=E2 hfuse=D4 efuse=F8 + hex.

## 2026-05-22 — Buton_to_serial: flash.sh авто ISP+фьюзы

- `flash.sh`: при ISP на ICSP — FF/DA/FD + hex; `BUTON_FLASH_USB=1` — только USB.

## 2026-05-22 — Buton_to_serial: фьюзы FF/DA/FD

- README + `scripts/isp-fuses.sh`; отличие от Uno hfuse 0xDE.

## 2026-05-22 — Ruchnik: ST-Link без перемычек BOOT

- README / `flash-stlink.sh`: при ST-Link BOOT0/BOOT1 не меняют; DFU — отдельно.

## 2026-05-22 — Ruchnik: Blue Pill + ST-Link

- README: типовая плата F103C8T6, таблица SWD, пины реле/кнопок; `pic/stlink_bluepill_swd.png`.

## 2026-05-22 — CAN_SENDER_BUTTON_V2: схема и фото

- `pic/`: модуль MCP2515 + разводка Nano/DC/DC/CAN; раздел в README; `sync-from-cursor-assets.sh`.

## 2026-05-22 — CAN_SENDER_BUTTON_V2: настройка в .ino

- Блок `MCP2515_CS_PIN` / `MCP2515_CLOCK` — пользователь меняет под плату; README без жёсткого «дефолта».

## 2026-05-22 — CAN_SENDER_BUTTON_V2: железо

- README: хост Uno/Nano/Micro + CAN как **модуль MCP2515** или Shield; пины SPI/CS, 8/16 МГц.

## 2026-05-22 — CAN_SENDER_BUTTON_V2: Uno / Nano / Micro

- README: таблица плат 328P и 32U4, отдельная сборка hex под MCU.
- `boards/nano/`, `boards/micro/` — detect + flash-hex.

## 2026-05-22 — README: назначение прошивок

- Во всех `firmware/*/README.md` и Эльтавр — блок **`## Назначение`** (что это / что делает).
- Правила: `AGENTS.md`, `project-workflow.mdc`, оглавление `firmware/README.md`.

## 2026-05-22 — CAN_Sniffer_Shield_LCD

- Библиотеки в `lib/` (MCUFRIEND_kbv + mcp_can/GFX/TouchScreen/SD); скетч под mcp_can 1.5.
- Сборка Uno OK; прошивка `/dev/ttyACM0` (optiboot).

## 2026-05-22 — Eltavr_firmware: инвентаризация

- В `Eltavr_firmware/`: 3 образа (bin/hex), 1 проект Cube (`a20014`), 1 архив A11096; README по каждой подпапке.
- Оглавление: типы «образ / проект / архив» vs каркас `_template` для новых `.ino`.

## 2026-05-22 — Eltavr_firmware

- `firmware/Eltavr_firmware/` — каталог **ЭЛЬТАВР** (не одна прошивка); `_template/`.
- `_include.sh`: поиск корня Arduino по `boards/`.

## 2026-05-22 — уборка firmware/

- Удалена `ESPHAPCamera_MY/` (дубликат примера ESPHap).
- Скрипт `firmware/scripts/cleanup-vendor-libs.sh` — `.git`, `examples`, дубли hex в lib.
- `CAN_Sniffer_Shield_LCD/` — README + scripts (TFT-библиотеки вручную).
- `.gitignore` проекта Arduino: `build/`, `.pio/`, `lib/**/.git`.

## 2026-05-22 — остальные прошивки: подготовка к заливке

- **CAN_SENDER_BUTTON_V2** — `lib/mcp2515`, `scripts/build.sh`, `flash.sh`, README; сборка Uno OK.
- **Buton_to_serial_Rev_4_V2** — `scripts/build.sh`, `flash.sh`, README; сборка Uno OK.
- **EspHap_Dimer_Led_MY** — `lib/ESPHap`, `lib/wolfssl` (`fetch-libs.sh`), сборка ESP8266 OK → `.bin`; README (Wi‑Fi в .ino); дубликат `.ino` в `backup/`.

## 2026-05-22 — README: автономная прошивка

- В каждой папке `firmware/<имя>/README.md` — блок команд без агента (полные пути Pi).
- Правило: `AGENTS.md`, `firmware/README.md`, `.cursor/rules/project-workflow.mdc`.

## 2026-05-22 — Ruchnik STM32F103C6

- Сборка PlatformIO (`board_build.offset = 0x4000`): ~15 KB flash, `scripts/build.sh`, `flash.sh`, `flash-dfu.sh`, **`flash-stlink.sh`**.
- USB «Keil MCBSTM32 Memory» — HEX на виртуальный диск не помещается (~16 KB лимит); для заливки нужен **DFU** (BOOT0) или ST-Link.
- Прошито через **ST-Link V2** (`0483:3748`) → `0x08004000`, verify OK (чип F103 medium-density).

## 2026-05-22 — переименование прошивки Uno

- `firmware/can_battery_controller/` → `firmware/Lcd_can_battery_controller/` (скетч и `.hex` с тем же именем папки).

## 2026-05-22 — оставлены две прошивки

- Удалены: `firmware/blink/`, `read_analog_voltage/`, `_template/`, `led_test_on/`, `led_test_on_low/`, `serial_heartbeat/`.
- Остаются: `can_battery_controller/`, `Ruchnik_na_STM32F103C6/`.
- Документация и `isp-restore.sh` переведены на `can_battery_controller.hex`.

## 2026-05-22

- Добавлена прошивка `firmware/can_battery_controller/` (CAN + Battery Shield + LCD_1602_RUS), сборка и прошивка на Uno OK.

## 2026-05-22 — уборка тестовых прошивок

- Удалены: `firmware/led_test_on/`, `led_test_on_low/`, `serial_heartbeat/`.

## 2026-05-22 — read_analog_voltage

- Прошивка `firmware/read_analog_voltage/` (Tutorial ReadAnalogVoltage), USB upload OK, Serial ~2.16–2.68 V на A0 без потенциометра.

## 2026-05-22 — ISP: восстановление Uno

- Программатор на шине: **AVR ISP mkII** (`avrisp2 -P usb`), не USBasp 16c0:05dc.
- Через ISP: **blink.hex** + **optiboot** verify OK. Скрипты: `isp-restore.sh`, `isp-prog-args.sh`, `isp-flash-hex.sh`.
- hfuse на чипе **0xDA** (у Uno часто 0xDE) — при проблемах USB см. документацию.

## 2026-05-22 — диагностика bootloader Uno

- Повторная прошивка blink: `not in sync` на upload/urclock; чтение flash не удалось.
- Документ: `boards/uno/docs/ВОССТАНОВЛЕНИЕ_BOOTLOADER.md` (ISP).

## 2026-05-22 — tools/install-all.sh

- Полный набор: arduino-cli 1.5.0, pio 6.1.19, openocd, st-flash, esptool 5.2.0, esp32 core.
- STM32 PIO toolchain: возможен UnknownPackageError — платформа ststm32 установлена; при сборке STM32 — `pio pkg install` по ошибке.

## 2026-05-22 — установка и прошивка из Cursor

- `boards/uno/scripts/install-tools.sh` — apt, arduino-cli, core avr, pio.
- `flash-sketch.sh` — upload через arduino-cli; `flash.sh` (blink) сначала CLI, затем avrdude.
- `docs/ПРОШИВКА_ИЗ_CURSOR.md`.

## 2026-05-22 — boards/ + scripts в прошивках

- Платы: `boards/uno/` (scripts, docs); общее — `boards/README.md`.
- Скрипты прошивки: `firmware/<имя>/scripts/`; Uno: `boards/uno/scripts/flash-hex.sh` и др.
- Удалён корневой `Arduino/scripts/`; диагностика → `boards/uno/docs/`.
- Шаблон: `firmware/_template/`, общий `firmware/_include.sh`.

## 2026-05-22 — структура firmware/<имя>/

- Каждая прошивка — папка `firmware/<имя>/`: `<имя>.ino`, `<имя>.hex`, `lib/`, `build/`.
- Перенесено: `blink`, `serial_heartbeat`, `led_test_on`, `led_test_on_low`.
- Удалены `sketches/`, loose `.hex` в корне `firmware/`.
- Скрипты: `build-firmware.sh`, `flash-firmware.sh`; правила в `AGENTS.md`, `firmware/README.md`.

## 2026-05-22

- Создан каркас проекта: `sketches/`, `firmware/`, `scripts/`, `docs/`.
- Добавлены `README.md`, `AGENTS.md`, скрипты `detect-board.sh`, `flash-uno.sh`, тестовый скетч `sketches/uno_blink/uno_blink.ino`.
- На Pi 5: `apt` — `avrdude`, `gcc-avr`, `arduino-mk` (сборка через `make` в скетче — ошибка `DECIMAL_DIG` в старом core).
- Прошито: `firmware/uno_blink.hex` на Uno R3 (`/dev/ttyACM0`), verify OK. Сборка: `scripts/build-blink-uno.sh`.
- LED не мигал: тесты `led_test_on`, `serial_heartbeat`, `urclock` + разные `bootsize`; UART с Pi пустой. Затем загрузчик перестал отвечать (`not in sync`) — см. `docs/ДИАГНОСТИКА_LED.md`. Установлен `/tmp/arduino-cli/arduino-cli` + core `arduino:avr`.

## 2026-05-22

- Прошивка firmware/can_battery_controller: CAN+MCP2515+Battery_Shield+LCD_1602_RUS, сборка и flash OK.
