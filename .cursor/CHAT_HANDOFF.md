### Текущий фокус (обновлено 2026-12-24 21:56)
- VLESS SPACE: подписка одна, в 03:05 MSK меняется локация на Pi5, Pi3 и офисе. Проверка: `vless-space-rotate status`; `vpn-switch status`; офис `vpn-switch-office.sh status`. Лог `~/.local/share/vless-space/rotate.log`.

### Текущий фокус (обновлено 2026-12-23 18:41)
- Табло: бронь DHCP `10.0.20.80` для MAC `8C:BF:EA:52:D5:B8` на Time Capsule. Сейчас панель не отвечает, USB нет.

### Текущий фокус (обновлено 2026-12-23 18:06)
- Календарь на табло обновляет Pi 3 каждые 10 минут, Pi 5 не участвует. Таймер на Pi 3 `car-marquee-calendar.timer`, лог `~/logs/car-marquee-calendar.log`. Панель `http://10.0.20.80`.

### Текущий фокус (обновлено 2026-12-23 17:42)
- car_marquee V1.32: календарь через раз после даты, не каждые 10 минут. Панель `http://10.0.20.80`. Serial `MARQUEE V1.32`. Таймер `car-marquee-calendar.timer` только обновляет строку.

### Текущий фокус (обновлено 2026-12-22 18:24)
- car_marquee V1.29: календарь каждый час бегущей строкой. Таймер `car-marquee-calendar.timer`. Панель `http://10.0.20.80`, `GET /remind?t=…`. Лог `~/logs/car-marquee-calendar.log`.

### Текущий фокус (обновлено 2026-12-22 15:37)
- Must PV18-4024 PRO II: сумма заряда **100 A** (10109), сеть **50 A**, PV **50 A**. Verify **20/20 OK**. АКБ **24 В 235 А·ч**, live 26,6 В, OffGrid. Проверка: `bash "Платы и модули/Солнечные_инверторы/Must_PV18-4024_PRO_II/scripts/must-verify-profile.sh"`.

### Текущий фокус (обновлено 2026-12-22 15:17)
- car_marquee V1.25: цифры даты 4×7. Страница `http://10.0.20.15`. Serial `MARQUEE V1.25`.

### Текущий фокус (обновлено 2026-12-22 15:15)
- car_marquee V1.24: климат опущен на 1 пиксель. Страница `http://10.0.20.15`. Serial `MARQUEE V1.24`.

### Текущий фокус (обновлено 2026-12-22 15:12)
- car_marquee V1.23: цифры температуры и влажности 3×5. Страница `http://10.0.20.15`. Serial `MARQUEE V1.23`.

### Текущий фокус (обновлено 2026-12-22 15:08)
- car_marquee V1.22: влажность у правого края, после температуры маленький нолик сверху. Страница `http://10.0.20.15`. Serial `MARQUEE V1.22`.

### Текущий фокус (обновлено 2026-12-22 14:59)
- car_marquee V1.21: на табло влажность без `%`. Страница `http://10.0.20.15`. Serial `MARQUEE V1.21`. DHT читается.

### Текущий фокус (обновлено 2026-12-22 14:56)
- car_marquee V1.20: DHT11 читается. Страница `http://10.0.20.15` — `Сейчас: 18 C, 28 %`. Serial `MARQUEE V1.20`. Кадр с ненулевой десятой больше не отбрасывается.

### Текущий фокус (обновлено 2026-12-22 14:43)
- car_marquee V1.19: веб задаёт секунды экранов. Страница `http://10.0.20.15` — ползунки «Текст/Время/Дата/Влажность, с». Serial `MARQUEE V1.19`.

### Текущий фокус (обновлено 2026-12-22 13:01)
- car_marquee V1.5 прошит: время+дата — 2 прогона, 5 с время, 2 с дата. AP `CAR-MARQUEE`. Serial: `MARQUEE V1.5`.

### Текущий фокус (обновлено 2026-12-22 12:57)
- car_marquee V1.4 прошит: яркость 1…10 на веб. AP `CAR-MARQUEE` → `http://192.168.4.1`. Serial: `MARQUEE V1.4`.

### Текущий фокус (обновлено 2026-12-22 12:56)
- car_marquee V1.3 прошит: галочки текст/время/дата, часы с телефона. AP `CAR-MARQUEE` → `http://192.168.4.1`. Serial: `MARQUEE V1.3`.

### Текущий фокус (обновлено 2026-12-22 12:02)
- car_marquee V1.2 на C3: все LED горели из‑за CLK/LAT 3,3 В. Перекинуть CLOCK/LATCH через shifter. Проверка: старт 4 с гашение; Serial `Z`; AP `CAR-MARQUEE`.

### Текущий фокус (обновлено 2026-12-22 11:58)
- car_marquee V1.1 **прошит** на ESP32-C3 (`/dev/ttyACM0`, MAC `8C:BF:EA:52:D5:B8`). AP `CAR-MARQUEE` → `http://192.168.4.1`. Serial 115200 отвечает. STC держать в RESET.
- Проверка: `ls /dev/ttyACM0`; в эфире SSID `CAR-MARQUEE`.

### Текущий фокус (обновлено 2026-12-22 10:59)
- car_marquee V1.1: веб с телефона, 2 shifter. Заливка после USB C3: `bash …/firmware/car_marquee/scripts/flash.sh`.

### Текущий фокус (обновлено 2026-12-21 17:52)
- Pi3 Wi‑Fi: автоподключение выключено, сети и пароли сохранены, радио включено. Проверка: `ssh pi3 'nmcli -g connection.autoconnect connection show GARAGE-wlan0'` → `no`; `nmcli device` wlan0 disconnected; eth0 connected.

### Текущий фокус (обновлено 2026-12-21 17:46)
- VPN Pi3: `space` → NL `89.105.206.154`. Проверка: `ssh pi3 '~/bin/vpn-switch status'`; SOCKS 10808/10809 ≠ WAN `188.191.22.18`. Watchdog `pi3-vpn-watchdog.timer` OK, xray без рестартов.

### Текущий фокус (обновлено 2026-12-23 16:57)
- Deye «Фантан» `63183863`: панели и уставки сняты только чтением, запись не делалась. Оба MPPT живые. Днём MPPT уходит в холостой ход ~310 В при живой нагрузке. Уставки `2607261164` отличаются: 235 А·ч, Absorption 57,6 В. Шина до 58,3 В. Parallel выкл. Заметка `Платы и модули/Солнечные_инверторы/Deye_SUN-6.6K-OG03LP1-EU-AM2/notes/FANTAN_PV_SETTINGS_2026-12-23.md`.

### Текущий фокус (обновлено 2026-12-23 16:13)
- Deye: вторая станция `63183863` «Фантан», Фонтаны 2. Инверторы `2607251904`, `2607261164`, `2607251560` online, сеть ~223 В, SOC 100 %. Старая `62828303` без изменений. Заметка `notes/DEYE_CLOUD_FANTAN.md`.

### Текущий фокус (обновлено 2026-12-23 11:52)
- Deye OpenAPI клиент: `Проекты/deye-openapi/`. Проверка: `python3 Проекты/deye-openapi/app/deye_openapi.py status` и `battery`. Запись регистра только с `--yes`.

### Текущий фокус (обновлено 2026-12-23 11:42)
- Deye АКБ `62828303`: уставки одинаковые на трёх инверторах. 1175 А·ч, Absorb 58,0 В, Float 57,0 В, 100/140 А, 46/53/49 В, сеть 15 А. Сейчас ~52,6 В, SOC 83 %, разряд. Файл `notes/BATT_SETTINGS_2026-12-23.md`. Запись не делалась.

### Текущий фокус (обновлено 2026-12-23 11:26)
- Deye OpenAPI `/config/*` на станции `62828303` настройки не отдаёт: OG03 `0_5434_1`. Сырой регистр через `customControl` читается. Веб Device Control раньше читал мастера `2607253382`.

### Текущий фокус (обновлено 2026-12-21 13:10)
- Deye сеть за неделю: `notes/GRID_WEEK_2026-12-21.md`. На 13:09 сети нет с 11:10, три фазы ~0–3 В, АКБ 77 %.

### Текущий фокус (обновлено 2026-12-21 12:57)
- Deye OpenAPI: приложение создано, AppId `202612218639038`, ключи `~/.config/deyecloud-openapi.env`. Проверка: token + `station/list` → plant `62828303`, устройства online.

### Текущий фокус (обновлено 2026-12-21 08:59)
- Камера электроцех снята с HA Pi5 (карточка, Hikvision, HomeKit, push). Физическая камера не трогалась. Проверка: главная `http://10.1.30.126:8123/` без «Камера электроцех».

### Текущий фокус (обновлено 2026-12-21 07:59)
- NetBird: Pi5 и Pi3 на **0.85.2**, Connected, P2P. Проверка: `netbird status`; `ping -c 2 100.102.186.61`; `ssh pi3 'netbird status'`.

### Стабильное состояние (2026-12-21)
- Pi5 `raspberrypi.netbird.cloud` `100.102.159.200`, Pi3 `pi.netbird.cloud` `100.102.186.61`. Кандидат apt: 0.85.2.

### Быстрые проверки
- `netbird version; netbird status`
- `ping -c 2 100.102.186.61`
- `ssh pi3 'netbird version; netbird status'`

### Текущий фокус (обновлено 2026-12-18 13:55)
- CAR 3-750S: прошивка часов `firmware/clock/car_clock.hex` готова. Flash: USB–UART→JP5 + `firmware/scripts/flash-wait.sh` (cycle power). CANUSB ≠ программатор.

### Текущий фокус (обновлено 2026-12-16 10:52)
- ПК KOMPUTER: SSH OK (LAN+NetBird). Cursor worker «Документы на ПК» восстановлен (API key в start-worker). Проверка: `pc status` → worker: running.

### Текущий фокус (обновлено 2026-12-11 14:03)
- SILAsolution 2500MH-12: канон RU v5.2; LCD 17/20/21. См. `РУКОВОДСТВО_RU.md`.

### Текущий фокус (обновлено 2026-12-11 13:40)
- SILAsolution 2500MH-12 + АКБ 4S: `notes/НАСТРОЙКИ_АКБ_4S_230Ah.md`.

### Текущий фокус (обновлено 2026-12-11 13:38)
- SILAsolution 2500MH-12: папка `Платы и модули/Солнечные_инверторы/SILAsolution_2500MH-12/`.


### Текущий фокус (обновлено 2026-12-10 16:23)
- krimsvet: `regru_aideny=off`, GPTBot/ClaudeBot → 200. См. `Проекты/krimsvet/notes/AI_OPTIMIZATION.md`.

## Текущий фокус

krimsvet: калькулятор UX (назад) залит `?v=20261214e`; Яндекс Бизнес — ждём код подтверждения по звонку.


## Текущий фокус
krimsvet отключения (2026-12-10 15:24): только ГВО-поиск + пояснения; схема 3×3 удалена (нет связи с PDF). `?v=20261210i`.

## Текущий фокус
krimsvet отключения (2026-12-10 15:23): поиск ГВО + блок пояснений ГВО/ГОЭ/ГОМ на https://krimsvet.ru/karta-otklyucheniy/ (`?v=20261210h`). Ждут данных: адрес/ОГРН, мессенджеры, гарантия, компенсация.

## Текущий фокус
krimsvet полировка (2026-12-10 13:30): `?v=20261210b` на проде. Ждут данных пользователя: адрес/режим, мессенджеры, гарантия, компенсация, ОГРН/юрадрес дословно.

## Текущий фокус
krimsvet этап 1 (2026-12-10 13:20): прод обновлён — форма без калькулятора, 140к, privacy/футер-заглушки, Schema/404/fonts. Компенсация отложена. Папка `Проекты/krimsvet/`.


## Текущий фокус (2026-12-08)
JK `C8:47:80:53:14:B1` настроена как 4S 230Ач / имя `AKB-4S-230` (см. `BMS/JK_B2A8S20P/notes/INSTANCE_C847805314B1.md`).
## Текущий фокус
Obscura (Pi 5, 2026-12-08 10:44): браузер агента вместо Chromium. `obscura 0.2.8`, MCP `obscura`, правило `obscura-browser-instead-of-chromium.mdc`, `Проекты/obscura/`. После смены MCP — Reload MCP / перезапуск Cursor.

## Текущий фокус
АКБ Эльтавр 48V 235Ah (2026-12-07 11:14): папка `Солнечные_инверторы/АКБ_ЭЛЬТАВР_48V_235Ah/`, PDF памятка BMS+инверторы. Пересборка: `python3 …/scripts/generate_memo_pdf.py`.

## Текущий фокус
Pi3/NetBird/HA (2026-12-02 17:22): Pi3 Connected, HA :8123 OK через NetBird с Pi5. Клиенты iPhone/ПК NetBird offline → удалённый HA с них не открывается. URL: `http://100.102.186.61:8123` (не https://…:8123).


## Текущий фокус
CH4200 heat/charge H503 (2026-12-14 14:39): v0.1.0 собран, **не прошит**. `Платы и модули/PB_MCU01_H503A/firmware/ch4200_heat_charge/` — DS18B20 PA0, SSR PA1, CAN 0xC9, пороги 0/5/55 °C, рампа 5→30 А. Bin: `releases/ch4200_heat_charge_h503_v0.1.0.bin`.

## Текущий фокус
CH4200 BMS emu H503 (2026-11-24 13:58): **OK**. Причина сбоя — не было **120 Ω** CANH↔CANL. Прошивка `ch4200_bms_emu` v1.2.x. Док: `…/ch4200_bms_emu/PINOUT.md`, `notes/DIAG_NO_RX_2026-11-24.md`.

## Текущий фокус
ЭЛЬТАВР бот — Ошибки Curtis (2026-11-23 21:36): Сервис → Ошибки Curtis. Файлы `knowledge/service/curtis_fault_codes.*`, `bot.py`. `eltavr-bot` Up.
## Текущий фокус
Эко-отель «Богатый лес» НГ-2027 (2026-11-23 18:20): пакет открыт, сводка в `Проекты/bogatyj-les-ny2027/README.md`.

## Текущий фокус
Bybit автотрейдер (2026-11-23 17:48): картбланш на весь свободный USDT (~49.6$). Конфиг `.cursor/data/bybit-auto-confirm.json`. Таймер `bybit-auto-trader.timer`.

## Текущий фокус
Текущий фокус: jk_ble_pylon_deye v0.1.9 — BAT Ver на Deye+Pylon=0 ожидаемо (0x35F не мапится).

## Текущий фокус
jk_ble_pylon_deye v0.1.8 (2026-11-20): паритет H503 на ESP32-S3-RS485-CAN. Артефакт `…/releases/jk_ble_pylon_deye_v0.1.8.bin`. Прошить и проверить на Deye.

## Текущий фокус
Учёба Артём — аккредитация 09.02.07 (2026-11-19 18:42): месячный таймер `artem-study-accreditation.timer`, email при изменении на mishock24@gmail.com. Сводка `Проекты/artem-study-drive/data/00_Аккредитация_09.02.07.md`.

## Текущий фокус
Fornex снят (2026-11-18 15:32). vpn-switch primary|space. Офис space OK. RETIRED.md в fornex-vpn-etizer.

## Текущий фокус
VLESS SPACE (2026-11-18 15:22): подписка активна; Pi5 режим `space` в vpn-switch; primary OK. Папка `Проекты/vless-space-vpn/`.

## Текущий фокус
JK …0517 BLE (2026-11-17 14:15): UART1 записан **0 = 4G-GPS V4.2** (было Modbus). Verify OK. MAC `C8:47:80:74:A5:9B`. Скрипт `…/JK_B2A20S20P/scripts/jk_ble_set_uart1_0517.py`. Далее — проверка H503 моста по UART.

## Текущий фокус
CAN_Sniffer_Shield_LCD (2026-11-17): тач починен и прошит на Uno. Проверить пальцем чекбоксы 100–1000.

## Текущий фокус
JK→Deye H503 (2026-11-17 11:40): `jk_uart_pylon_deye` v0.1.0 **прошит** (OpenOCD verify OK). Проверка: LED, Deye Lithium+Pylon, SOC.

## Текущий фокус
Happ ПК (2026-11-17 11:13): Fornex Etizer FR, exit `145.223.33.133`, TUN `happ-xray` Up. Не NetBird/VPS.

## Текущий фокус
VPN ПК (2026-11-17 10:42): Happ TUN blackhole на `130.17.8.47` Vision; Etizer с работы закрыт; NetBird на ПК нет.

## Текущий фокус
VPN Pi5 (2026-11-17 10:28): primary OK, exit Cursor_Cloud `130.17.8.47`, tunnel/xray/proxy/watchdog active. NetBird Connected.

## Текущий фокус
krimsvet Яндекс (2026-11-15 13:57): Директ Активна, по логам ~190 кликов (`yclid`), сегодня 167. Лидов нет. Цели Метрики ещё нет. Кабинет — только с ПК.

## Текущий фокус
ЭЛЬТАВР podium spin (2026-11-13): ждём API-юниты Recraft. Папка `Платы и модули/Электрокары/Eltavr_shuttle_showroom_spin/`.

## Текущий фокус
Изображения только Recraft (2026-11-13): правило `recraft-images-only.mdc`. MCP `recraft` на Pi5+ПК.

## Текущий фокус
Recraft MCP в Cursor (2026-11-13): API-токен Cursor → Pi5 + ПК. См. `Проекты/recraft-cursor/README.md`.

## Текущий фокус
Кириллица УП (2026-11-13): CIMCO «иероглифы» = CP1252 поверх CP1251. Пост SolidCAM OK. См. `Платы и модули/M350_CNC_Controller/notes/GCODE_CYRILLIC_ENCODING.md`.

## Текущий фокус
A11034R6 пульт (2026-11-13): unlock после RDP починен (`flash-openocd.sh` AIRCR+st-flash). Проверка: `sudo argon-eltavr-flash-item.sh a11034r6_v49` → ok.

## Текущий фокус
A11034R6 с пульта (2026-11-12): починен путь OpenOCD в `flash-stlink.sh`. Проверка: `sudo argon-eltavr-flash-item.sh a11034r6_v49` → ok.

## Текущий фокус
krimsvet: рубрика отзывов (2026-11-11). Главная `#otzyvy` + `/otzyvy/`, видео review-01. Цели Метрики ещё нет.

## Текущий фокус
krimsvet: фотокарточки комплектов на сайте (2026-11-11). Цели Метрики ещё нет.

## Текущий фокус
krimsvet Директ: кампания Активна (2026-11-11). Цели Метрики ещё нет.

## Текущий фокус
krimsvet Директ (2026-11-10 18:09 MSK): кампания `1926612213541230087` — **На модерации** (не одобрена). Живой кабинет недоступен. См. `Проекты/krimsvet/notes/YANDEX_SETUP.md`.

## Текущий фокус
HA Assist Pi5 починен (2026-11-10 16:28): pipeline `conversation.home_assistant` + `tts.google_en_com`; custom sentences приветствия.

## Текущий фокус
krimsvet: hero-баннер на главной (2026-11-10 16:17).

## Текущий фокус (2026-11-10 14:32 MSK)

### Kali Self-Hosted Worker
- Worker **Документы на Kali** Connected: https://cursor.com/agents#workerId=c47e6c35-8494-441d-9d8e-d5b15aeacaf0
- Репо: `mishock/kali-documents` · путь `/home/kali/Documents`
- Сервисы: `xray-kali`, `cursor-proxy-http`, `cursor-self-hosted-worker` (user systemd, linger on)
- Телефон: Runtime → Self-Hosted → **Документы на Kali**
- Док: `REMOTE_CONTROL.md`

## Текущий фокус (2026-11-10 13:15 MSK)

### VPN прод = Cursor_Cloud
- VLESS/WG/panel на `130.17.8.47`; старый `89.127.199.6` stop.
- Проверки: `vpn-switch status` → exit `130.17.8.47`; `ssh cursor-cloud-shell` worker; `rpi-connect` отдельно.
- Подписки: `https://130.17.8.47:2096/sub/...` (см. vpn-guide.md).
- NetBird Cloud: NeedsLogin (SSH/VPN по публичному IP OK).

## Текущий фокус (2026-11-10 12:57 MSK)

### Pi5 Connect + spare VPN (2026-11-10 12:57)
- rpi-connect Pi5 → прокси `127.0.0.1:10809` (не Pi3 tinyproxy). Doctor: API/WS/STUN/TURN ✓.
- Pi5+Pi3: `vpn-switch` **spare** Fornex, exit `145.223.33.133`.
- Проверки: `rpi-connect doctor`; `vpn-switch status` на Pi5 и Pi3.

### krimsvet / Яндекс (2026-11-10 11:17)
- Черновик Директ SMB `1926612213541230087`: Эльтавр, Крым, 8 нед 28200₽ PROMO25. Баланс 0 — ждать пополнения.
- Метрика 114159186 OK. Дальше: цели + запуск после оплаты.

**krimsvet.ru:** сайт жив. Проверка: `curl -I https://krimsvet.ru/` → 200; калькулятор + `lead.php` + `bundles.json`.

### Быстрые проверки
- `rpi-connect doctor`
- `vpn-switch status`
- `curl -sI https://krimsvet.ru/ | head`

## Текущий фокус (2026-11-09 12:28 MSK)

**Офис XKeen (2026-12-07):** mode=**space** VLESS SPACE Netherlands `89.105.206.158` (SNI `192.0.2.1`). Проверка: `sshpass -p keenetic ssh -p 222 root@192.168.1.1 '/opt/bin/vpn-switch-office.sh status'`. Док: `keenetic-routers.md`, канон `Проекты/vless-space-vpn/`.

### Быстрые проверки
- status → mode=space, xray=up, country Netherlands
- откат: `... vpn-switch-office.sh primary`

## Текущий фокус (2026-11-09 12:22 MSK)

**Fornex VPN** заказ `301-122585` = **запасной** на Pi 5. Команды: `vpn-switch spare|primary|status`. Канон: `Проекты/fornex-vpn-etizer/`.

### Быстрые проверки
- `vpn-switch status` → mode=primary, socks=89.127.199.6
- `vpn-switch test-spare` → spare OK и restore
- `vpn-status`

## Текущий фокус (2026-11-09 12:08 MSK)

**Fornex VPN Etizer** заказ `301-122585` — запомнен. Папка: `Проекты/fornex-vpn-etizer/`. Рабочий VPN малинок по-прежнему свой xray `89.127.199.6`.

### Быстрые проверки
- `ls Проекты/fornex-vpn-etizer/`
- `cat Проекты/fornex-vpn-etizer/notes/INSTANCE.md`

## Текущий фокус (2026-11-06 09:17 MSK)

**Must PV18-4024:** заряд от сети **50 A** (reg 20125). Профиль/дамп обновлены.

## Текущий фокус (2026-11-06 09:12 MSK)

**Must PV18-4024 PRO II:** заливка рабочих на Pi 5 — verify **20/20 OK**. Dump до: `factory-settings/inverter_factory_20261106_090932.*`; после: `applied-settings/inverter_working.*`.

### Быстрые проверки
- `bash Платы\ и\ модули/Солнечные_инверторы/Must_PV18-4024_PRO_II/scripts/must-verify-profile.sh`
- порт: `/dev/ttyUSB0`, slave 4, 19200

## Текущий фокус (2026-11-05 11:14 MSK)

**Deye Cloud Ак-Як 33:** plant `62828303`, **3 логгера** — `1538096135` + новые `1538043002`/`2607261406`, `1535998111`/`2607251664`. Док: `Платы и модули/Солнечные_инверторы/Deye_SUN-6.6K-OG03LP1-EU-AM2/notes/DEYE_CLOUD_AK_YAK_33.md`.

## Текущий фокус (2026-11-05 08:17 MSK)

**HC-06 Bluetooth Module:** папка `Платы и модули/HC-06_Bluetooth_Module/` — datasheet, PINOUT, TECH_SUMMARY.

### Быстрые проверки
- `ls "Платы и модули/HC-06_Bluetooth_Module/"`
- PDF: `…/downloads/HC-06_datasheet_wavesen_troniction.pdf`

## Текущий фокус (2026-10-31 20:19 MSK)

**JK АКБ 4S в HA:** дашборд `/jk-akb-4s-230/home`, кнопка опроса, BLE disconnect после. `jk4s-ha-poll.path` enabled. Timer Pi3 disabled. Wi‑Fi never off.

### Быстрые проверки
- `systemctl is-active jk4s-ha-poll.path` → active
- HA: кнопка «Опросить батарею» / `sensor.jk4s_poll_status`
- `journalctl -u jk4s-ha-poll.service -n 40`
- Pi3: `systemctl is-enabled jk4s-ble-logger.timer` → disabled


## ЖЁСТКО — Wi‑Fi гаража (2026-10-31)

- **Никогда** не `wifi off` / rfkill на Pi3/Kali: GARAGE = основной интернет + NetBird.
- Правило: `.cursor/rules/garage-wifi-never-off.mdc`
- JK BLE timer на Pi3: **disabled**

## Фокус — JK АКБ 4S гараж / Pi3 BLE / HA (2026-10-31)

- MAC `C8:47:80:53:0F:B6`, имя `AKB-4S-230`
- Pi3: `/home/pi/jk4s-ble/`, timer `jk4s-ble-logger.timer`, Bumble probe
- HA Pi5: `/jk-akb-4s-230/home`, `packages/jk4s.yaml`, `host_status/jk4s.json`
- Если offline: закрыть JK App на телефоне + кнопка на дисплее BMS

## ЖЁСТКО — «моя батарея» = 4S (2026-10-30)

- Папка: `Платы и модули/АКБ_LiFePO4_12V_230Ah/`
- BMS JK-B2A8S20P, MAC **`C8:47:80:53:0F:B6`**, BLE-имя **`AKB-4S-230`**
- Любая настройка/BLE «моей батареи» без явного 16S → только сюда
- Правило: `.cursor/rules/my-battery-4s.mdc`

## Фокус — JK_B2A20S20P шаблон 16S 235Ah (2026-10-30)

- Канон: `Платы и модули/BMS/JK_B2A20S20P/notes/SETTINGS_16S_235Ah.md`
- `.jkcfg`: `notes/configs/ELTAVR_48V235Ah_16S_template/`
- PDF: `generated/ШАБЛОН_НАСТРОЕК_JK-B2A20S20P_АКБ_ЭЛЬТАВР_48V235Ah.pdf`
- Drive: см. `…/ELTAVR_48V235Ah_16S_template/drive.json`
- Пересборка: `cd …/scripts && python3 make_jkcfg.py && python3 upload_jkcfg_drive.py && python3 generate_jk_template_pdf.py`

## Фокус — АКБ LiFePO4 12V 230Ah (2026-10-30)

- Единственная папка: `Платы и модули/АКБ_LiFePO4_12V_230Ah/`
- BMS JK-B2A8S20P, MAC `C8:47:80:53:0F:B6`, FW 19.31; модуль `BMS/JK_B2A8S20P` — симлинки на канон АКБ
- Настройки EVE LF230 + **дисплей гаснет** (Display always on OFF, Smart Sleep ON)
- BLE: `python3 "Платы и модули/АКБ_LiFePO4_12V_230Ah/scripts/jk_bms_ble_probe.py" --addr C8:47:80:53:0F:B6`


## Фокус — Curtis FAULT_CODES RU (2026-10-30)

- Полная таблица LED-кодов 1236/1238 на русском: `Платы и модули/Электрокары/Curtis_Controller/FAULT_CODES.md`
- Источник: официальный список 1238 + HPEVS extract + Roxie/RICO PDF
- Готовой RU-таблицы в открытом доступе не найдено — сделан свой перевод

## Фокус — Профиль Артёма / Drive (2026-10-28)

- Файл: `Проекты/artem-study-drive/data/00_Профиль_Артём.md` + обновлённая сводка
- Drive «Учёба Артём»: профиль `1-oOJJE-Obtx2cV5M77TejKMjGZnU6HIq`, сводка обновлена
- Решение: курс Скултех/Квантастика — **не регистрироваться**
- PR: https://github.com/mishock/pi5-documents/pull/7

## Фокус — Must PV18-4024 PRO II заливка (2026-10-27)

- **Must 4 кВт рабочие на Drive** — папка Drive `16LslR2X3XMfSLfRcnrGrPpsTGI8IdNJZ` (2026-10-27).
- Порт: `/dev/ttyUSB0` CH340, Modbus 19200 slave 4
- До заливки: `factory-settings/inverter_factory_20261027_101116.*`
- Заливка + verify: **20/20 OK**
- После: `applied-settings/inverter_working.*` (10:16); профиль эталон 20 рег. (2026-07-25)
- Повтор: `bash …/scripts/must-apply-working.sh` → `must-verify-profile.sh`

## Фокус — Curtis контроллер LED (2026-10-26)

- Паттерн 1R+4Y+2R+7Y → код **47** HPD/Sequencing (не 14 и 27)
- Док: `Платы и модули/Электрокары/Curtis_Controller/FAULT_CODES.md`
- Действие: педаль в ноль → нейтраль → цикл ключа; проверить порядок KSI/interlock/направление/газ

## Фокус — Пушкина 29: схема плитка/асфальт (2026-10-26)

- PDF: `Пушкина_29/Приложение 1 - Схема зон покрытия (плитка-асфальт) - Пушкина 29.pdf` (ред. 2026-10-26, **2 листа**)
- Стиль как `Приложение 1 - Схема двора` (08.10): простой заголовок, лист 2 = условные обозначения
- Генератор: `Пушкина_29/scripts/generate_coverage_scheme_pdf.py`
- Метки: **А** (асфальт, розовый контур), **Пл** (плитка, синий)
- Drive sync OK; пересборка: `python3 Пушкина_29/scripts/generate_coverage_scheme_pdf.py`

## Фокус — M350 START молчит (2026-10-26)

- Настройки OK; причина — позиция за софт-лимитом (X≈−26, Z≈84). Нужны RESET + HOME.
- Заметка: `Платы и модули/M350_CNC_Controller/notes/START_SILENT_20261026.md`
- SMB: `192.168.31.99` SYSDISK `setting` / `coordinate`

## Фокус — Daly Smart BMS 7–17S 200A (2026-10-26)

- Папка: `Платы и модули/BMS/Daly_BMS_7-17S_200A/`
- Экземпляр: Bluetooth ID `DL-73C142001510`, MAC `73:C1:42:10:00:15`, код R24YM, общий порт B−/P−
- **BLE с Pi 5 OK:** `sudo bash …/scripts/daly_ble_connect.sh` (Bumble HCI USER; док `notes/BLE_PI5.md`)
- Последнее чтение: 17S, 21°C, V=11.4 / SOC=0 (проверить пакет)
- Проверка: `ls "Платы и модули/BMS/Daly_BMS_7-17S_200A"`

## Фокус — автозапуск TSS + 2× Deye 20K (2026-10-23)

- PDF: `Платы и модули/Солнечные_инверторы/Deye_SUN-20K-SG05LP3-EU-SM2/generated/АВТОЗАПУСК_TSS_TQc22_2xDeye20K.pdf`
- ДГУ папка: `Платы и модули/Дизельные_генераторы/TSS_TQc_22TS_ST_АД-16С-Т400/`
- На объекте: тест 40–41 в AUTO; Gen Signal только Master; Rated Power 14000 W.

- **Пометка даты (2026-10-23):** alwaysApply `date-stamp-on-changes.mdc` — при любой правке YYYY-MM-DD.

## Фокус — офис XKeen / ELTAVR_VPN (2026-10-23)

- Причина сбоя: OOM kill xray на Keenetic Giga (~512 МБ).
- Сейчас: xray Mixed, `GOMEMLIMIT=100MiB`, RSS ~25 МБ, cron watchdog каждые 2 мин.
- Проверка: `sshpass -p keenetic ssh -p 222 root@192.168.1.1 'xkeen -status; pidof xray'`
- После `xkeen -ux`: `bash Документы/.cursor/scripts/install-office-xkeen-oom-guard.sh`
- Док: `keenetic-routers.md` § OOM.

## Фокус — JK BLE → Deye (2026-10-23)

- Прошивка: `Платы и модули/ESP32-S3-RS485-CAN/firmware/jk_ble_pylon_deye/` **v0.1.7**.
- CAN RX лог во **флеш** (LittleFS `/canlog.dat`, 256 кадров TX+RX) — переживает отключение питания; после USB: Serial `canlog` / веб.
- Заливка: `ESP_PORT=/dev/ttyACM0 bash scripts/flash.sh -d firmware/jk_ble_pylon_deye -e esp32s3_jk_deye --monitor`.
- AP `JK-DEYE` / `jk-deye-cfg` → http://192.168.4.1/ ; Deye: Lithium + Pylon, CAN 500k.
- Релиз: `firmware/jk_ble_pylon_deye/releases/jk_ble_pylon_deye_v0.1.7.bin`.

## Фокус — ESP BMC MIN v0.4.5b LED (2026-10-21)
MCP прошит; LED=ON в Serial; пульс mostly-ON.
## Deye Cloud — Ак-Як 33 (2026-10-21)

## Cursor Remote Control (2026-10-21 15:30)

- Аккаунт Pi5/телефон: **mishock24@gmail.com**. Рабочий ПК: **mishock24@icloud.com**.
- Worker **Документы на Pi5** online (`cursor-self-hosted-worker.service`); auth: `~/.config/cursor/auth.json` + `CURSOR_API_KEY` в `cursor-worker.env`.
- Телефон: Runtime → Self-Hosted → Документы на Pi5 (не Cloud). Док: `REMOTE_CONTROL.md`.


- Plant **62828303** Online; **Логгер (3):** `1538096135`, `1538043002`, `1535998111`.
- INV: `2607253382` + Auto-adding `2607261406` (OG03), `2607251664` (SG03) — 2026-11-05.
- Аккаунт mishock24@gmail.com; env `~/.config/deyecloud.env`.
- **Шаблон ЭЛЬТАВР записан** (перечитано OK): **235 Ah** (факт на объекте), 100/140 A, Activate OFF, Grid 50 A, Gen 48 V/40 A, LowPower+MPPT ON.
- Grid Start enable **выкл** (шаблон) → 00E4=49 В нормально.
- Заметки: `…/notes/DEYE_CLOUD_AK_YAK_33.md`, `…/notes/DEYE_CLOUD_AK_YAK_33_НАСТРОЙКИ.md`, `…/notes/instances_2026-11-05/`.

## Deye 6.6K — генератор / Gen Force (2026-10-20)

- Без **Gen Force** заряд от ГУ только если АКБ ≤ **Gen Start**. Ручной ГУ «сейчас» → поднять Start или Force ВКЛ.
- PDF: `…/Deye_SUN-6.6K-OG03LP1-EU-AM2/generated/НАСТРОЙКА_ГЕНЕРАТОРА_Deye6.6K_Load_и_заряд_АКБ.pdf` (§6 FAQ).
- Gen charge stop% = 0 если Load с ГУ оставлять после «полной» АКБ.

## Must PV18-4024 — неисправный в СЦ (2026-10-20)

- Drive: `1yqfe13z8Le_DgJHst6iGThGPQWp0O0Gj` (видео + PDF для сервиса).
- S/N `009000001400028`: не стартует, мигает LCD, запах гари, USB/Modbus молчит.
- PDF: https://drive.google.com/file/d/1P7DXwD7ohhhCwGMqhojVS0JJJrKQiYIp/view
- Локально: `Платы и модули/Солнечные_инверторы/Must_PV18-4024_PRO_II/notes/service_fault_2026-10-20/`.

## Must PV18-4024 — USB диагностика (2026-10-20)

- Pi: CH340 → `/dev/ttyUSB0` OK; Modbus RTU **молчание**.
- Старт инвертора: BAT 24 V + ON/OFF; USB только мониторинг.
- Заметка: `Платы и модули/Солнечные_инверторы/Must_PV18-4024_PRO_II/notes/USB_DIAG_2026-10-20.md`.

## Клиент 3 — «лишний» заряд Deye (2026-10-19)

- Drive: `1YY1IBnegnfZ8-H9vrZnHHqul4aQAfclq`. Локально: `Платы и модули/Солнечные_инверторы/Deye_SUN-6.6K-OG03LP1-EU-AM2/notes/client3_2026-10-19/`.
- АКБ/БМС ОК (99 %, 54 В). Жалоба: ~8–10 кВт·ч «заряжено» при почти нулевом разряде; то же на стенде синего цеха.
- Действия: ток Deye↔JK, ограничить Grid Charge / float с сети.

## Cursor Remote Control (2026-10-16)

- Облако: `remoteControlEnabled=true`, `allowPrivateWorkers=true`.
- Worker: **Документы на Pi5** online (`cursor-self-hosted-worker.service`).
- Enroll: текущий auth0; `desktopBridge.enabled=true`.
- Телефон: тот же аккаунт Cursor → Agents → выбрать worker Pi5.
- Фикс: `bash ~/bin/cursor-rc-force-on.sh` (не закрывать Agents).
- Док: `REMOTE_CONTROL.md`

## Adion Expert 6 kW Twin — русский мануал (2026-10-12)

- Файл: `Платы и модули/Солнечные_инверторы/Adion_Expert_6kW_Twin/downloads/ADION_AXPERT_KING_II_6.0kW_TWIN-B_manual_RU.pdf` (85 стр.).
- EN: `downloads/Axpert_KING-II-TWIN-manual_v1.3_EN.pdf`. Дубликат EN с именем ADION удалён.

## Camera E1 CH-C01E — ребут по UART (2026-10-12)

- Камера на `/dev/ttyUSB0` 115200. Цикл ~20 с: USB Wi‑Fi Bouffalo не виден → нет `wlan0` → `blevent` → `reboot -f`. Карта с OTA видна, прошивка не стартует. Питание по наклейке 5 В / 2 А.
- `bms-serial-ws.service` disabled: он слал 19200 в тот же порт. Включить обратно только без камеры: `sudo systemctl enable --now bms-serial-ws.service`.
- Заметка: `Платы и модули/Aqara_Camera_E1_CH-C01E/notes/UART_BOOTLOOP_2026-10-12.md`.

## Пушкина_29 — обращение по плитке + схема зон (2026-10-26)
- Новое обращение: `Пушкина_29/Обращение по плитке - Пушкина 29.docx` (26.10.2026) — комбинированное покрытие (плитка + асфальт), не снос.
- Схема зон: `Пушкина_29/Приложение 1 - Схема зон покрытия (плитка-асфальт) - Пушкина 29.pdf` · генератор `Пушкина_29/scripts/generate_coverage_scheme_pdf.py`.
- Старое (08.10): `Обращение - Пушкина 29.docx` + `Приложение 1 - Схема двора - Пушкина 29.pdf` (снос/деревья/ЛЭП) — без изменений.
- Drive sync 13:07: OAuth `invalid_grant` — обновить токен Google, затем `bash Проекты/drive-folder-sync/scripts/run-sync.sh`.

## Пушкина_29 — обращение и схема двора (2026-10-08)
- Стабильно: `Пушкина_29/Обращение - Пушкина 29.docx` и `Пушкина_29/Приложение 1 - Схема двора - Пушкина 29.pdf`; под снос только С1, С2 нигде не упоминается, кирпичная клумба П — «не трогать», параллельна дому и заканчивается на уровне центра Д1. Стойки бельевой сушилки под снос — 8 шт.; новая фиолетовая отметка находится между Т1 и О1.
- Приложение №2 называется `Пушкина_29/Приложение 2 - Чертёж территории - Пушкина 29.pdf`; та же формулировка используется в обращении и на схеме.
- Обращение визуально проверено: 2 страницы, вся таблица подписей на второй; рамки заданы явно в OOXML и видны в мобильных просмотрщиках; 12 жильцов, добавлена Меджитова А.Н. (кв. 10), Аверина Е.И. Схема сохранена в исходном оформлении.
- Проверка: `unzip -p "Пушкина_29/Обращение - Пушкина 29.docx" word/document.xml | grep -o С2` и `pdftotext "Пушкина_29/Приложение 1 - Схема двора - Пушкина 29.pdf" - | grep С2` — пусто. После правок запускать `bash Проекты/drive-folder-sync/scripts/run-sync.sh`.

## Xray — ночное автообновление (2026-10-07)
- Таймер: `xray-nightly-update.timer` → **00:20 MSK** (`Persistent`, + до 2 мин jitter).
- Скрипт: `~/bin/xray-nightly-update.sh` (VPS `installXray` + Pi5 бинарник, **2× verify**, remediate).
- Лог: `~/logs/xray-nightly-update.log`. Установка: `Проекты/ai_assistant/scripts/install-xray-nightly-update-timer.sh`.

## VPN 3x-ui — клиент Владимир (2026-10-07)
- Стабильно: inbound `vless-reality`, email `Владимир`, flow `xtls-rprx-vision`, комментарий «Владимир Шуликов».
- Подписка: `https://89.127.199.6:2096/sub/9a690f7c-0051-4544-8be4-d83a7578a471` (Hiddify / v2rayN / v2rayNG).
- Док: `vpn-guide.md` (таблицы клиентов и подписок).

## Камера Hikvision электроцеха → HA + Apple «Дом» (2026-10-07)
- Стабильно: камера 10.1.30.64 (admin, прошивка 190909); HA `camera.elektrotsekh` + `binary_sensor.elektrotsekh_dvizhenie`; push — `packages/hikvision_elektrotsekh.yaml`; в HomeKit «HASS Bridge» камера с датчиком движения (`exclude_accessory_mode` снят в `core.config_entries`).
- Проверка: `curl -s -o /dev/null -w '%{http_code}' http://10.1.30.64/`; диагностика HomeKit entry `02271e20a06a7af8829f703427537a32` — аксессуар «Камера электроцех» (службы 110 + 85).

## Коммуналка — тарифы + графики (2026-10-06)
- Стабильно: `komunalka.service` :8000, PWA `/sites/komunalka/` (таймаут прокси 300 с). История тарифов копится в `Проекты/komunalka/data/tariffs.json`.
- Проверка: `curl -s http://127.0.0.1:8000/api/tariffs | head -c 300`; `systemctl --user is-active komunalka.service`.

## M350 ЧПУ — прошивка 2026-09-09 + CAM cam20–37 (2026-10-05)

- Фокус: `Платы и модули/M350_CNC_Controller/` (IP 192.168.31.99, SMB1). Доп. CAM cam20–39 (cam38 Z0 щуп+датчик длины, cam39 калибровка щупа). #141=3000 (свой slib-g, подача XY к датчику). Перезагружен 10:04, #141=3000 и #76=Да активны. ОЗУ 57 МБ (scripts/m350-proc.sh). cam10–19 заменены улучшенными (notes/CAM10-19_NEW_20261005.md, откат backups/20261005_my_cam10-19) — ждёт перезагрузки контроллера. Ревизия 2026-10-05: cam20–27,32,33 исправлены (notes/CAM_REVIEW_20261005.md, сим `m350-cam-sim.py --fix`). Картинки cam10–39 новые (m350-cam-pics.py), Al Tie: защита шаг Z=0 + врезание 3°. O502 (slib-g): переезд к датчику без A/B/C (правка той же длины — иначе ломается хоуминг Y O503 до перезагрузки) — ось B = ведомый Y с лимитом 1000 мм/мин тормозила ход из дальнего угла (notes/O502_SLOW_TRAVEL_FIX_20261005.md, откат backups/20261005_o502_before); O9053 без F/ABC, G00 3000 (backups/20261005_rapid_before); DM856 SW3 ON 5.6A; ускорение G00 300, Z 1500/800 (backups/20261005_accel_before); проверка: `cmp` slib-g.nc с generated/o502_fix.
- Доки: `notes/CAM_ADDONS_20261005.md`, `notes/FIRMWARE_UPDATE_20261005.md`. Сборка: `scripts/m350-cam-addons.py`.
- Проверка: `smbclient -N -s /tmp/m350-fb/smb.conf //192.168.31.99/CNCDISK -c 'cd CAM; ls'` (30 макросов, NT1).

## GEM ESP32-C3 BMC emu MIN v0.4.0 — TJA1050 (2026-09-30)

- Проводка: VCC→5V, GND, TX→GPIO4, RX→1k→GPIO5 (+2k на GND), CANH p14, CANL p13; 120 Ω в жгуте снять.
- Прошивка: `bash firmware/gem_bmc_can_emu_esp32c3/scripts/flash-can-min.sh`; MCP2515: `ENV=esp32c3_can_min_mcp …`.
- Проверка Serial: `CAN TX ok/1s≈115 fail/1s=0 … st=RUN tec=0`.

## GEM H503 BMC emu v4.3.0 — TJA1050 (2026-09-30)

- Проводка: TJA1050 VCC→5V (не 3.3!), GND, TX→B7, RX→B8, CANH→X3 p14, CANL→X3 p13; 120 Ω на модуле в жгуте снять.
- Прошивка: `bash firmware/gem_bmc_can_emu_h503/scripts/flash.sh openocd` (ST-Link stlink-dap).
- Проверка: UART 115200 PA9 → `TX ok=~115 fail=0 | RX=…`; LED 1 Гц.

## Текущий фокус

- **QR LiFePO4 (2026-12-08):** основные декодеры — Hakadi RU + Xiho RU; скрипт `Платы и модули/LiFePO4_Cell_QR_Decoder/scripts/decode_cell_qr.py`.

- **Deye 6.6K OG03 + АКБ ЭЛЬТАВР 230 Ач / JK-B2A20S20P (2026-10-01):** SOC JK 98→93 % — уход кулонометра (ячейки 3,44 В < `SOC-100% Volt` 3,50 В), АКБ полная; связи BMS↔Deye нет. Разбор: `Платы и модули/Солнечные_инверторы/Deye_SUN-6.6K-OG03LP1-EU-AM2/notes/diag_2026-10-01_АКБ_SOC/README.md`. Декодер: `python3 "Платы и модули/BMS/JK_B2A20S20P/scripts/decode_jkcfg.py" <file.jkcfg>`. Файлы с ПК: `scp -O 'pc:C:/Users/Михаил/Downloads/<имя>' .` Шаблон настроек: `…/Deye_SUN-6.6K-OG03LP1-EU-AM2/generated/ШАБЛОН_НАСТРОЕК_Deye6.6K_АКБ_ЭЛЬТАВР_48V230Ah.pdf` (пересборка `python3 scripts/generate_battery_template_pdf.py`). Готовый .jkcfg: `Платы и модули/BMS/JK_B2A20S20P/notes/configs/ELTAVR_48V230Ah_16S_template/` (`scripts/make_jkcfg.py`). PDF BMS: `Платы и модули/BMS/JK_B2A20S20P/generated/` (`scripts/generate_jk_template_pdf.py`). QR→Drive: `scripts/upload_jkcfg_drive.py` (ID в `notes/configs/ELTAVR_48V230Ah_16S_template/drive.json`).

- **BMS (2026-09-30):** все BMS в `Платы и модули/BMS/` (индекс `README.md`): `JK_PB1A16S10P`, `JK_B2A20S20P`, `ANT_BMS_16ZNJ6-16S-130A` (TTL/BLE, ESPHome `ant_bms`). `bms-tools/` в корне — живой сервис `ant24c-logger`, не переносить без остановки сервиса. Проверка: `ls "Платы и модули/BMS"`.

- **Подогрев АКБ через ESP32 (2026-09-30):** `Платы и модули/BMS/JK_B2A20S20P/firmware/esphome_heater/` — `bash build.sh` (сборка OK), `bash build.sh upload /dev/ttyACM0` (нужен `secrets.yaml`). Не прошито.

- **Подогрев АКБ JK (2026-09-30):** `Платы и модули/BMS/JK_B2A20S20P/notes/HEATING.md` — схема HT−/нагреватель/термовыключатель/предохранитель, пороги, тест. Проверка: `ls "Платы и модули/BMS/JK_B2A20S20P/notes"`.

- **JK-B2A20S20P (2026-09-30):** `Платы и модули/BMS/JK_B2A20S20P/` — ревизия V19; DRY нет, реле через порт **P8 报警** (VCC/GND пищалки, напряжение замерить, через оптрон) или ESP32 по UART P5 115200 3,3 В / BLE (`syssi/esphome-jk-bms`). Проверка: `ls "Платы и модули/BMS/JK_B2A20S20P"`.

- **GEM BMC S3-RS485-CAN v0.1.0 (2026-09-30):** `…/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32s3_rs485can/`, прошит на плату. Проверка: `bash scripts/flash.sh` → лог `ok/1s≈141`; на машине ждём `fail=0 tec=0`. CAN H/L → X3 p14/p13, джампер 120 Ω снят.
- **Deye RW-F16 2×/3× АКБ (2026-09-29):** PDF `Платы и модули/Солнечные_инверторы/Deye_RW-F16/generated/Deye_SUN-20K_{2x,3x}RW-F16_Installation_Setup_RU.pdf` (по одному на вариант). Пересборка обоих: `cd "Платы и модули/Солнечные_инверторы/Deye_SUN-20K-SG05LP3-EU-SM2/scripts" && python3 generate_rwf16_system_pdf.py` (аргумент `2`/`3` — один).
- **GEM BMC S3 v0.2.0 (2026-09-30):** `Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32s3_rs485can/` — BLE→ANT SOC в CAN, Wi‑Fi `GEM-BMC`. Проверка: `bash scripts/flash.sh` (лог: `SOC=…% ANT | BLE conn`, ok+fail≈141); запасная `flash.sh --min`.
- **PlatformIO Docker (перенесён 2026-09-30):** `Платы и модули/ESP32-S3-RS485-CAN/` (раньше `Проекты/…`). Проверка: `bash scripts/pio.sh run` → SUCCESS; прошить: `bash scripts/flash.sh --monitor` (плата → /dev/ttyACM0).
- **ESP32-S3-RS485-CAN (2026-09-28):** документация в `Платы и модули/ESP32-S3-RS485-CAN/` (PINOUT, TECH_SUMMARY, schematic, demo). Проверка: `ls "Платы и модули/ESP32-S3-RS485-CAN"`.
- **Pi3 гараж (2026-09-26):** HA + switch как раньше, **без микрофона INMP441**. Boot: `i2s`/`inmp441-dmic` закомментированы. Switch: 6 реле CH3…CH8. Проверка: `ssh pi@100.102.186.61 'docker ps; curl -s -o /dev/null -w %{http_code} http://127.0.0.1:8123/'`.

## HA Pi3 через Pi5 (2026-09-28 16:15)

- **Стабильно:** `http://10.1.30.126:8124` → HA Pi3 (`systemctl --user status pi3-ha-proxy`). NetBird ПК↔Pi3 флапает (ПК 0.71.2) — обновить клиент на ПК.
- **Проверка:** `curl -s -o /dev/null -w '%{http_code}' http://10.1.30.126:8124/manifest.json`; флапы: `ssh pi3 'sudo grep -c "dFhcyrdF.*ICE disconnected" /var/log/netbird/client.log'`.

## Pi5 HA — ANT BMS24C графики (2026-09-28 15:50)

- **Стабильно:** `*_graph` с мёртвой зоной (0.15 В / 1.5 % / ±0.3 А), оси фиксированы; откат `agent-change-revert.sh` ID `20260928T154644`.
- **Проверка:** `docker logs homeassistant --since 10m | grep -i ant24c`; дашборд `http://10.1.30.126:8123/ant-bms-24c/home`.

## Pi3 HA — электросчётчик гаража (2026-09-28 13:35)

- **Стабильно:** CSV `ha_config/data/garage_electric_meter.csv` — источник истины; поле «Текущие показания» (любое устройство) → автоматизация → CSV; при старте HA значение берётся из CSV; `initial` убран.
- **Проверка:** `ssh pi@100.102.186.61 'tail -3 ~/Raspberry_Pi_3_HomePortable/ha_config/data/garage_electric_meter.csv'`; опечатка (меньше прошлого / >50 kWh/сутки) — откат + уведомление в HA.

## eltavr-bot

- **eltavr-bot** (`Проекты/telegram_bot/`): «Поиск по VIN» починен 2026-09-25 — был зависший polling к Telegram через `10809`. Проверка: `docker logs eltavr-bot --tail 30`, `pending_update_count` через getWebhookInfo.

## Hyperion EOS 0606i (2026-09-23 14:55)

- Модель `#HP-EOS0606i-C`: firmware update **нет** (только PC logging).
- На Pi5 USB: LAWICEL CANUSB → `/dev/ttyUSB0` (не Hyperion UART).
- Док: `Платы и модули/Hyperion_EOS_0606i/`.

## krimsvet.ru fix (2026-09-23 10:48)

- Было: `/favicon.ico` 404; `favicon.png`/`apple-touch-icon.png` ≈1MB (фото 1536×1024); в `bundles.json` meta.phone `+79787918507` ≠ сайт.
- Сделано по FTP (`www/krimsvet.ru/`): нормальные иконки + phone `+79789858707`.
- Хостинг: REG.RU u3565608 / server276; доступы в письме «Создан хостинг u3565608».

## krimsvet.ru (2026-09-23 10:39)

- Живой лендинг ЭЛЬТАВР: https://krimsvet.ru/ — HTTP 200, калькулятор на `app.js`.
- Хостинг: REG.RU (`ns1/ns2.hosting.reg.ru`, A `37.140.192.181`).
- Исходников в `Documents/Проекты` нет — править на хостинге или восстановить из бэкапа REG.RU.
- Мелочь: `/favicon.ico` → 404 (есть `/favicon.svg` и `/favicon.png`).

## Солнечные панели (2026-09-22 10:45)

- Папка: `Платы и модули/Солнечные_инверторы/Солнечные_панели/`
- Trina Vertex S+ **TSM-NED9R.28** 445–470 Вт → `Trina_TSM-NED9R.28_445-470W/`
- Jinko **JKM605-630N-66HL4M-BDV** 605–630 Вт → `Jinko_JKM605-630N-66HL4M-BDV/`
- Индекс: `Солнечные_панели/README.md`; родительский `Солнечные_инверторы/README.md` обновлён.

## Диск Pi5 (2026-09-22 10:01)

- NVMe: **86G / 117G (77%)**, свободно **~26G** (раньше было хуже: 86%/~17G).
- Крупное: Cursor snapshots (~7.7G), Docker ~8G, `.cache` 5.2G (playwright 1.9G), apt 1.3G, Arduino/PIO/Gradle/Codex.
- Безопасная чистка без ломки проектов: `apt clean`, pip cache, playwright, старые Cursor snapshots — по запросу.

## ESP BMC v0.6.13 — P1824/P1827 (2026-09-18 15:18)

- SPN **524273** FMI 31 = P1824 BMC Status Counter; **524237** FMI 31 = P1827 Charger Counter.
- Фикс: планировщик без `slot=now` (догон +=period); SoftAP off; pure EF3 без overlay.
- Бин: `…/releases/gem_bmc_can_emu_esp32c3_v0.6.13.bin`
- На машине: ключ OFF→ON, стереть VEH FAULT, проверить приборку.

## ESP BMC v0.6.12 — BLE BMS выкл (2026-09-18 15:07)

- `ANT_BLE_ENABLE=0` в platformio.ini: нет скана/коннекта к ANT.
- CAN + реле + SoftAP; эмуляция SOC=100% U=54V.
- Бин: `…/releases/gem_bmc_can_emu_esp32c3_v0.6.12.bin` (~816 KB).
- Flash: baud 115200 (460800 на этом USB давал I/O error).
- Включить BLE снова: `-DANT_BLE_ENABLE=1`.

## ESP BMC v0.6.11 — фикс DTC на приборке (2026-09-18 14:57)

- Причина: `NimBLEScan::start(sec,false)` блокировал loop → тишина CAN → P1824/P1827; плюс 4 кадра/100ms в 3 TXB MCP → fail.
- Фикс: async/continuous scan; CAN task prio=5; phased 0FF3/10/11/12; Serial не из CAN-задачи.
- Smoke USB: 24× `ok/1s=141 fail=0 gapMax=10–11ms`, RX~360 (шина живая).
- Бин: `Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/releases/gem_bmc_can_emu_esp32c3_v0.6.11.bin`
- На машине: ключ OFF→ON, ошибки должны уйти (или стереть сканером).

## ESP BMC v0.6.9 — dual ANT proto (2026-09-18 10:50)

- SoftAP: MAC + протокол (legacy / modern / auto) → NVS `ant_proto`.
- API: `POST /api/config` `{"mac":"…","proto":"legacy|modern|auto"}`.
- Текущая BMS ANT-BLE24C → **legacy**. Другая MaYi → **modern**.
- Бинарь: `…/releases/gem_bmc_can_emu_esp32c3_v0.6.9.bin`

## ESP BMC v0.6.8 — стабильность OK (2026-09-18 10:45)
- Диск Pi5: 86% (свободно ~17G); Cursor snapshots ~17G — кандидат на чистку.

- Прошивка: `…/firmware/gem_bmc_can_emu_esp32c3/` v0.6.8 (MCP Normal, ALLTXBUSY→reinit, hold last ANT 15с, legacy DBDB, EF3 overlay U/I/SOC).
- Проверено: Serial soak 55с + 120с → TX fail=0, disconnect=0, SOC=96% ANT.
- Pi BT logger: `ant24c-logger` / rfcomm **stopped** (не поднимать, пока ESP на BLE). Вернуть: `sudo systemctl start ant24c-rfcomm ant24c-logger`.
- SoftAP: SSID `GEM-BMC` / http://192.168.4.1/

## Deye F41 / 3ф × 3 (2026-09-17 12:37)

- **F41** = один из параллели в OFF. При 3ф по 1 шт.: на LCD **Master на всех трёх** (A/B/C, SN 01/02/03) — по EN §3.12; не Slave на №2/№3.
- PDF обновлён: `…/Deye_SUN-6.6K-OG03LP1-EU-AM2/notes/LCD_НАСТРОЙКА_3Ф_3шт.pdf`

## Deye 3ф × 3 — LCD чеклист (2026-09-17)

- PDF: `Платы и модули/Солнечные_инверторы/Deye_SUN-6.6K-OG03LP1-EU-AM2/notes/LCD_НАСТРОЙКА_3Ф_3шт.pdf`
- №1 Master A/SN01 → L1; №2 Slave B/SN02 → L2; №3 Slave C/SN03 → L3; DIP Parallel ON; Grid Type = Single Phase 230 V / 50 Hz.

## CAN_Sniffer_Shield_LCD (2026-09-16 16:11)

- Баг: после `begin()` режим **LOOPBACK** → шину не видел.
- Фикс: `CAN.setMode(MCP_NORMAL)`; дефолт **250 kbps**; прошит Uno.

## CAN_Sniffer_Shield_LCD (2026-09-16)

- Дефолт скорости CAN: **250 kbps** (`currentSpeed = CAN_250KBPS`).
- Прошивка: `firmware/CAN_Sniffer_Shield_LCD/scripts/flash.sh` (Uno `/dev/ttyACM0`).

## Aqara CH-H01 3D65 — motion и хаб (2026-09-16)

- **Дома** (есть хаб + Apple TV в сети): всё OK, **включая motion sensor**.
- **Гараж** без Home-хаба в той же Wi‑Fi: плитка motion «не отвечает», пуш при детекции может приходить.
- Эталон камеры: `flip=3` + сток `osd_orig`. Bool-патч не включать без нужды.

## SILA 13S applied (2026-09-16)

- SN `96342504111477`: BVM/BVF **54.0**, BRD **53.0**, BVU **42**, EQ=0, EQV **54.0**, MCG **10**.
- Apply: `scripts/isolar-apply-13s.sh` (setParam без urlencode). Verify: `scripts/isolar-fetch-settings.sh`.

## SILA Battery 13S Li-ion (2026-09-16)

- Аппарат: **SILA VM II Premium+ 6.2K**, SN `96342504111477` (не Adion).
- Профиль User: C.V 54.0/54.6, Float 53.5–54.0, Under 42–43, EQ off.
- Док: `Платы и модули/Солнечные_инверторы/SILA_VM_II_Premium_Plus_6.2K/notes/USER_13S_LION_SETTINGS.md`.
- Старый `check_Li_ANT_BMS` 56.4/54.0 — только для **LFP 16S**.

## i.Solar Battery 13S Li-ion (2026-09-16)

- Устройство `96342504111477` / WIFI2025031108713: заводские C.V 56.4 / EQ 58.4 **нельзя** на 13S.
- Профиль: C.V 54.0, Float 53.5–54.0, Under 42–43, EQ off. Док: `Платы и модули/Солнечные_инверторы/Adion_Expert_6kW_Twin/notes/USER_13S_LION_SETTINGS.md`.
- Офисный Adion LiFePO₄ 16S (56/54/46) — **другой** профиль.

## Aqara CH-H01 3D65 — ЭТАЛОН OK (2026-09-15)

- **Статус:** всё ок на этом этапе (подтвердил пользователь 2026-09-15 ~15:41–15:59).
- `flip=3` (подвес вверх ногами), `osd=1`, bind **`/mnt/config/osd_orig` → `/etc/osd`** (сток).
- Timestamp читаемый — **шрифты OSD не крутить**.
- Live: Wi‑Fi AiNET, без VPN / Private Relay.
- SD: `/mnt/sdcard/record/`, `cover=1`.
- Док: `Платы и модули/Aqara_Camera_G2_ZNSXJ12LM/notes/CHH01_MAC_3D65.md`.


## Bybit API 403 → Tor (2026-09-12)
- **2026-09-14:** офисный Keenetic ребут → краткий даун ELTAVR_/XKeen; сейчас VLESS OK (`89.127.199.6`).

- **Причина:** xray exit = Dallas US; Bybit CloudFront режет US (+ прямой Крым тоже 403).
- **Fix:** Tor на VPN_Server (`tor@default`), туннель Pi5 `bybit-tor-tunnel.service` → `127.0.0.1:9051`.
- Скрипты: `bybit-http.py` (curl+SOCKS), `recv_window` 60s.
- Проверка: `python3 .cursor/scripts/bybit-balance.py` → live UNIFIED.
- Установка туннеля: `bash .cursor/scripts/install-bybit-tor-tunnel.sh`

## Aqara G2H Wi‑Fi QR / psk (2026-09-10)

- **Причина:** optical QR → битый `psk` в `/mnt/config/miio/wifi.conf` → штатный `wifi_start.sh` пишет только `/tmp/wpa_supplicant.conf`.
- **Fix:** hardened `/usr/bin/wifi_start.sh` (orig сохранён); `wifi.conf.good`; док `notes/WIFI_QR_PSK_CORRUPTION.md`.
- Скрипт: `Платы и модули/Aqara_Camera_G2_ZNSXJ12LM/scripts/wifi_start_hardened.sh`.
- Камера в AiNET: `10.0.20.22`. Повторный оптический QR Wi‑Fi не нужен.

## Deye «Зарядка» / Solarman Pro (2026-09-10)

- Веб logger: WAN `:8081`, SN stick `1538281644`, инвертор `2607250740`.
- **Solarman Pro:** автологин невозможен (AWSC slider). Нужен ручной вход → добавить collector `1538281644`.
- Облако stick: `status_a/b` пустые; Server B на M5434 не сохраняется; XKeen bypass `10.1.30.81→direct` есть.
- Письмо пользователю: `jarvis-need-user` отправлено.

## Aqara G2H NOR (2026-09-09)

- В NOR `0x30000` записан **xz** U-Boot (срез FAT `UBOOT` с байта 64, 94656 байт). IPL `0x4000` = `IPL_` цел.
- Проверка на чипе: `hexdump -s 196608 /dev/mtd0` → `fd 37 7a 58`.
- Дальше: **вынуть FLASHKA**, цикл питания, UART 115200. С картой IPL грузит `UBOOT` с SD и NOR не смотрит.
- Док: `Платы и модули/Aqara_Camera_G2_ZNSXJ12LM/notes/NOR_UBOOT_XZ.md`

## Adion Expert 6kW Twin (2026-09-08) — **залит**

- S/N **96342510600141**, USB `/dev/hidraw0`, PI30.
- Профиль: `applied-settings/working_profile.commands` → User 56.0/54.0/46.0, заряд 80 A / сеть 30 A.
- Дамп: `Платы и модули/Солнечные_инверторы/Adion_Expert_6kW_Twin/applied-settings/units/96342510600141.txt`
- LCD ещё руками: **28=SIG**, **10=OnL**, **16=UCb**, **33=EDS**, **39=AEN**.

## JK-PB1A16S10P (2026-09-08)

- Папка: `Платы и модули/BMS/JK_PB1A16S10P/`
- Экземпляр: SN `605146845007308`, BLE `A4:C1:38:0C:0B:28`, опция CEHMPRT (CAN, предзаряд, нагрев, сухой контакт, параллель, RS485, температура).
- Дальше: приложение JK BMS → химия / S / протокол / прошивка. К инвертору не подключать, пока не сверены пины CAN.
- Прошивки/протоколы: `Платы и модули/BMS/JK_PB1A16S10P/notes/FIRMWARE_AND_PROTOCOLS.md`. Файлы 069 V19.21 и V19.31 лежат локально. Не шить.

## Aqara ZNSXJ12LM — HomeKit нет (2026-09-08)

- Камера снова на `3.5.8_0062`, процесс `camera -M` жив, AiNET `10.0.20.22`.
- Пакет 2.2.3 не встаёт: нет `libdns_sd.so`. Кода HomeKit на ножке нет (QR = серийник).
- Док: `Платы и модули/Aqara_Camera_G2_ZNSXJ12LM/notes/G2_vs_G2H_FLASH.md`.

## Aqara G2 → HA Pi3 (2026-09-07)

- **Найдено:** `Camera-Hub-G2H-EAA1` `10.0.20.5` (ZNSXJ12LM) + `Camera-Hub-G2H-EE74` `10.0.20.6` (CH-H01).
- **Блокер:** обе в Apple Home (mDNS `paired`). Снять из «Дом» → код HomeKit → `bash ~/Raspberry_Pi_3_HomePortable/scripts/add-aqara-g2-camera-ha.sh КОД`.
- **Проверка после pairing:** `camera.aqara_g2` idle, зона garazh.

## ANT BMS24C графики (2026-09-07)

- Иголки убраны: hold-last в логгере + `*_graph` на дашборде + purge нулей из recorder.
- Проверка: обновить страницу ANT BMS24C в HA (`:8123`).


## 2026-09-07 PWA UUID
- Фикс resume `agent-<uuid>` → UUID; проверить: обновить PWA, отправить «ты тут?».
## ANT BMS V2 аккаунт (2026-09-07)

- **Логин:** mishock24@gmail.com · **uid:** 842247 · пароль в заметке
- **Заметка:** `Проекты/Arduino/firmware/ANT_BMS/notes/ANT_BMS_V2_ACCOUNT.md`
- Вход в приложении по почте; локальный веб без аккаунта: порт 8788

## Cursor Pi5 worker (2026-09-07) — **починен**

- **Причина:** worker без xray HTTP `:10809` → «Failed to reach the Cursor API» / restart loop
- **Фикс:** `~/.config/cursor-worker.env` (PROXY+NODE_OPTIONS), unit `cursor-self-hosted-worker.service`, `~/bin/cursor-pi5-worker-fix.sh`, IDE `http.proxy`
- **Проверка:** `systemctl --user is-active cursor-self-hosted-worker` → active; `cd ~/Documents && cursor-agent worker debug` → Non-privacy **1 wo

### ESP BMC (15:45)
Текущая прошивка: **MIN v0.3.0** pure CAN (нет BLE/WiFi). `scripts/flash-can-min.sh`.

## 2026-09-30 komunalka
- Стабильно: Крымэнерго обновляется через вкладку «Сайты» (прокси komunalka timeout 300 с); даты платежей в формате ДД.ММ.ГГГГ.
- Проверка: `journalctl --user -u komunalka.service | grep "\[energy\]"` — строка `оплаты: последний=…, чеков=5`.

## Текущий фокус
Lcd_can_battery_controller **v2.6** — Elcon U+I с LCD (прошито).

## Стабильное состояние
- Профиль ELCON: U 15/29/58/97, I 10/20/30/40; CH4200: U 57.6, I≤30
- HEX: `Проекты/Arduino/firmware/Lcd_can_battery_controller/Lcd_can_battery_controller.hex`

## Быстрые проверки
- LCD: `E250 97V 20A`; UP крутит V, DOWN — A, SELECT — заряд
- `bash …/scripts/build.sh` + flash на ACM*

## 2026-10-27 — Lcd_can v2.7 порядок UI
- Активный: `Проекты/Arduino` / `Lcd_can_battery_controller`
- Экраны: Заряд (U/I/SEL), Профиль (E125/E250/C250), Батарея, Мощность, Накрутка
- Прошито v2.7 на ACM1

## VPN Pi5 (2026-11-10)
- mode=spare (Fornex), exit 145.223.33.133
- tunnel disabled; cloud NetBird Idle
- VPN email alerts OFF (VPN_ALERT_EMAIL=0)

### 2026-11-10 krimsvet
- krimsvet Метрика 114159186: профиль OK, код в index.html; осталось цели/Вебмастер/Директ
