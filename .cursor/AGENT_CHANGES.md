# Журнал изменений агентов (общий для всех)

**Назначение:** Cursor, Claude Code, OpenCode и Telegram-бот видят, что уже меняли предшественники, и могут откатить файлы.

## Перед задачей (обязательно)

1. `.cursor/chat.md` и `.cursor/CHAT_HANDOFF.md`
2. **Этот файл** — последние записи сверху
3. `CHANGELOG.md` активного проекта под `Проекты/`

## После правок файлов (обязательно)

```bash
bash Документы/.cursor/scripts/agent-change-backup.sh --agent cursor --project ai_assistant --note "кратко что сделано" путь/к/файлу ...
```

Скрипт создаёт снимок в `.cursor/backups/<id>/` и дописывает запись ниже.

## Откат

| Ситуация | Команда |
|----------|---------|
| Последний снимок | `bash Документы/.cursor/scripts/agent-change-revert.sh --last` |
| По ID снимка | `bash Документы/.cursor/scripts/agent-change-revert.sh 20260525T120000` |
| Проект с git | `git -C Проекты/komunalka status` / `git checkout -- <файл>` |
| Старый контекст без снимка | `.cursor/chat.md`, `CHANGELOG.md` проекта, бэкапы `*.bak` рядом с файлом |

Список снимков: `ls -1t Документы/.cursor/backups/`

---

## Записи (новые сверху)

### 2026-12-24 21:56 — ротация локаций VLESS SPACE 03:05

- **Агент:** cursor
- **Проект:** vless-space-vpn
- **Файлы:** \`Проекты/vless-space-vpn/scripts/vless-space-rotate.py\`, \`Проекты/vless-space-vpn/scripts/install-vless-space-rotate.sh\`, \`Проекты/vless-space-vpn/scripts/pi3-vpn-watchdog.sh\`, \`Проекты/vless-space-vpn/scripts/pi5-vpn-watchdog.sh\`, \`Проекты/vless-space-vpn/README.md\`, \`Проекты/vless-space-vpn/CHANGELOG.md\`, \`Проекты/vless-space-vpn/notes/INSTANCE.md\`
- **Снимок:** `.cursor/backups/20261224T215621/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261224T215621`


### 2026-12-23 18:35 — бронь IP табло 10.0.20.80

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/car_marquee/README.md\`, \`Проекты/Arduino/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261223T183559/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261223T183559`


### 2026-12-23 18:05 — календарь табло только с Pi 3

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/car_marquee/scripts/calendar-remind.py\`, \`Проекты/Arduino/firmware/car_marquee/scripts/install-calendar-remind.sh\`, \`Проекты/Arduino/firmware/car_marquee/README.md\`, \`Проекты/Arduino/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261223T180533/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261223T180533`


### 2026-12-23 17:43 — car_marquee V1.32 verified on panel

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/car_marquee/car_marquee.ino\`, \`Проекты/Arduino/firmware/car_marquee/README.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20261223T174313/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261223T174313`


### 2026-12-23 17:38 — car_marquee V1.32: календарь через раз после даты

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/car_marquee/car_marquee.ino\`, \`Проекты/Arduino/firmware/car_marquee/README.md\`, \`Проекты/Arduino/firmware/car_marquee/platformio.ini\`, \`Проекты/Arduino/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261223T173824/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261223T173824`


### 2026-12-23 16:57 — Разбор панелей и настроек Фантан, без записи

- **Агент:** cursor
- **Проект:** deye-openapi
- **Файлы:** \`Платы и модули/Солнечные_инверторы/Deye_SUN-6.6K-OG03LP1-EU-AM2/notes/FANTAN_PV_SETTINGS_2026-12-23.md\`, \`Платы и модули/Солнечные_инверторы/Deye_SUN-6.6K-OG03LP1-EU-AM2/notes/DEYE_CLOUD_FANTAN.md\`, \`Платы и модули/Солнечные_инверторы/Deye_SUN-6.6K-OG03LP1-EU-AM2/notes/README.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20261223T165742/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261223T165742`


### 2026-12-23 16:14 — Зафиксирована вторая станция Deye Фантан 63183863

- **Агент:** cursor
- **Проект:** deye-openapi
- **Файлы:** \`Платы и модули/Солнечные_инверторы/Deye_SUN-6.6K-OG03LP1-EU-AM2/notes/DEYE_CLOUD_FANTAN.md\`, \`Платы и модули/Солнечные_инверторы/Deye_SUN-6.6K-OG03LP1-EU-AM2/notes/README.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20261223T161415/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261223T161415`


### 2026-12-23 11:52 — Клиент Deye OpenAPI и снимок официальных примеров

- **Агент:** cursor
- **Проект:** deye-openapi
- **Файлы:** \`Проекты/deye-openapi/app/deye_openapi.py\`, \`Проекты/deye-openapi/README.md\`, \`Проекты/deye-openapi/CHANGELOG.md\`, \`Проекты/deye-openapi/SOURCE.md\`, \`Проекты/deye-openapi/Dockerfile\`, \`Проекты/deye-openapi/docker-compose.yml\`, \`Платы и модули/Солнечные_инверторы/Deye_SUN-6.6K-OG03LP1-EU-AM2/notes/README.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20261223T115207/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261223T115207`


### 2026-12-23 11:42 — Снимок текущих настроек АКБ Deye 62828303, без записи

- **Агент:** cursor
- **Проект:** ai_assistant
- **Файлы:** \`Платы и модули/Солнечные_инверторы/Deye_SUN-6.6K-OG03LP1-EU-AM2/notes/BATT_SETTINGS_2026-12-23.md\`, \`Платы и модули/Солнечные_инверторы/Deye_SUN-6.6K-OG03LP1-EU-AM2/notes/README.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20261223T114245/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261223T114245`


### 2026-12-23 11:26 — Почему Deye OpenAPI не читает настройки

- **Агент:** cursor
- **Проект:** ai_assistant
- **Файлы:** \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20261223T112633/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261223T112633`


### 2026-12-22 19:04 — car_marquee V1.31: календарь каждые 10 минут

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/car_marquee/car_marquee.ino\`, \`Проекты/Arduino/firmware/car_marquee/README.md\`, \`Проекты/Arduino/firmware/car_marquee/platformio.ini\`, \`Проекты/Arduino/firmware/car_marquee/scripts/install-calendar-remind.sh\`, \`Проекты/Arduino/firmware/car_marquee/scripts/calendar-remind.py\`, \`Проекты/Arduino/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261222T190445/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261222T190445`


### 2026-12-22 18:54 — календарь на табло только в день события

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/car_marquee/scripts/calendar-remind.py\`, \`Проекты/Arduino/firmware/car_marquee/README.md\`, \`Проекты/Arduino/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261222T185402/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261222T185402`


### 2026-12-22 18:51 — car_marquee V1.30: время главное, календарь после даты

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/car_marquee/car_marquee.ino\`, \`Проекты/Arduino/firmware/car_marquee/README.md\`, \`Проекты/Arduino/firmware/car_marquee/platformio.ini\`, \`Проекты/Arduino/firmware/car_marquee/scripts/calendar-remind.py\`, \`Проекты/Arduino/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261222T185113/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261222T185113`


### 2026-12-22 18:46 — календарь на табло: праздники РФ и 14 дней

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/car_marquee/scripts/calendar-remind.py\`, \`Проекты/Arduino/firmware/car_marquee/README.md\`, \`Проекты/Arduino/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261222T184618/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261222T184618`


### 2026-12-22 18:22 — car_marquee V1.29: календарь каждый час

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/car_marquee/car_marquee.ino\`, \`Проекты/Arduino/firmware/car_marquee/README.md\`, \`Проекты/Arduino/firmware/car_marquee/platformio.ini\`, \`Проекты/Arduino/firmware/car_marquee/scripts/calendar-remind.py\`, \`Проекты/Arduino/firmware/car_marquee/scripts/install-calendar-remind.sh\`, \`Проекты/Arduino/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261222T182245/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261222T182245`


### 2026-12-22 18:19 — car_marquee V1.28: IP целиком на табло

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/car_marquee/car_marquee.ino\`, \`Проекты/Arduino/firmware/car_marquee/README.md\`, \`Проекты/Arduino/firmware/car_marquee/platformio.ini\`, \`Проекты/Arduino/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261222T181950/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261222T181950`


### 2026-12-22 18:17 — chat/handoff после car_marquee V1.27

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20261222T181722/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261222T181722`


### 2026-12-22 18:16 — car_marquee V1.27: табло при Wi-Fi, IP до NTP

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/car_marquee/car_marquee.ino\`, \`Проекты/Arduino/firmware/car_marquee/README.md\`, \`Проекты/Arduino/firmware/car_marquee/platformio.ini\`, \`Проекты/Arduino/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261222T181638/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261222T181638`


### 2026-12-22 17:52 — car_marquee flash.sh: на Pi3 заливка 115200

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/car_marquee/scripts/flash.sh\`, \`Проекты/Arduino/firmware/car_marquee/README.md\`, \`Проекты/Arduino/CHANGELOG.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20261222T175224/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261222T175224`


### 2026-12-22 17:38 — car_marquee V1.26: STA на сильную GARAGE/AiNET

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/car_marquee/car_marquee.ino\`, \`Проекты/Arduino/firmware/car_marquee/README.md\`, \`Проекты/Arduino/firmware/car_marquee/platformio.ini\`, \`Проекты/Arduino/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261222T173843/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261222T173843`


### 2026-12-22 15:35 — перед сменой суммарного заряда 80→100 A

- **Агент:** cursor
- **Проект:** Must_PV18-4024_PRO_II
- **Файлы:** \`Платы и модули/Солнечные_инверторы/Must_PV18-4024_PRO_II/applied-settings/working_profile.registers.json\`, \`Платы и модули/Солнечные_инверторы/Must_PV18-4024_PRO_II/applied-settings/WORKING_PROFILE.md\`, \`Платы и модули/Солнечные_инверторы/Must_PV18-4024_PRO_II/applied-settings/README.md\`, \`Платы и модули/Солнечные_инверторы/Must_PV18-4024_PRO_II/CHANGELOG.md\`, \`Платы и модули/Солнечные_инверторы/Must_PV18-4024_PRO_II/scripts/must-verify-profile.py\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20261222T153525/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261222T153525`


### 2026-12-22 15:30 — перед правками журнала после заливки Must PV18

- **Агент:** cursor
- **Проект:** Must_PV18-4024_PRO_II
- **Файлы:** \`Платы и модули/Солнечные_инверторы/Must_PV18-4024_PRO_II/CHANGELOG.md\`, \`Платы и модули/Солнечные_инверторы/Must_PV18-4024_PRO_II/applied-settings/WORKING_PROFILE.md\`, \`Платы и модули/Солнечные_инверторы/Must_PV18-4024_PRO_II/applied-settings/README.md\`, \`Платы и модули/Солнечные_инверторы/Must_PV18-4024_PRO_II/factory-settings/README.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20261222T153034/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261222T153034`


### 2026-12-22 15:17 — car_marquee V1.25: цифры даты 4x7

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/car_marquee/car_marquee.ino\`, \`Проекты/Arduino/firmware/car_marquee/README.md\`, \`Проекты/Arduino/CHANGELOG.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20261222T151716/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261222T151716`


### 2026-12-22 15:15 — car_marquee V1.24: климат ниже на 1 пиксель

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/car_marquee/car_marquee.ino\`, \`Проекты/Arduino/firmware/car_marquee/README.md\`, \`Проекты/Arduino/CHANGELOG.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20261222T151502/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261222T151502`


### 2026-12-22 15:12 — car_marquee V1.23: цифры климата 3x5

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/car_marquee/car_marquee.ino\`, \`Проекты/Arduino/firmware/car_marquee/README.md\`, \`Проекты/Arduino/CHANGELOG.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20261222T151225/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261222T151225`


### 2026-12-22 15:08 — car_marquee V1.22: влажность у края, нолик градуса сверху

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/car_marquee/car_marquee.ino\`, \`Проекты/Arduino/firmware/car_marquee/README.md\`, \`Проекты/Arduino/CHANGELOG.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20261222T150822/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261222T150822`


### 2026-12-22 14:59 — car_marquee V1.21: влажность на табло без знака процента

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/car_marquee/car_marquee.ino\`, \`Проекты/Arduino/firmware/car_marquee/README.md\`, \`Проекты/Arduino/CHANGELOG.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20261222T145920/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261222T145920`


### 2026-12-22 14:56 — car_marquee V1.20: DHT11 десятая больше не отбрасывается

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/car_marquee/car_marquee.ino\`, \`Проекты/Arduino/firmware/car_marquee/README.md\`, \`Проекты/Arduino/CHANGELOG.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20261222T145643/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261222T145643`


### 2026-12-22 14:51 — перед диагностикой и повтором опроса DHT11

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/car_marquee/car_marquee.ino\`, \`Проекты/Arduino/firmware/car_marquee/README.md\`, \`Проекты/Arduino/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261222T145106/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261222T145106`


### 2026-12-22 14:43 — car_marquee V1.19: веб-ползунки времени экранов

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/car_marquee/car_marquee.ino\`, \`Проекты/Arduino/firmware/car_marquee/README.md\`, \`Проекты/Arduino/CHANGELOG.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20261222T144331/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261222T144331`


### 2026-12-22 14:41 — перед веб-настройкой времени смены экранов

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/car_marquee/car_marquee.ino\`, \`Проекты/Arduino/firmware/car_marquee/README.md\`, \`Проекты/Arduino/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261222T144119/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261222T144119`


### 2026-12-22 14:40 — car_marquee V1.18: компактная дата и день недели

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/car_marquee/car_marquee.ino\`, \`Проекты/Arduino/firmware/car_marquee/README.md\`, \`Проекты/Arduino/CHANGELOG.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20261222T144002/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261222T144002`


### 2026-12-22 14:38 — перед компактной датой и днём недели

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/car_marquee/car_marquee.ino\`, \`Проекты/Arduino/firmware/car_marquee/README.md\`, \`Проекты/Arduino/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261222T143843/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261222T143843`


### 2026-12-22 14:38 — car_marquee V1.17: зазор 2 px у мигающих точек времени

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/car_marquee/car_marquee.ino\`, \`Проекты/Arduino/firmware/car_marquee/README.md\`, \`Проекты/Arduino/CHANGELOG.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20261222T143809/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261222T143809`


### 2026-12-22 14:37 — перед зазором 2 px у мигающих точек времени

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/car_marquee/car_marquee.ino\`, \`Проекты/Arduino/firmware/car_marquee/README.md\`, \`Проекты/Arduino/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261222T143706/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261222T143706`


### 2026-12-22 14:36 — car_marquee V1.16: влажность на экране времени

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/car_marquee/car_marquee.ino\`, \`Проекты/Arduino/firmware/car_marquee/README.md\`, \`Проекты/Arduino/CHANGELOG.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20261222T143601/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261222T143601`


### 2026-12-22 14:32 — перед влажностью на экране времени

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/car_marquee/car_marquee.ino\`, \`Проекты/Arduino/firmware/car_marquee/README.md\`, \`Проекты/Arduino/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261222T143235/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261222T143235`


### 2026-12-22 14:31 — car_marquee V1.15: зазор 1 px между знаками времени

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/car_marquee/car_marquee.ino\`, \`Проекты/Arduino/firmware/car_marquee/README.md\`, \`Проекты/Arduino/CHANGELOG.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20261222T143131/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261222T143131`


### 2026-12-22 14:30 — перед интервалом 1 px между цифрами времени

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/car_marquee/car_marquee.ino\`, \`Проекты/Arduino/firmware/car_marquee/README.md\`, \`Проекты/Arduino/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261222T143014/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261222T143014`


### 2026-12-22 14:25 — car_marquee V1.14: NTP pool, пояс MSK, телефон не сбивает STA

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/car_marquee/car_marquee.ino\`, \`Проекты/Arduino/firmware/car_marquee/README.md\`, \`Проекты/Arduino/CHANGELOG.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20261222T142526/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261222T142526`


### 2026-12-22 14:21 — перед фиксом NTP и пояса MSK

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/car_marquee/car_marquee.ino\`, \`Проекты/Arduino/firmware/car_marquee/README.md\`, \`Проекты/Arduino/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261222T142107/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261222T142107`


### 2026-12-22 14:19 — car_marquee V1.13: C температуры +2 px вправо

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/car_marquee/car_marquee.ino\`, \`Проекты/Arduino/firmware/car_marquee/README.md\`, \`Проекты/Arduino/CHANGELOG.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20261222T141932/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261222T141932`


### 2026-12-22 14:17 — перед сдвигом знака C у температуры на 2 пикселя

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/car_marquee/car_marquee.ino\`, \`Проекты/Arduino/firmware/car_marquee/README.md\`, \`Проекты/Arduino/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261222T141707/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261222T141707`


### 2026-12-22 14:15 — car_marquee V1.12: STA AiNET/GARAGE, NTP, DHT 10с, IP бегущей 2 раза

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/car_marquee/car_marquee.ino\`, \`Проекты/Arduino/firmware/car_marquee/README.md\`, \`Проекты/Arduino/CHANGELOG.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20261222T141557/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261222T141557`


### 2026-12-22 14:10 — car_marquee V1.12 STA NTP IP scroll

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/car_marquee/car_marquee.ino\`, \`Проекты/Arduino/firmware/car_marquee/README.md\`, \`Проекты/Arduino/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261222T141052/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261222T141052`


### 2026-12-22 14:09 — car_marquee V1.11 HHMM blink left temp

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/car_marquee/car_marquee.ino\`, \`Проекты/Arduino/firmware/car_marquee/README.md\`, \`Проекты/Arduino/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261222T140932/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261222T140932`


### 2026-12-22 14:04 — car_marquee V1.11 HH:MM blink left temp

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/car_marquee/car_marquee.ino\`, \`Проекты/Arduino/firmware/car_marquee/README.md\`, \`Проекты/Arduino/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261222T140443/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261222T140443`


### 2026-12-22 14:04 — car_marquee V1.10 time 15s

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/car_marquee/car_marquee.ino\`, \`Проекты/Arduino/firmware/car_marquee/README.md\`, \`Проекты/Arduino/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261222T140411/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261222T140411`


### 2026-12-22 14:00 — car_marquee V1.10 time hold longer

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/car_marquee/car_marquee.ino\`, \`Проекты/Arduino/firmware/car_marquee/README.md\`, \`Проекты/Arduino/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261222T140007/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261222T140007`


### 2026-12-22 13:54 — DHT11 GPIO2 stuck low diagnosis

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/car_marquee/car_marquee.ino\`, \`Проекты/Arduino/firmware/car_marquee/README.md\`, \`Проекты/Arduino/CHANGELOG.md\`, \`Платы и модули/DHT11/PINOUT.md\`
- **Снимок:** `.cursor/backups/20261222T135421/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261222T135421`


### 2026-12-22 13:52 — car_marquee V1.9 DHT retry debug

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/car_marquee/car_marquee.ino\`, \`Проекты/Arduino/firmware/car_marquee/README.md\`, \`Проекты/Arduino/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261222T135247/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261222T135247`


### 2026-12-22 13:38 — car_marquee V1.8 DHT11 GPIO2

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/car_marquee/car_marquee.ino\`, \`Проекты/Arduino/firmware/car_marquee/README.md\`, \`Проекты/Arduino/CHANGELOG.md\`, \`Проекты/Arduino/boards/esp32-c3-mini/README.md\`, \`Платы и модули/DHT11/README.md\`, \`Платы и модули/DHT11/PINOUT.md\`, \`Платы и модули/DHT11/TECH_SUMMARY.md\`, \`.cursor/rules/module-docs-priority.mdc\`
- **Снимок:** `.cursor/backups/20261222T133802/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261222T133802`


### 2026-12-22 13:35 — car_marquee V1.8 before DHT11

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/car_marquee/car_marquee.ino\`, \`Проекты/Arduino/firmware/car_marquee/README.md\`, \`Проекты/Arduino/CHANGELOG.md\`, \`.cursor/rules/module-docs-priority.mdc\`
- **Снимок:** `.cursor/backups/20261222T133555/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261222T133555`


### 2026-12-22 13:23 — car_marquee V1.7 static time date swap

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/car_marquee/car_marquee.ino\`, \`Проекты/Arduino/firmware/car_marquee/README.md\`, \`Проекты/Arduino/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261222T132306/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261222T132306`


### 2026-12-22 13:12 — car_marquee V1.6 date DD:MM:YY

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/car_marquee/car_marquee.ino\`, \`Проекты/Arduino/firmware/car_marquee/README.md\`, \`Проекты/Arduino/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261222T131232/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261222T131232`


### 2026-12-22 13:00 — car_marquee V1.5 time date cycle

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/car_marquee/car_marquee.ino\`, \`Проекты/Arduino/firmware/car_marquee/README.md\`, \`Проекты/Arduino/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261222T130059/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261222T130059`


### 2026-12-22 12:56 — car_marquee V1.4 web brightness

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/car_marquee/car_marquee.ino\`, \`Проекты/Arduino/firmware/car_marquee/README.md\`, \`Проекты/Arduino/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261222T125650/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261222T125650`


### 2026-12-22 12:55 — car_marquee V1.3 web checkboxes time date phone sync

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/car_marquee/car_marquee.ino\`, \`Проекты/Arduino/firmware/car_marquee/README.md\`, \`Проекты/Arduino/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261222T125538/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261222T125538`


### 2026-12-22 12:01 — car_marquee V1.2 CLOCK/LATCH 5V через shifter

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/car_marquee/car_marquee.ino\`, \`Проекты/Arduino/firmware/car_marquee/README.md\`, \`Проекты/Arduino/CHANGELOG.md\`, \`Платы и модули/CAR_3-750S/README.md\`
- **Снимок:** `.cursor/backups/20261222T120152/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261222T120152`


### 2026-12-22 10:58 — car_marquee V1.1 web AP + 2 shifters

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/car_marquee\`, \`Проекты/Arduino/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261222T105849/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261222T105849`


### 2026-12-22 10:55 — car_marquee ESP32-C3 бегущая строка

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/car_marquee\`, \`Проекты/Arduino/CHANGELOG.md\`, \`Проекты/Arduino/firmware/README.md\`, \`Проекты/Arduino/boards/esp32-c3-mini/README.md\`, \`Платы и модули/CAR_3-750S/README.md\`
- **Снимок:** `.cursor/backups/20261222T105507/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261222T105507`


### 2026-12-21 17:52 — Pi3 Wi-Fi autoconnect off, profiles kept

- **Агент:** cursor
- **Проект:** ai_assistant
- **Файлы:** \`AGENTS.d/pi3.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20261221T175217/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261221T175217`


### 2026-12-21 17:46 — Pi3 VPN space на NL 89.105.206.154 + watchdog

- **Агент:** cursor
- **Проект:** vless-space-vpn
- **Файлы:** \`Проекты/vless-space-vpn/downloads/config.space.pi3.json\`, \`Проекты/vless-space-vpn/scripts/pi3-vpn-watchdog.sh\`, \`Проекты/vless-space-vpn/scripts/vpn-switch-pi3.sh\`, \`Проекты/vless-space-vpn/CHANGELOG.md\`, \`Проекты/vless-space-vpn/README.md\`, \`Проекты/vless-space-vpn/notes/INSTANCE.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`, \`AGENTS.d/pi5.md\`
- **Снимок:** `.cursor/backups/20261221T174615/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261221T174615`


### 2026-12-21 13:10 — Сводка сети Deye за неделю 2026-12-21

- **Агент:** cursor
- **Проект:** ai_assistant
- **Файлы:** \`Платы и модули/Солнечные_инверторы/Deye_SUN-6.6K-OG03LP1-EU-AM2/notes/GRID_WEEK_2026-12-21.md\`, \`Платы и модули/Солнечные_инверторы/Deye_SUN-6.6K-OG03LP1-EU-AM2/notes/README.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20261221T131004/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261221T131004`


### 2026-12-21 12:57 — Deye OpenAPI: контекст chat/handoff после создания приложения

- **Агент:** cursor
- **Проект:** ai_assistant
- **Файлы:** \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20261221T125750/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261221T125750`


### 2026-12-21 08:59 — камера электроцех удалена из HA Pi5 2026-12-21

- **Агент:** cursor
- **Проект:** Apple HomeKit accessory
- **Файлы:** \`Проекты/Apple HomeKit accessory/home_assistant/config/.storage/lovelace.lovelace\`, \`Проекты/Apple HomeKit accessory/home_assistant/config/.storage/core.config_entries\`, \`Проекты/Apple HomeKit accessory/home_assistant/config/.storage/core.entity_registry\`, \`Проекты/Apple HomeKit accessory/home_assistant/config/.storage/core.device_registry\`, \`Проекты/Apple HomeKit accessory/home_assistant/config/configuration.yaml\`, \`Проекты/Apple HomeKit accessory/home_assistant/CHANGELOG.md\`, \`Платы и модули/Hikvision_DS-2CD2122FWD-IS/README.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20261221T085951/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261221T085951`


### 2026-12-21 08:54 — перед удалением камеры электроцех из HA Pi5

- **Агент:** cursor
- **Проект:** Apple HomeKit accessory
- **Файлы:** \`Проекты/Apple HomeKit accessory/home_assistant/config/.storage/lovelace.lovelace\`, \`Проекты/Apple HomeKit accessory/home_assistant/config/.storage/core.config_entries\`, \`Проекты/Apple HomeKit accessory/home_assistant/config/.storage/core.entity_registry\`, \`Проекты/Apple HomeKit accessory/home_assistant/config/.storage/core.device_registry\`, \`Проекты/Apple HomeKit accessory/home_assistant/config/packages/hikvision_elektrotsekh.yaml\`, \`Проекты/Apple HomeKit accessory/home_assistant/config/configuration.yaml\`, \`Проекты/Apple HomeKit accessory/home_assistant/CHANGELOG.md\`, \`Платы и модули/Hikvision_DS-2CD2122FWD-IS/README.md\`
- **Снимок:** `.cursor/backups/20261221T085453/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261221T085453`


### 2026-12-21 07:58 — NetBird Pi5 0.85.1→0.85.2, контекст chat/handoff 2026-12-21

- **Агент:** cursor
- **Проект:** ai_assistant
- **Файлы:** \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20261221T075801/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261221T075801`


### 2026-12-18 16:15 — V1.16 bitbang IR

- **Агент:** cursor
- **Проект:** CAR_3-750S
- **Файлы:** \`Платы и модули/CAR_3-750S/firmware/clock/main.c\`, \`Платы и модули/CAR_3-750S/firmware/clock/car_clock.hex\`, \`Платы и модули/CAR_3-750S/firmware/AIC_ISP.md\`
- **Снимок:** `.cursor/backups/20261218T161554/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261218T161554`


### 2026-12-18 16:12 — V1.15 IR d init fix

- **Агент:** cursor
- **Проект:** CAR_3-750S
- **Файлы:** \`Платы и модули/CAR_3-750S/firmware/clock/car_clock.hex\`
- **Снимок:** `.cursor/backups/20261218T161215/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261218T161215`


### 2026-12-18 16:12 — V1.15 IR capture blank

- **Агент:** cursor
- **Проект:** CAR_3-750S
- **Файлы:** \`Платы и модули/CAR_3-750S/firmware/clock/main.c\`, \`Платы и модули/CAR_3-750S/firmware/clock/car_clock.hex\`
- **Снимок:** `.cursor/backups/20261218T161205/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261218T161205`


### 2026-12-18 16:09 — V1.14 light ISR no scan pause

- **Агент:** cursor
- **Проект:** CAR_3-750S
- **Файлы:** \`Платы и модули/CAR_3-750S/firmware/clock/main.c\`, \`Платы и модули/CAR_3-750S/firmware/clock/car_clock.hex\`
- **Снимок:** `.cursor/backups/20261218T160936/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261218T160936`


### 2026-12-18 16:06 — V1.13 stb_remote mode2 decode

- **Агент:** cursor
- **Проект:** CAR_3-750S
- **Файлы:** \`Платы и модули/CAR_3-750S/firmware/clock/main.c\`, \`Платы и модули/CAR_3-750S/firmware/clock/car_clock.hex\`, \`Платы и модули/CAR_3-750S/notes/stb_remote.json\`
- **Снимок:** `.cursor/backups/20261218T160637/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261218T160637`


### 2026-12-18 15:51 — V1.12 IR pulse capture

- **Агент:** cursor
- **Проект:** CAR_3-750S
- **Файлы:** \`Платы и модули/CAR_3-750S/firmware/clock/main.c\`, \`Платы и модули/CAR_3-750S/firmware/clock/car_clock.hex\`
- **Снимок:** `.cursor/backups/20261218T155145/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261218T155145`


### 2026-12-18 15:46 — V1.11 Vol brightness

- **Агент:** cursor
- **Проект:** CAR_3-750S
- **Файлы:** \`Платы и модули/CAR_3-750S/firmware/clock/car_clock.hex\`
- **Снимок:** `.cursor/backups/20261218T154620/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261218T154620`


### 2026-12-18 15:43 — V1.10 IR mid-lead fix

- **Агент:** cursor
- **Проект:** CAR_3-750S
- **Файлы:** \`Платы и модули/CAR_3-750S/firmware/clock/car_clock.hex\`, \`Платы и модули/CAR_3-750S/firmware/clock/main.c\`
- **Снимок:** `.cursor/backups/20261218T154359/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261218T154359`


### 2026-12-18 15:41 — V1.9 WDT + ISP notes

- **Агент:** cursor
- **Проект:** CAR_3-750S
- **Файлы:** \`Платы и модули/CAR_3-750S/firmware\`
- **Снимок:** `.cursor/backups/20261218T154125/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261218T154125`


### 2026-12-18 15:37 — V1.8 IR SM in timer

- **Агент:** cursor
- **Проект:** CAR_3-750S
- **Файлы:** \`Платы и модули/CAR_3-750S/firmware/clock/car_clock.hex\`, \`Платы и модули/CAR_3-750S/firmware/clock/main.c\`
- **Снимок:** `.cursor/backups/20261218T153717/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261218T153717`


### 2026-12-18 15:33 — V1.7 NEC sample decode

- **Агент:** cursor
- **Проект:** CAR_3-750S
- **Файлы:** \`Платы и модули/CAR_3-750S/firmware/clock\`
- **Снимок:** `.cursor/backups/20261218T153341/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261218T153341`


### 2026-12-18 15:30 — V1.6 NEC LSB-first + menu IR

- **Агент:** cursor
- **Проект:** CAR_3-750S
- **Файлы:** \`Платы и модули/CAR_3-750S/firmware/clock\`, \`Платы и модули/CAR_3-750S/notes/demo_пульт_chatgpt.png\`
- **Снимок:** `.cursor/backups/20261218T153029/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261218T153029`


### 2026-12-18 15:27 — V1.5 IR + colon 2Hz

- **Агент:** cursor
- **Проект:** CAR_3-750S
- **Файлы:** \`Платы и модули/CAR_3-750S/firmware/clock\`
- **Снимок:** `.cursor/backups/20261218T152719/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261218T152719`


### 2026-12-18 15:24 — V1.4 less flicker + colon blink

- **Агент:** cursor
- **Проект:** CAR_3-750S
- **Файлы:** \`Платы и модули/CAR_3-750S/firmware/clock\`
- **Снимок:** `.cursor/backups/20261218T152456/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261218T152456`


### 2026-12-18 15:22 — colon blink 1Hz via ss

- **Агент:** cursor
- **Проект:** CAR_3-750S
- **Файлы:** \`Платы и модули/CAR_3-750S/firmware/clock/main.c\`, \`Платы и модули/CAR_3-750S/firmware/clock/car_clock.hex\`
- **Снимок:** `.cursor/backups/20261218T152244/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261218T152244`


### 2026-12-18 15:20 — fix sbit CLOCK/LATCH 0xA3/0xA4

- **Агент:** cursor
- **Проект:** CAR_3-750S
- **Файлы:** \`Платы и модули/CAR_3-750S/firmware/clock/main.c\`, \`Платы и модули/CAR_3-750S/firmware/clock/car_clock.hex\`
- **Снимок:** `.cursor/backups/20261218T152046/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261218T152046`


### 2026-12-18 13:57 — clock V1.3 по рабочему коду пользователя

- **Агент:** cursor
- **Проект:** CAR_3-750S
- **Файлы:** \`Платы и модули/CAR_3-750S/firmware/clock\`
- **Снимок:** `.cursor/backups/20261218T135736/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261218T135736`


### 2026-12-18 13:53 — Прошивка часов car_clock.hex + stcgal + flash script

- **Агент:** cursor
- **Проект:** CAR_3-750S
- **Файлы:** \`Платы и модули/CAR_3-750S/firmware\`, \`Платы и модули/CAR_3-750S/README.md\`
- **Снимок:** `.cursor/backups/20261218T135329/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261218T135329`


### 2026-12-18 13:46 — Изучены downloads, папка LED_панель→CAR_3-750S, заполнены TECH/PINOUT/README

- **Агент:** cursor
- **Проект:** CAR_3-750S
- **Файлы:** \`Платы и модули/CAR_3-750S\`, \`.cursor/rules/module-docs-priority.mdc\`
- **Снимок:** `.cursor/backups/20261218T134625/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261218T134625`


### 2026-12-18 13:42 — Каркас папки модуля LED_панель

- **Агент:** cursor
- **Проект:** LED_панель
- **Файлы:** \`Платы и модули/LED_панель\`, \`.cursor/rules/module-docs-priority.mdc\`
- **Снимок:** `.cursor/backups/20261218T134212/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261218T134212`


### 2026-12-15 15:08 — факт 03=GPB заряд с сети

- **Агент:** cursor
- **Проект:** solar-inverters
- **Файлы:** \`Платы и модули/Солнечные_инверторы/SILAsolution_2500MH-12/notes/НАСТРОЙКИ_АКБ_4S_230Ah.md\`, \`Платы и модули/Солнечные_инверторы/SILAsolution_2500MH-12/scripts/generate_settings_pdf.py\`, \`Платы и модули/Солнечные_инверторы/SILAsolution_2500MH-12/generated/НАСТРОЙКИ_SILAsolution_2500MH-12_АКБ_4S_230Ah.pdf\`
- **Снимок:** `.cursor/backups/20261215T150805/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261215T150805`


### 2026-12-14 15:49 — заливка рабочего профиля + сеть 50A

- **Агент:** cursor
- **Проект:** Must_PV18-4024_PRO_II
- **Файлы:** \`Платы и модули/Солнечные_инверторы/Must_PV18-4024_PRO_II/CHANGELOG.md\`, \`Платы и модули/Солнечные_инверторы/Must_PV18-4024_PRO_II/applied-settings/inverter_working.json\`, \`Платы и модули/Солнечные_инверторы/Must_PV18-4024_PRO_II/applied-settings/inverter_working.txt\`, \`Платы и модули/Солнечные_инверторы/Must_PV18-4024_PRO_II/applied-settings/WORKING_PROFILE.md\`
- **Снимок:** `.cursor/backups/20261214T154918/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261214T154918`


### 2026-12-14 14:42 — SSR BOM + PDF manual

- **Агент:** cursor
- **Проект:** PB_MCU01_H503A
- **Файлы:** \`Платы и модули/PB_MCU01_H503A/firmware/ch4200_heat_charge/notes/BOM.md\`, \`Платы и модули/PB_MCU01_H503A/firmware/ch4200_heat_charge/generated/CH4200_heat_charge_описание_2026-12-14.pdf\`, \`Платы и модули/PB_MCU01_H503A/firmware/ch4200_heat_charge/PINOUT.md\`, \`Платы и модули/PB_MCU01_H503A/firmware/ch4200_heat_charge/README.md\`, \`Платы и модули/PB_MCU01_H503A/firmware/ch4200_heat_charge/scripts/generate_manual_pdf.py\`
- **Снимок:** `.cursor/backups/20261214T144219/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261214T144219`


### 2026-12-14 14:39 — ch4200_heat_charge v0.1.0

- **Агент:** cursor
- **Проект:** PB_MCU01_H503A
- **Файлы:** \`Платы и модули/PB_MCU01_H503A/firmware/ch4200_heat_charge\`, \`Платы и модули/PB_MCU01_H503A/PINOUT.md\`
- **Снимок:** `.cursor/backups/20261214T143936/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261214T143936`


### 2026-12-14 13:17 — privacy 152-ФЗ локализация

- **Агент:** cursor
- **Проект:** krimsvet
- **Файлы:** \`Проекты/krimsvet/site/privacy/index.html\`, \`Проекты/krimsvet/notes/KRIMSVET_аудит_просили_сделано_2026-12-14.pdf\`
- **Снимок:** `.cursor/backups/20261214T131744/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261214T131744`


### 2026-12-14 13:11 — PDF аудит просили/сделано

- **Агент:** cursor
- **Проект:** krimsvet
- **Файлы:** \`Проекты/krimsvet/scripts/generate_audit_done_table_pdf.py\`, \`Проекты/krimsvet/notes/KRIMSVET_аудит_просили_сделано.pdf\`, \`Проекты/krimsvet/notes/KRIMSVET_аудит_просили_сделано_2026-12-14.pdf\`
- **Снимок:** `.cursor/backups/20261214T131106/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261214T131106`


### 2026-12-14 13:09 — реквизиты ЭЛЬТАВР

- **Агент:** cursor
- **Проект:** krimsvet
- **Файлы:** \`Проекты/krimsvet/notes/REQUISITES.md\`, \`Проекты/krimsvet/site/kontakty/index.html\`, \`Проекты/krimsvet/site/privacy/index.html\`, \`Проекты/krimsvet/notes/YANDEX_SETUP.md\`
- **Снимок:** `.cursor/backups/20261214T130949/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261214T130949`


### 2026-12-14 13:08 — калькулятор: назад и смена раннего выбора

- **Агент:** cursor
- **Проект:** krimsvet
- **Файлы:** \`Проекты/krimsvet/site/app.js\`, \`Проекты/krimsvet/site/styles.css\`, \`Проекты/krimsvet/CHANGELOG.md\`, \`Проекты/krimsvet/credentials/README.md\`
- **Снимок:** `.cursor/backups/20261214T130851/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261214T130851`


### 2026-12-14 12:41 — README Drive PDF link

- **Агент:** cursor
- **Проект:** krimsvet
- **Файлы:** \`Проекты/krimsvet/README.md\`
- **Снимок:** `.cursor/backups/20261214T124129/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261214T124129`


### 2026-12-14 12:41 — PDF аудита на Drive

- **Агент:** cursor
- **Проект:** krimsvet
- **Файлы:** \`Проекты/krimsvet/scripts/generate_audit_done_table_pdf.py\`, \`Проекты/krimsvet/notes/KRIMSVET_аудит_просили_сделано_2026-12-14.pdf\`, \`Проекты/krimsvet/notes/KRIMSVET_аудит_просили_сделано.pdf\`, \`Проекты/krimsvet/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261214T124121/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261214T124121`


### 2026-12-14 12:37 — цели Метрики + docs

- **Агент:** cursor
- **Проект:** krimsvet
- **Файлы:** \`Проекты/krimsvet/notes/YANDEX_SETUP.md\`, \`Проекты/krimsvet/scripts/generate_audit_done_table_pdf.py\`, \`Проекты/krimsvet/notes/KRIMSVET_аудит_просили_сделано_2026-12-14.pdf\`, \`Проекты/krimsvet/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261214T123719/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261214T123719`


### 2026-12-14 12:02 — address Akyar 33

- **Агент:** cursor
- **Проект:** krimsvet
- **Файлы:** \`Проекты/krimsvet/site/kontakty/index.html\`, \`Проекты/krimsvet/site/llms.txt\`, \`Проекты/krimsvet/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261214T120235/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261214T120235`


### 2026-12-14 11:58 — kontakty address yandex map

- **Агент:** cursor
- **Проект:** krimsvet
- **Файлы:** \`Проекты/krimsvet/site/kontakty/index.html\`, \`Проекты/krimsvet/site/styles.css\`, \`Проекты/krimsvet/site/llms.txt\`, \`Проекты/krimsvet/site/sitemap.xml\`, \`Проекты/krimsvet/CHANGELOG.md\`, \`Проекты/krimsvet/notes/AI_OPTIMIZATION.md\`
- **Снимок:** `.cursor/backups/20261214T115826/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261214T115826`


### 2026-12-14 11:00 — факт 18=11.6 / 19=11.2 на листе настроек

- **Агент:** cursor
- **Проект:** solar-inverters
- **Файлы:** \`Платы и модули/Солнечные_инверторы/SILAsolution_2500MH-12/notes/НАСТРОЙКИ_АКБ_4S_230Ah.md\`, \`Платы и модули/Солнечные_инверторы/SILAsolution_2500MH-12/scripts/generate_settings_pdf.py\`, \`Платы и модули/Солнечные_инверторы/SILAsolution_2500MH-12/generated/НАСТРОЙКИ_SILAsolution_2500MH-12_АКБ_4S_230Ah.pdf\`
- **Снимок:** `.cursor/backups/20261214T110022/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261214T110022`


### 2026-12-11 14:10 — PDF настроек 2500MH-12 под АКБ 4S

- **Агент:** cursor
- **Проект:** solar-inverters
- **Файлы:** \`Платы и модули/Солнечные_инверторы/SILAsolution_2500MH-12/generated/НАСТРОЙКИ_SILAsolution_2500MH-12_АКБ_4S_230Ah.pdf\`, \`Платы и модули/Солнечные_инверторы/SILAsolution_2500MH-12/scripts/generate_settings_pdf.py\`, \`Платы и модули/Солнечные_инверторы/SILAsolution_2500MH-12/notes/НАСТРОЙКИ_АКБ_4S_230Ah.md\`, \`Платы и модули/Солнечные_инверторы/SILAsolution_2500MH-12/README.md\`
- **Снимок:** `.cursor/backups/20261211T141012/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261211T141012`


### 2026-12-11 14:04 — только RU v5.2 мануал

- **Агент:** cursor
- **Проект:** solar-inverters
- **Файлы:** \`Платы и модули/Солнечные_инверторы/SILAsolution_2500MH-12\`
- **Снимок:** `.cursor/backups/20261211T140458/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261211T140458`


### 2026-12-11 14:03 — RU мануал v5.2 + исправление карты меню 17/20/21

- **Агент:** cursor
- **Проект:** solar-inverters
- **Файлы:** \`Платы и модули/Солнечные_инверторы/SILAsolution_2500MH-12\`
- **Снимок:** `.cursor/backups/20261211T140328/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261211T140328`


### 2026-12-11 13:40 — LCD профиль 2500MH-12 под АКБ 4S

- **Агент:** cursor
- **Проект:** solar-inverters
- **Файлы:** \`Платы и модули/Солнечные_инверторы/SILAsolution_2500MH-12/notes/НАСТРОЙКИ_АКБ_4S_230Ah.md\`, \`Платы и модули/Солнечные_инверторы/SILAsolution_2500MH-12/README.md\`, \`Платы и модули/Солнечные_инверторы/SILAsolution_2500MH-12/TECH_SUMMARY.md\`
- **Снимок:** `.cursor/backups/20261211T134008/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261211T134008`


### 2026-12-11 13:38 — папка SILAsolution_2500MH-12

- **Агент:** cursor
- **Проект:** solar-inverters
- **Файлы:** \`Платы и модули/Солнечные_инверторы/SILAsolution_2500MH-12\`, \`Платы и модули/Солнечные_инверторы/README.md\`, \`.cursor/rules/module-docs-priority.mdc\`
- **Снимок:** `.cursor/backups/20261211T133806/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261211T133806`


### 2026-12-10 18:27 — PDF что нужно для остального

- **Агент:** cursor
- **Проект:** krimsvet
- **Файлы:** \`Проекты/krimsvet/notes/KRIMSVET_что_нужно_для_остального_2026-12-10.pdf\`, \`Проекты/krimsvet/scripts/generate_audit_needs_pdf.py\`, \`Проекты/krimsvet/CHANGELOG.md\`, \`Проекты/krimsvet/README.md\`
- **Снимок:** `.cursor/backups/20261210T182740/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261210T182740`


### 2026-12-10 18:21 — таблица аудит просили/сделано

- **Агент:** cursor
- **Проект:** krimsvet
- **Файлы:** \`Проекты/krimsvet/notes/KRIMSVET_аудит_просили_сделано_2026-12-10.pdf\`, \`Проекты/krimsvet/scripts/generate_audit_done_table_pdf.py\`, \`Проекты/krimsvet/CHANGELOG.md\`, \`Проекты/krimsvet/README.md\`
- **Снимок:** `.cursor/backups/20261210T182118/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261210T182118`


### 2026-12-10 18:13 — ChatGPT PDF + сравнение на Drive

- **Агент:** cursor
- **Проект:** krimsvet
- **Файлы:** \`Проекты/krimsvet/notes/KRIMSVET_control_ChatGPT_2026-12-10.pdf\`, \`Проекты/krimsvet/notes/KRIMSVET_сравнение_ChatGPT_vs_Джарвис_2026-12-10.pdf\`, \`Проекты/krimsvet/scripts/generate_audit_compare_pdf.py\`, \`Проекты/krimsvet/CHANGELOG.md\`, \`Проекты/krimsvet/README.md\`
- **Снимок:** `.cursor/backups/20261210T181332/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261210T181332`


### 2026-12-10 18:04 — PDF сверка аудита 30.11 с сайтом

- **Агент:** cursor
- **Проект:** krimsvet
- **Файлы:** \`Проекты/krimsvet/notes/KRIMSVET_audit_gap_2026-12-10.pdf\`, \`Проекты/krimsvet/scripts/generate_audit_gap_pdf.py\`, \`Проекты/krimsvet/CHANGELOG.md\`, \`Проекты/krimsvet/README.md\`
- **Снимок:** `.cursor/backups/20261210T180425/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261210T180425`


### 2026-12-10 16:38 — hours to topbar

- **Агент:** cursor
- **Проект:** krimsvet
- **Файлы:** \`Проекты/krimsvet/site/styles.css\`, \`Проекты/krimsvet/site/hours-status.js\`, \`Проекты/krimsvet/site/index.html\`, \`Проекты/krimsvet/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261210T163826/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261210T163826`


### 2026-12-10 16:36 — FAQ center fix margin auto

- **Агент:** cursor
- **Проект:** krimsvet
- **Файлы:** \`Проекты/krimsvet/site/styles.css\`, \`Проекты/krimsvet/site/index.html\`, \`Проекты/krimsvet/site/cena/index.html\`, \`Проекты/krimsvet/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261210T163610/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261210T163610`


### 2026-12-10 16:23 — regru_aideny=off, AI bots 200

- **Агент:** cursor
- **Проект:** krimsvet
- **Файлы:** \`Проекты/krimsvet/notes/AI_OPTIMIZATION.md\`, \`Проекты/krimsvet/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261210T162317/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261210T162317`


### 2026-12-10 15:56 — FAQ выровнен по центру в панели

- **Агент:** cursor
- **Проект:** krimsvet
- **Файлы:** \`Проекты/krimsvet/site/styles.css\`, \`Проекты/krimsvet/site/index.html\`, \`Проекты/krimsvet/site/cena/index.html\`
- **Снимок:** `.cursor/backups/20261210T155601/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261210T155601`


### 2026-12-10 15:51 — п.7 аудита ИИ: FAQ llms robots schema

- **Агент:** cursor
- **Проект:** krimsvet
- **Файлы:** \`Проекты/krimsvet/site/robots.txt\`, \`Проекты/krimsvet/site/llms.txt\`, \`Проекты/krimsvet/site/styles.css\`, \`Проекты/krimsvet/site/index.html\`, \`Проекты/krimsvet/site/cena/index.html\`, \`Проекты/krimsvet/notes/AI_OPTIMIZATION.md\`, \`Проекты/krimsvet/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261210T155136/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261210T155136`


### 2026-12-10 15:24 — убрана схема 3x3 — нет связи с ГВО

- **Агент:** cursor
- **Проект:** krimsvet
- **Файлы:** \`Проекты/krimsvet/site/karta-otklyucheniy/index.html\`, \`Проекты/krimsvet/site/styles.css\`, \`Проекты/krimsvet/site/llms.txt\`, \`Проекты/krimsvet/CHANGELOG.md\`, \`Проекты/krimsvet/notes/crimea-energy/SOURCE.md\`
- **Снимок:** `.cursor/backups/20261210T152430/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261210T152430`


### 2026-12-10 15:23 — пояснения ГВО ГОЭ ГОМ на странице отключений

- **Агент:** cursor
- **Проект:** krimsvet
- **Файлы:** \`Проекты/krimsvet/site/karta-otklyucheniy/index.html\`, \`Проекты/krimsvet/site/styles.css\`, \`Проекты/krimsvet/CHANGELOG.md\`, \`Проекты/krimsvet/notes/crimea-energy/SOURCE.md\`
- **Снимок:** `.cursor/backups/20261210T152304/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261210T152304`


### 2026-12-10 15:19 — поиск адреса по ГВО на сайте

- **Агент:** cursor
- **Проект:** krimsvet
- **Файлы:** \`Проекты/krimsvet/site/karta-otklyucheniy/index.html\`, \`Проекты/krimsvet/site/gvo-search.js\`, \`Проекты/krimsvet/scripts/parse_gvo_pdf.py\`, \`Проекты/krimsvet/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261210T151923/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261210T151923`


### 2026-12-10 15:03 — ГВО Крымэнерго изучен, страница уточнена

- **Агент:** cursor
- **Проект:** krimsvet
- **Файлы:** \`Проекты/krimsvet/site/karta-otklyucheniy/index.html\`, \`Проекты/krimsvet/notes/crimea-energy/SOURCE.md\`
- **Снимок:** `.cursor/backups/20261210T150343/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261210T150343`


### 2026-12-10 14:56 — карта отключений Крыма

- **Агент:** cursor
- **Проект:** krimsvet
- **Файлы:** \`Проекты/krimsvet/site/karta-otklyucheniy/index.html\`, \`Проекты/krimsvet/site/outage-map.js\`, \`Проекты/krimsvet/site/styles.css\`, \`Проекты/krimsvet/site/app.js\`, \`Проекты/krimsvet/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261210T145602/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261210T145602`


### 2026-12-10 14:42 — индикатор открыто/закрыто

- **Агент:** cursor
- **Проект:** krimsvet
- **Файлы:** \`Проекты/krimsvet/site/hours-status.js\`, \`Проекты/krimsvet/site/styles.css\`, \`Проекты/krimsvet/site/index.html\`
- **Снимок:** `.cursor/backups/20261210T144226/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261210T144226`


### 2026-12-10 14:40 — режим пн-пт 9-17

- **Агент:** cursor
- **Проект:** krimsvet
- **Файлы:** \`Проекты/krimsvet/site/index.html\`, \`Проекты/krimsvet/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261210T144019/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261210T144019`


### 2026-12-10 13:26 — полировка футер/dom/privacy 20261210b

- **Агент:** cursor
- **Проект:** krimsvet
- **Файлы:** \`Проекты/krimsvet/site/index.html\`, \`Проекты/krimsvet/site/kvartira/index.html\`, \`Проекты/krimsvet/site/dom/index.html\`, \`Проекты/krimsvet/site/cena/index.html\`, \`Проекты/krimsvet/site/privacy/index.html\`, \`Проекты/krimsvet/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261210T132634/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261210T132634`


### 2026-12-10 13:20 — этап 1: форма, 140к, privacy, Schema/404/fonts

- **Агент:** cursor
- **Проект:** krimsvet
- **Файлы:** \`Проекты/krimsvet/README.md\`, \`Проекты/krimsvet/CHANGELOG.md\`, \`Проекты/krimsvet/site/index.html\`, \`Проекты/krimsvet/site/app.js\`, \`Проекты/krimsvet/site/styles.css\`, \`Проекты/krimsvet/site/privacy/index.html\`, \`Проекты/krimsvet/site/404.html\`, \`Проекты/krimsvet/site/fonts.css\`, \`Проекты/krimsvet/site/llms.txt\`, \`Проекты/krimsvet/site/.htaccess\`
- **Снимок:** `.cursor/backups/20261210T132052/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261210T132052`


### 2026-12-09 10:25 — master 0.1.1: не суммировать OCP, только факт. ток

- **Агент:** cursor
- **Проект:** ESP32-S3-RS485-CAN
- **Файлы:** \`Платы и модули/ESP32-S3-RS485-CAN/firmware/jk_bank_common/src/bank_agg.cpp\`, \`Платы и модули/ESP32-S3-RS485-CAN/firmware/jk_bank_common/include/bank_agg.h\`, \`Платы и модули/ESP32-S3-RS485-CAN/firmware/jk_bank_master/src/main.cpp\`, \`Платы и модули/ESP32-S3-RS485-CAN/firmware/jk_bank_master/src/pylon_can.cpp\`, \`Платы и модули/ESP32-S3-RS485-CAN/firmware/jk_bank_master/platformio.ini\`, \`Платы и модули/ESP32-S3-RS485-CAN/firmware/jk_bank_master/README.md\`, \`Платы и модули/ESP32-S3-RS485-CAN/firmware/jk_bank_common/README.md\`
- **Снимок:** `.cursor/backups/20261209T102501/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261209T102501`


### 2026-12-08 15:52 — BLE name AKB-4S-235

- **Агент:** cursor
- **Проект:** JK_B2A8S20P
- **Файлы:** \`Платы и модули/BMS/JK_B2A8S20P/notes/INSTANCE_C847805314B1.md\`, \`Платы и модули/BMS/JK_B2A8S20P/scripts/jk_ble_apply_4s_230.py\`, \`Платы и модули/BMS/JK_B2A8S20P/notes/ble_name_235_2026-12-08_1551.json\`
- **Снимок:** `.cursor/backups/20261208T155257/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261208T155257`


### 2026-12-08 15:31 — capacity 235Ah for MAC 14:B1

- **Агент:** cursor
- **Проект:** JK_B2A8S20P
- **Файлы:** \`Платы и модули/BMS/JK_B2A8S20P/notes/INSTANCE_C847805314B1.md\`, \`Платы и модули/BMS/JK_B2A8S20P/scripts/jk_ble_apply_4s_230.py\`, \`Платы и модули/BMS/JK_B2A8S20P/notes/capacity_235_C847805314B1_2026-12-08_1529.json\`
- **Снимок:** `.cursor/backups/20261208T153100/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261208T153100`


### 2026-12-08 15:09 — apply 4S230 profile + BLE name to MAC 14:B1

- **Агент:** cursor
- **Проект:** JK_B2A8S20P
- **Файлы:** \`Платы и модули/BMS/JK_B2A8S20P/scripts/jk_ble_apply_4s_230.py\`, \`Платы и модули/BMS/JK_B2A8S20P/notes/INSTANCE_C847805314B1.md\`, \`Платы и модули/BMS/JK_B2A8S20P/notes/apply_4s_230_C847805314B1_2026-12-08_1504.json\`, \`Платы и модули/BMS/JK_B2A8S20P/README.md\`
- **Снимок:** `.cursor/backups/20261208T150936/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261208T150936`


### 2026-12-08 13:47 — основные декодеры Hakadi+Xiho RU

- **Агент:** cursor
- **Проект:** LiFePO4_Cell_QR_Decoder
- **Файлы:** \`Платы и модули/LiFePO4_Cell_QR_Decoder/scripts/decode_cell_qr.py\`, \`Платы и модули/LiFePO4_Cell_QR_Decoder/TECH_SUMMARY.md\`, \`Платы и модули/LiFePO4_Cell_QR_Decoder/source_url.txt\`, \`Платы и модули/LiFePO4_Cell_QR_Decoder/README.md\`
- **Снимок:** `.cursor/backups/20261208T134753/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261208T134753`


### 2026-12-08 10:43 — Установка Obscura 0.2.8 + MCP + правило вместо Chromium

- **Агент:** cursor
- **Проект:** obscura
- **Файлы:** \`Проекты/obscura/README.md\`, \`Проекты/obscura/CHANGELOG.md\`, \`Проекты/obscura/notes/INSTALL_PI5.md\`, \`.cursor/rules/obscura-browser-instead-of-chromium.mdc\`
- **Снимок:** `.cursor/backups/20261208T104352/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261208T104352`


### 2026-12-07 15:09 — office NL 89.105.206.158

- **Агент:** cursor
- **Проект:** vless-space-vpn
- **Файлы:** \`Проекты/vless-space-vpn/downloads/config.space.json\`, \`Проекты/vless-space-vpn/README.md\`, \`Проекты/vless-space-vpn/notes/INSTANCE.md\`, \`Проекты/vless-space-vpn/CHANGELOG.md\`, \`keenetic-routers.md\`, \`Проекты/vless-space-vpn/credentials/netherlands-office.uri\`
- **Снимок:** `.cursor/backups/20261207T150900/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261207T150900`


### 2026-12-07 11:30 — office DE 45.145.40.13

- **Агент:** cursor
- **Проект:** vless-space-vpn
- **Файлы:** \`Проекты/vless-space-vpn/downloads/config.space.json\`, \`Проекты/vless-space-vpn/README.md\`, \`Проекты/vless-space-vpn/notes/INSTANCE.md\`, \`Проекты/vless-space-vpn/CHANGELOG.md\`, \`keenetic-routers.md\`, \`Проекты/vless-space-vpn/credentials/germany-office.uri\`
- **Снимок:** `.cursor/backups/20261207T113024/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261207T113024`


### 2026-12-07 11:14 — Памятка PDF АКБ Эльтавр 48V 235Ah + папка в Солнечные_инверторы

- **Агент:** cursor
- **Проект:** АКБ_ЭЛЬТАВР_48V_235Ah
- **Файлы:** \`Платы и модули/Солнечные_инверторы/АКБ_ЭЛЬТАВР_48V_235Ah\`, \`Платы и модули/Солнечные_инверторы/README.md\`
- **Снимок:** `.cursor/backups/20261207T111419/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261207T111419`


### 2026-12-01 14:49 — CAN Deye: прямой 4-4/5-5 проверен

- **Агент:** cursor
- **Проект:** JK_PB1A16S10P
- **Файлы:** \`Платы и модули/BMS/JK_PB1A16S10P/PINOUT.md\`, \`Платы и модули/BMS/JK_PB1A16S10P/notes/FIRMWARE_AND_PROTOCOLS.md\`, \`Платы и модули/BMS/JK_PB1A16S10P/notes/INSTANCE.md\`, \`Платы и модули/Солнечные_инверторы/Deye_SUN-6.6K-OG03LP1-EU-AM2/notes/JK_PB1A16S10P_CAN.md\`, \`Платы и модули/Солнечные_инверторы/Deye_SUN-6.6K-OG03LP1-EU-AM2/notes/README.md\`
- **Снимок:** `.cursor/backups/20261201T144904/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261201T144904`


### 2026-11-30 10:51 — slave v0.1.2 SSID+addr

- **Агент:** cursor
- **Проект:** ESP32-S3-RS485-CAN
- **Файлы:** \`Платы и модули/ESP32-S3-RS485-CAN/firmware/jk_bank_slave\`
- **Снимок:** `.cursor/backups/20261130T105137/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261130T105137`


### 2026-11-30 10:49 — slave v0.1.1 addr в вебе

- **Агент:** cursor
- **Проект:** ESP32-S3-RS485-CAN
- **Файлы:** \`Платы и модули/ESP32-S3-RS485-CAN/firmware/jk_bank_slave\`
- **Снимок:** `.cursor/backups/20261130T104914/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261130T104914`


### 2026-11-30 10:42 — jk_bank master/slave v0.1.0

- **Агент:** cursor
- **Проект:** ESP32-S3-RS485-CAN
- **Файлы:** \`Платы и модули/ESP32-S3-RS485-CAN/firmware/jk_bank_common\`, \`Платы и модули/ESP32-S3-RS485-CAN/firmware/jk_bank_master\`, \`Платы и модули/ESP32-S3-RS485-CAN/firmware/jk_bank_slave\`, \`Платы и модули/ESP32-S3-RS485-CAN/README.md\`, \`Платы и модули/ESP32-S3-RS485-CAN/TECH_SUMMARY.md\`, \`Платы и модули/ESP32-S3-RS485-CAN/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261130T104239/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261130T104239`


### 2026-11-23 21:43 — Фикс распознавания кодов Curtis

- **Агент:** cursor
- **Проект:** telegram_bot
- **Файлы:** \`Проекты/telegram_bot/bot.py\`, \`Проекты/telegram_bot/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261123T214308/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261123T214308`


### 2026-11-23 21:40 — Напоминание чтения LED Curtis

- **Агент:** cursor
- **Проект:** telegram_bot
- **Файлы:** \`Проекты/telegram_bot/bot.py\`, \`Проекты/telegram_bot/CHANGELOG.md\`, \`Проекты/telegram_bot/knowledge/service/curtis_fault_codes.json\`
- **Снимок:** `.cursor/backups/20261123T214029/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261123T214029`


### 2026-11-23 21:36 — Меню Ошибки Curtis LED

- **Агент:** cursor
- **Проект:** telegram_bot
- **Файлы:** \`Проекты/telegram_bot/bot.py\`, \`Проекты/telegram_bot/CHANGELOG.md\`, \`Проекты/telegram_bot/README.md\`, \`Проекты/telegram_bot/knowledge/service/curtis_fault_codes.json\`, \`Проекты/telegram_bot/knowledge/service/curtis_fault_codes_ru.pdf\`, \`Платы и модули/Электрокары/Curtis_Controller/FAULT_CODES.md\`
- **Снимок:** `.cursor/backups/20261123T213620/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261123T213620`


### 2026-11-23 18:32 — фото домика с чаном

- **Агент:** cursor
- **Проект:** bogatyj-les-ny2027
- **Файлы:** \`Проекты/bogatyj-les-ny2027/README.md\`, \`Проекты/bogatyj-les-ny2027/pic/01_afrejm_eksterier.jpeg\`
- **Снимок:** `.cursor/backups/20261123T183201/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261123T183201`


### 2026-11-23 18:19 — Сводка НГ-2027 Богатый лес

- **Агент:** cursor
- **Проект:** bogatyj-les-ny2027
- **Файлы:** \`Проекты/bogatyj-les-ny2027/README.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20261123T181942/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261123T181942`


### 2026-11-23 17:48 — картбланш весь USDT депозита

- **Агент:** cursor
- **Проект:** bybit
- **Файлы:** \`.cursor/data/bybit-auto-confirm.json\`, \`.cursor/scripts/bybit-auto-trader.py\`, \`.cursor/rules/bybit-watch.mdc\`, \`AGENTS.d/pi5.md\`
- **Снимок:** `.cursor/backups/20261123T174853/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261123T174853`


### 2026-11-20 12:35 — README SoftAP пароль явно

- **Агент:** cursor
- **Проект:** ESP32-S3-RS485-CAN
- **Файлы:** \`Платы и модули/ESP32-S3-RS485-CAN/firmware/jk_ble_pylon_deye/README.md\`
- **Снимок:** `.cursor/backups/20261120T123538/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261120T123538`


### 2026-11-20 11:17 — v0.1.10 убран TX 0x35F

- **Агент:** cursor
- **Проект:** ESP32-S3-RS485-CAN
- **Файлы:** \`Платы и модули/ESP32-S3-RS485-CAN/firmware/jk_ble_pylon_deye/src/pylon_can.cpp\`, \`Платы и модули/ESP32-S3-RS485-CAN/firmware/jk_ble_pylon_deye/platformio.ini\`, \`Платы и модули/ESP32-S3-RS485-CAN/firmware/jk_ble_pylon_deye/README.md\`, \`Платы и модули/ESP32-S3-RS485-CAN/TECH_SUMMARY.md\`, \`Платы и модули/PB_MCU01_H503A/firmware/jk_uart_pylon_deye/src/pylon_can.cpp\`, \`Платы и модули/PB_MCU01_H503A/firmware/jk_uart_pylon_deye/platformio.ini\`, \`Платы и модули/PB_MCU01_H503A/firmware/jk_uart_pylon_deye/README.md\`
- **Снимок:** `.cursor/backups/20261120T111716/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261120T111716`


### 2026-11-20 10:14 — jk_ble_pylon_deye v0.1.8 паритет H503

- **Агент:** cursor
- **Проект:** ESP32-S3-RS485-CAN
- **Файлы:** \`Платы и модули/ESP32-S3-RS485-CAN/firmware/jk_ble_pylon_deye/src/pylon_can.cpp\`, \`Платы и модули/ESP32-S3-RS485-CAN/firmware/jk_ble_pylon_deye/src/jk_ble.cpp\`, \`Платы и модули/ESP32-S3-RS485-CAN/firmware/jk_ble_pylon_deye/include/jk_ble.h\`, \`Платы и модули/ESP32-S3-RS485-CAN/firmware/jk_ble_pylon_deye/include/pylon_can.h\`, \`Платы и модули/ESP32-S3-RS485-CAN/firmware/jk_ble_pylon_deye/platformio.ini\`, \`Платы и модули/ESP32-S3-RS485-CAN/firmware/jk_ble_pylon_deye/README.md\`, \`Платы и модули/ESP32-S3-RS485-CAN/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261120T101445/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261120T101445`


### 2026-11-19 18:42 — месячный монитор аккредитации 09.02.07 + email

- **Агент:** cursor
- **Проект:** artem-study-drive
- **Файлы:** \`Проекты/artem-study-drive/scripts/accreditation-monitor.mjs\`, \`Проекты/artem-study-drive/scripts/monthly-accreditation-check.sh\`, \`Проекты/artem-study-drive/scripts/install-monthly-accreditation-timer.sh\`, \`Проекты/artem-study-drive/config/accreditation-watch.json\`, \`Проекты/artem-study-drive/README.md\`, \`Проекты/artem-study-drive/CHANGELOG.md\`, \`Проекты/artem-study-drive/POLICY.md\`, \`Проекты/artem-study-drive/config/knowledge-base.json\`, \`.cursor/rules/artem-study-drive.mdc\`, \`Проекты/artem-study-drive/data/00_Аккредитация_09.02.07.md\`, \`Проекты/artem-study-drive/data/accreditation-snapshot.json\`
- **Снимок:** `.cursor/backups/20261119T184247/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261119T184247`


### 2026-11-18 15:46 — Kali on space

- **Агент:** cursor
- **Проект:** vless-space-vpn
- **Файлы:** \`Проекты/vless-space-vpn/scripts/vpn-switch-kali.sh\`, \`Проекты/vless-space-vpn/downloads/config.space.kali.json\`, \`Проекты/vless-space-vpn/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261118T154615/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261118T154615`


### 2026-11-18 15:39 — Pi3 Pi5 on space

- **Агент:** cursor
- **Проект:** vless-space-vpn
- **Файлы:** \`Проекты/vless-space-vpn/downloads/config.space.pi3.json\`, \`Проекты/vless-space-vpn/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261118T153907/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261118T153907`


### 2026-11-18 15:31 — retire Fornex, office to space

- **Агент:** cursor
- **Проект:** vless-space-vpn
- **Файлы:** \`Проекты/vless-space-vpn\`, \`Проекты/fornex-vpn-etizer\`, \`.cursor/scripts/install-office-xkeen-space.sh\`, \`.cursor/scripts/install-office-xkeen-fornex-spare.sh\`, \`Проекты/vless-space-vpn/scripts/vpn-switch.sh\`
- **Снимок:** `.cursor/backups/20261118T153101/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261118T153101`


### 2026-11-18 15:25 — VLESS SPACE + vpn-switch space

- **Агент:** cursor
- **Проект:** vless-space-vpn
- **Файлы:** \`Проекты/vless-space-vpn\`, \`Проекты/fornex-vpn-etizer/scripts/vpn-switch.sh\`, \`Проекты/fornex-vpn-etizer/README.md\`, \`Проекты/fornex-vpn-etizer/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261118T152507/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261118T152507`


### 2026-11-17 17:03 — v0.1.10 BAT Ver 0x35F

- **Агент:** cursor
- **Проект:** jk_uart_pylon_deye
- **Файлы:** \`Платы и модули/PB_MCU01_H503A/firmware/jk_uart_pylon_deye/include/jk_telemetry.h\`, \`Платы и модули/PB_MCU01_H503A/firmware/jk_uart_pylon_deye/src/jk_uart.cpp\`, \`Платы и модули/PB_MCU01_H503A/firmware/jk_uart_pylon_deye/src/pylon_can.cpp\`, \`Платы и модули/PB_MCU01_H503A/firmware/jk_uart_pylon_deye/src/main.cpp\`, \`Платы и модули/PB_MCU01_H503A/firmware/jk_uart_pylon_deye/README.md\`, \`Платы и модули/PB_MCU01_H503A/firmware/jk_uart_pylon_deye/releases/jk_uart_pylon_deye_v0.1.10.bin\`
- **Снимок:** `.cursor/backups/20261117T170311/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261117T170311`


### 2026-11-17 16:37 — v0.1.9 limits from JK OCP

- **Агент:** cursor
- **Проект:** jk_uart_pylon_deye
- **Файлы:** \`Платы и модули/PB_MCU01_H503A/firmware/jk_uart_pylon_deye/include/jk_telemetry.h\`, \`Платы и модули/PB_MCU01_H503A/firmware/jk_uart_pylon_deye/src/jk_uart.cpp\`, \`Платы и модули/PB_MCU01_H503A/firmware/jk_uart_pylon_deye/src/pylon_can.cpp\`, \`Платы и модули/PB_MCU01_H503A/firmware/jk_uart_pylon_deye/src/main.cpp\`, \`Платы и модули/PB_MCU01_H503A/firmware/jk_uart_pylon_deye/platformio.ini\`, \`Платы и модули/PB_MCU01_H503A/firmware/jk_uart_pylon_deye/README.md\`, \`Платы и модули/PB_MCU01_H503A/firmware/jk_uart_pylon_deye/releases/jk_uart_pylon_deye_v0.1.9.bin\`
- **Снимок:** `.cursor/backups/20261117T163725/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261117T163725`


### 2026-11-17 16:34 — v0.1.8 JK_FRESH 10s

- **Агент:** cursor
- **Проект:** jk_uart_pylon_deye
- **Файлы:** \`Платы и модули/PB_MCU01_H503A/firmware/jk_uart_pylon_deye/platformio.ini\`, \`Платы и модули/PB_MCU01_H503A/firmware/jk_uart_pylon_deye/src/main.cpp\`, \`Платы и модули/PB_MCU01_H503A/firmware/jk_uart_pylon_deye/include/pylon_can.h\`, \`Платы и модули/PB_MCU01_H503A/firmware/jk_uart_pylon_deye/README.md\`, \`Платы и модули/PB_MCU01_H503A/firmware/jk_uart_pylon_deye/scripts/flash.sh\`, \`Платы и модули/PB_MCU01_H503A/firmware/jk_uart_pylon_deye/releases/jk_uart_pylon_deye_v0.1.8.bin\`
- **Снимок:** `.cursor/backups/20261117T163439/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261117T163439`


### 2026-11-17 15:15 — Happ core error bypass

- **Агент:** cursor
- **Проект:** pc-happ-vpn
- **Файлы:** \`Проекты/pc-happ-vpn/notes/CORE_ERROR_FIX.md\`, \`Проекты/pc-happ-vpn/CHANGELOG.md\`, \`Проекты/pc-happ-vpn/README.md\`, \`Проекты/pc-happ-vpn/scripts/serve-happ-sub.py\`
- **Снимок:** `.cursor/backups/20261117T151522/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261117T151522`


### 2026-11-17 14:59 — LAN sites DNS fix

- **Агент:** cursor
- **Проект:** pc-happ-vpn
- **Файлы:** \`Проекты/pc-happ-vpn/notes/LAN_SITES_FIX.md\`, \`Проекты/pc-happ-vpn/scripts/serve-happ-sub.py\`, \`Проекты/pc-happ-vpn/README.md\`, \`Проекты/pc-happ-vpn/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261117T145943/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261117T145943`


### 2026-11-17 14:41 — fix Happ sub error

- **Агент:** cursor
- **Проект:** pc-happ-vpn
- **Файлы:** \`Проекты/pc-happ-vpn/README.md\`, \`Проекты/pc-happ-vpn/CHANGELOG.md\`, \`Проекты/pc-happ-vpn/notes/HAPP_ERROR_FIX.md\`, \`Проекты/pc-happ-vpn/scripts/serve-happ-sub.py\`, \`Проекты/pc-happ-vpn/sub/fornex.txt\`
- **Снимок:** `.cursor/backups/20261117T144141/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261117T144141`


### 2026-11-17 14:33 — LAN bypass for Happ

- **Агент:** cursor
- **Проект:** pc-happ-vpn
- **Файлы:** \`Проекты/pc-happ-vpn/README.md\`, \`Проекты/pc-happ-vpn/CHANGELOG.md\`, \`Проекты/pc-happ-vpn/notes/LAN_BYPASS.md\`
- **Снимок:** `.cursor/backups/20261117T143343/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261117T143343`


### 2026-11-17 14:20 — UART sniff CP2103 NO_RX

- **Агент:** cursor
- **Проект:** JK_B2A20S20P
- **Файлы:** \`Платы и модули/BMS/JK_B2A20S20P/notes/uart_sniff_2026-11-17.txt\`, \`Платы и модули/BMS/JK_B2A20S20P/scripts/jk_uart_sniff_cp2103.py\`, \`Платы и модули/BMS/JK_B2A20S20P/scripts/jk_uart_probe_multibaud.py\`
- **Снимок:** `.cursor/backups/20261117T142049/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261117T142049`


### 2026-11-17 14:15 — UART1 BMS 0517 = 4G-GPS

- **Агент:** cursor
- **Проект:** JK_B2A20S20P
- **Файлы:** \`Платы и модули/BMS/JK_B2A20S20P/notes/ble_protocol_0517_2026-11-17.md\`, \`Платы и модули/BMS/JK_B2A20S20P/scripts/jk_ble_set_uart1_0517.py\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20261117T141536/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261117T141536`


### 2026-11-17 14:08 — BLE протокол порта BMS 0517

- **Агент:** cursor
- **Проект:** JK_B2A20S20P
- **Файлы:** \`Платы и модули/BMS/JK_B2A20S20P/notes/ble_protocol_0517_2026-11-17.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20261117T140821/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261117T140821`


### 2026-11-17 12:05 — sniffer 16MHz + H503 0.1.1 audit

- **Агент:** cursor
- **Проект:** bitrate-audit
- **Файлы:** \`Проекты/Arduino/firmware/CAN_Sniffer_Shield_LCD/CAN_Sniffer_Shield_LCD.ino\`, \`Проекты/Arduino/firmware/CAN_Sniffer_Shield_LCD/README.md\`, \`Платы и модули/PB_MCU01_H503A/firmware/jk_uart_pylon_deye\`, \`Проекты/Arduino/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261117T120502/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261117T120502`


### 2026-11-17 11:52 — CAN_Sniffer touch fix rot2/hit/pressure

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/CAN_Sniffer_Shield_LCD/CAN_Sniffer_Shield_LCD.ino\`, \`Проекты/Arduino/firmware/CAN_Sniffer_Shield_LCD/CAN_Sniffer_Shield_LCD.hex\`, \`Проекты/Arduino/firmware/CAN_Sniffer_Shield_LCD/README.md\`, \`Проекты/Arduino/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261117T115249/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261117T115249`


### 2026-11-17 11:18 — jk_uart_pylon_deye v0.1.0 scaffold

- **Агент:** cursor
- **Проект:** PB_MCU01_H503A
- **Файлы:** \`Платы и модули/PB_MCU01_H503A/firmware/jk_uart_pylon_deye\`, \`Платы и модули/PB_MCU01_H503A/PINOUT.md\`, \`Платы и модули/PB_MCU01_H503A/TECH_SUMMARY.md\`, \`Платы и модули/BMS/JK_B2A20S20P/TECH_SUMMARY.md\`, \`Платы и модули/BMS/JK_B2A20S20P/README.md\`, \`Платы и модули/Солнечные_инверторы/Deye_SUN-6.6K-OG03LP1-EU-AM2/notes/README.md\`
- **Снимок:** `.cursor/backups/20261117T111824/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261117T111824`


### 2026-11-17 11:14 — Happ Fornex Etizer on PC

- **Агент:** cursor
- **Проект:** pc-happ-vpn
- **Файлы:** \`Проекты/pc-happ-vpn/README.md\`, \`Проекты/pc-happ-vpn/CHANGELOG.md\`, \`Проекты/pc-happ-vpn/notes/HAPP_FORNEX.md\`, \`Проекты/pc-happ-vpn/notes/HAPP_NETBIRD.md\`
- **Снимок:** `.cursor/backups/20261117T111438/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261117T111438`


### 2026-11-15 14:10 — цели Метрики на сайте

- **Агент:** cursor
- **Проект:** krimsvet
- **Файлы:** \`Проекты/krimsvet/site/metrika-goals.js\`, \`Проекты/krimsvet/site/app.js\`, \`Проекты/krimsvet/site/index.html\`, \`Проекты/krimsvet/notes/YANDEX_SETUP.md\`, \`Проекты/krimsvet/scripts/metrika-create-goals.py\`, \`Проекты/krimsvet/scripts/ftp-upload-metrika-goals.py\`
- **Снимок:** `.cursor/backups/20261115T141013/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261115T141013`


### 2026-11-13 14:34 — правило изображения только Recraft

- **Агент:** cursor
- **Проект:** recraft-cursor
- **Файлы:** \`.cursor/rules/recraft-images-only.mdc\`, \`Проекты/recraft-cursor/README.md\`, \`Проекты/recraft-cursor/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261113T143404/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261113T143404`


### 2026-11-13 14:30 — Recraft API token MCP в Cursor Pi5+ПК

- **Агент:** cursor
- **Проект:** recraft-cursor
- **Файлы:** \`Проекты/recraft-cursor/README.md\`, \`Проекты/recraft-cursor/CHANGELOG.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20261113T143051/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261113T143051`


### 2026-11-13 10:52 — USB2CANFD: Cangaroo+SavvyCAN + README

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/Lcd_can_battery_controller/notes/usb2canfd_software\`, \`Проекты/Arduino/firmware/Lcd_can_battery_controller/notes/CH4200_CAN.md\`
- **Снимок:** `.cursor/backups/20261113T105239/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261113T105239`


### 2026-11-13 09:36 — A11034R6 RDP unlock via AIRCR+st-flash for remote

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/Eltavr_firmware/A11034R6/scripts/flash-openocd.sh\`, \`Проекты/Arduino/firmware/Eltavr_firmware/A11034R6/scripts/flash-stlink.sh\`, \`Проекты/Arduino/firmware/Eltavr_firmware/A11034R6/README.md\`, \`Проекты/Arduino/CHANGELOG.md\`, \`Проекты/ai_assistant/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261113T093634/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261113T093634`


### 2026-11-12 16:41 — A11034R6 flash-stlink OpenOCD path fix for remote

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/Eltavr_firmware/A11034R6/scripts/flash-stlink.sh\`, \`Проекты/Arduino/firmware/Eltavr_firmware/A11034R6/README.md\`, \`Проекты/Arduino/CHANGELOG.md\`, \`Проекты/ai_assistant/scripts/argon-eltavr-flash-item.sh\`, \`Проекты/ai_assistant/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261112T164151/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261112T164151`


### 2026-11-11 18:01 — рубрика отзывов + видео Ария

- **Агент:** cursor
- **Проект:** krimsvet
- **Файлы:** \`Проекты/krimsvet/site/index.html\`, \`Проекты/krimsvet/site/styles.css\`, \`Проекты/krimsvet/site/otzyvy/index.html\`, \`Проекты/krimsvet/site/sitemap.xml\`, \`Проекты/krimsvet/site/.htaccess\`, \`Проекты/krimsvet/README.md\`, \`Проекты/krimsvet/notes/REVIEW_01_ARIA.md\`, \`Проекты/krimsvet/scripts/ftp-upload-reviews.py\`, \`Проекты/krimsvet/site/media/reviews/review-01.mp4\`, \`Проекты/krimsvet/site/media/reviews/review-01-poster.jpg\`, \`Проекты/krimsvet/site/media/reviews/review-01-gear.jpg\`, \`Проекты/krimsvet/site/kvartira/index.html\`, \`Проекты/krimsvet/site/dom/index.html\`, \`Проекты/krimsvet/site/biznes/index.html\`, \`Проекты/krimsvet/site/cena/index.html\`, \`Проекты/krimsvet/site/simferopol/index.html\`
- **Снимок:** `.cursor/backups/20261111T180104/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261111T180104`


### 2026-11-11 12:54 — карточки: фото на всю ширину 4/3 contain

- **Агент:** cursor
- **Проект:** krimsvet
- **Файлы:** \`Проекты/krimsvet/site/styles.css\`, \`Проекты/krimsvet/site/index.html\`
- **Снимок:** `.cursor/backups/20261111T125444/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261111T125444`


### 2026-11-11 12:34 — фотокарточки комплектов DEYE MUST солнце

- **Агент:** cursor
- **Проект:** krimsvet
- **Файлы:** \`Проекты/krimsvet/site/index.html\`, \`Проекты/krimsvet/site/styles.css\`, \`Проекты/krimsvet/site/app.js\`, \`Проекты/krimsvet/site/pic/card-hit-deye.jpg\`, \`Проекты/krimsvet/site/pic/card-entry-must.jpg\`, \`Проекты/krimsvet/site/pic/card-solar-deye.jpg\`, \`Проекты/krimsvet/README.md\`
- **Снимок:** `.cursor/backups/20261111T123442/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261111T123442`


### 2026-11-11 09:00 — Директ модерация пройдена — статус Активна

- **Агент:** cursor
- **Проект:** krimsvet
- **Файлы:** \`Проекты/krimsvet/notes/YANDEX_SETUP.md\`
- **Снимок:** `.cursor/backups/20261111T090021/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261111T090021`


### 2026-11-10 16:28 — HA Assist pipeline fix + greeting sentences

- **Агент:** cursor
- **Проект:** Apple HomeKit accessory
- **Файлы:** \`Проекты/Apple HomeKit accessory/home_assistant/config/.storage/assist_pipeline.pipelines\`, \`Проекты/Apple HomeKit accessory/home_assistant/config/packages/assist.yaml\`, \`Проекты/Apple HomeKit accessory/home_assistant/config/custom_sentences/ru/assist.yaml\`, \`Проекты/Apple HomeKit accessory/home_assistant/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261110T162837/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261110T162837`


### 2026-11-10 16:18 — hero-баннер резервное питание на главной

- **Агент:** cursor
- **Проект:** krimsvet
- **Файлы:** \`Проекты/krimsvet/site/index.html\`, \`Проекты/krimsvet/site/styles.css\`, \`Проекты/krimsvet/site/pic/hero-backup-power.jpg\`, \`Проекты/krimsvet/README.md\`, \`Проекты/krimsvet/ads/banner-rezervnoe-pitanie.jpg\`
- **Снимок:** `.cursor/backups/20261110T161805/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261110T161805`


### 2026-11-10 14:34 — Kali self-hosted worker docs

- **Агент:** cursor
- **Проект:** workspace
- **Файлы:** \`REMOTE_CONTROL.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20261110T143419/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261110T143419`


### 2026-11-10 14:00 — NetBird 0.82.1 + Kali xray Cloud

- **Агент:** cursor
- **Проект:** ai_assistant
- **Файлы:** \`Проекты/ai_assistant/config/xray-kali/config.json\`, \`Проекты/ai_assistant/scripts/upgrade-netbird-kali-and-vpn.sh\`, \`Проекты/ai_assistant/scripts/upgrade-netbird-pi3.sh\`, \`Проекты/ai_assistant/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261110T140057/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261110T140057`


### 2026-11-10 13:19 — 3x-ui VPN panel → Cursor_Cloud

- **Агент:** cursor
- **Проект:** Cursor Agent
- **Файлы:** \`Проекты/Cursor Agent/api/sites_proxy.py\`, \`Проекты/Cursor Agent/api/vpn_server.py\`, \`Проекты/Cursor Agent/config/nodes.json\`, \`Проекты/Cursor Agent/api/cursor_chat.py\`, \`Проекты/Cursor Agent/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261110T131959/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261110T131959`


### 2026-11-10 13:14 — VPN migrate to Cursor_Cloud

- **Агент:** cursor
- **Проект:** vpn-server-migrate
- **Файлы:** \`Проекты/vpn-server-migrate/README.md\`, \`vpn-guide.md\`, \`.cursor/VPN_SERVER.md\`, \`Проекты/fornex-vpn-etizer/scripts/vpn-switch.sh\`, \`.cursor/chat.md\`
- **Снимок:** `.cursor/backups/20261110T131423/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261110T131423`


### 2026-11-10 12:58 — rpi-connect local proxy 10809; Pi3 spare VPN

- **Агент:** cursor
- **Проект:** ai_assistant
- **Файлы:** \`Проекты/ai_assistant/scripts/rpi-connect-watchdog.sh\`, \`Проекты/ai_assistant/config/systemd/rpi-connect.service.d/proxy.conf\`, \`Проекты/fornex-vpn-etizer/scripts/vpn-switch-pi3.sh\`, \`Проекты/fornex-vpn-etizer/CHANGELOG.md\`, \`Проекты/fornex-vpn-etizer/README.md\`, \`Проекты/fornex-vpn-etizer/notes/INSTANCE.md\`, \`Проекты/ai_assistant/CHANGELOG.md\`, \`.cursor/chat.md\`
- **Снимок:** `.cursor/backups/20261110T125808/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261110T125808`


### 2026-11-10 12:40 — SEO H1 homepage

- **Агент:** cursor
- **Проект:** krimsvet
- **Файлы:** \`Проекты/krimsvet/site/index.html\`, \`Проекты/krimsvet/README.md\`
- **Снимок:** `.cursor/backups/20261110T124019/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261110T124019`


### 2026-11-10 12:02 — save REG.RU hosting credentials

- **Агент:** cursor
- **Проект:** krimsvet
- **Файлы:** \`Проекты/krimsvet/credentials/README.md\`, \`Проекты/krimsvet/README.md\`, \`Проекты/krimsvet/.gitignore\`
- **Снимок:** `.cursor/backups/20261110T120214/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261110T120214`


### 2026-11-10 11:59 — SEO landing pages kvartira/dom/biznes/cena/simferopol

- **Агент:** cursor
- **Проект:** krimsvet
- **Файлы:** \`Проекты/krimsvet/site\`, \`Проекты/krimsvet/README.md\`, \`Проекты/krimsvet/notes/YANDEX_SETUP.md\`
- **Снимок:** `.cursor/backups/20261110T115904/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261110T115904`


### 2026-11-10 11:41 — CH4200 PDF инструкция CAN-лога для магазина

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/Lcd_can_battery_controller/notes/CH4200_CAN_LOG_INSTRUCTION.pdf\`, \`Проекты/Arduino/firmware/Lcd_can_battery_controller/notes/CH4200_CAN.md\`, \`Проекты/Arduino/firmware/Lcd_can_battery_controller/README.md\`
- **Снимок:** `.cursor/backups/20261110T114117/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261110T114117`


### 2026-11-10 11:32 — Metrika counter verified OK

- **Агент:** cursor
- **Проект:** krimsvet
- **Файлы:** \`Проекты/krimsvet/notes/YANDEX_SETUP.md\`
- **Снимок:** `.cursor/backups/20261110T113248/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261110T113248`


### 2026-11-10 11:18 — Yandex Direct SMB draft status

- **Агент:** cursor
- **Проект:** krimsvet
- **Файлы:** \`Проекты/krimsvet/notes/YANDEX_SETUP.md\`, \`Проекты/krimsvet/ads/direct-campaign-draft.md\`
- **Снимок:** `.cursor/backups/20261110T111829/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261110T111829`


### 2026-11-10 10:42 — metrika profile+counter on site

- **Агент:** cursor
- **Проект:** krimsvet
- **Файлы:** \`Проекты/krimsvet/notes/YANDEX_SETUP.md\`, \`Проекты/krimsvet/README.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20261110T104253/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261110T104253`


### 2026-11-10 08:14 — spare on + VPN email alerts off

- **Агент:** cursor
- **Проект:** fornex-vpn-etizer
- **Файлы:** \`Проекты/fornex-vpn-etizer/scripts/vpn-switch.sh\`, \`Проекты/fornex-vpn-etizer/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261110T081400/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261110T081400`


### 2026-11-09 12:41 — CH4200: письмо дилеру Electric Boats

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/Lcd_can_battery_controller/notes/CH4200_CAN.md\`
- **Снимок:** `.cursor/backups/20261109T124105/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261109T124105`


### 2026-11-09 12:28 — Fornex spare на офисный XKeen

- **Агент:** cursor
- **Проект:** keenetic-office
- **Файлы:** \`keenetic-routers.md\`, \`.cursor/scripts/install-office-xkeen-fornex-spare.sh\`, \`Проекты/fornex-vpn-etizer/README.md\`, \`Проекты/fornex-vpn-etizer/notes/INSTANCE.md\`, \`Проекты/fornex-vpn-etizer/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261109T122830/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261109T122830`


### 2026-11-09 12:22 — запасной Fornex Xray + vpn-switch

- **Агент:** cursor
- **Проект:** fornex-vpn-etizer
- **Файлы:** \`Проекты/fornex-vpn-etizer/README.md\`, \`Проекты/fornex-vpn-etizer/notes/INSTANCE.md\`, \`Проекты/fornex-vpn-etizer/CHANGELOG.md\`, \`Проекты/fornex-vpn-etizer/scripts/vpn-switch.sh\`
- **Снимок:** `.cursor/backups/20261109T122205/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261109T122205`


### 2026-11-09 12:08 — запомнен купленный Fornex VPN 301-122585

- **Агент:** cursor
- **Проект:** fornex-vpn-etizer
- **Файлы:** \`Проекты/fornex-vpn-etizer/README.md\`, \`Проекты/fornex-vpn-etizer/notes/INSTANCE.md\`, \`Проекты/fornex-vpn-etizer/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261109T120835/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261109T120835`


### 2026-11-06 10:23 — CH4200: запись об email официалам

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/Lcd_can_battery_controller/notes/CH4200_CAN.md\`
- **Снимок:** `.cursor/backups/20261106T102345/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261106T102345`


### 2026-11-06 09:17 — заряд сети 50A в рабочие 2026-11-06

- **Агент:** cursor
- **Проект:** Must_PV18-4024_PRO_II
- **Файлы:** \`Платы и модули/Солнечные_инверторы/Must_PV18-4024_PRO_II/CHANGELOG.md\`, \`Платы и модули/Солнечные_инверторы/Must_PV18-4024_PRO_II/applied-settings/README.md\`, \`Платы и модули/Солнечные_инверторы/Must_PV18-4024_PRO_II/applied-settings/working_profile.registers.json\`, \`Платы и модули/Солнечные_инверторы/Must_PV18-4024_PRO_II/applied-settings/WORKING_PROFILE.md\`, \`Платы и модули/Солнечные_инверторы/Must_PV18-4024_PRO_II/applied-settings/inverter_working.json\`, \`Платы и модули/Солнечные_инверторы/Must_PV18-4024_PRO_II/applied-settings/inverter_working.txt\`
- **Снимок:** `.cursor/backups/20261106T091703/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261106T091703`


### 2026-11-06 09:12 — заливка рабочих настроек 2026-11-06 verify 20/20

- **Агент:** cursor
- **Проект:** Must_PV18-4024_PRO_II
- **Файлы:** \`Платы и модули/Солнечные_инверторы/Must_PV18-4024_PRO_II/CHANGELOG.md\`, \`Платы и модули/Солнечные_инверторы/Must_PV18-4024_PRO_II/applied-settings/README.md\`, \`Платы и модули/Солнечные_инверторы/Must_PV18-4024_PRO_II/factory-settings/README.md\`, \`Платы и модули/Солнечные_инверторы/Must_PV18-4024_PRO_II/applied-settings/WORKING_PROFILE.md\`, \`Платы и модули/Солнечные_инверторы/Must_PV18-4024_PRO_II/applied-settings/inverter_working.json\`, \`Платы и модули/Солнечные_инверторы/Must_PV18-4024_PRO_II/applied-settings/inverter_working.txt\`, \`Платы и модули/Солнечные_инверторы/Must_PV18-4024_PRO_II/factory-settings/inverter_factory_20261106_090932.json\`, \`Платы и модули/Солнечные_инверторы/Must_PV18-4024_PRO_II/factory-settings/inverter_factory_20261106_090932.txt\`
- **Снимок:** `.cursor/backups/20261106T091244/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261106T091244`


### 2026-11-05 15:51 — ANT24C enable experimental.brush + 1d selection

- **Агент:** cursor
- **Проект:** Apple HomeKit accessory
- **Файлы:** \`Проекты/Apple HomeKit accessory/home_assistant/config/dashboards/ant-bms-24c.yaml\`
- **Снимок:** `.cursor/backups/20261105T155127/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261105T155127`


### 2026-11-05 15:50 — ANT24C chart 1d window brush 7d zoom 1h

- **Агент:** cursor
- **Проект:** Apple HomeKit accessory
- **Файлы:** \`Проекты/Apple HomeKit accessory/home_assistant/config/dashboards/ant-bms-24c.yaml\`
- **Снимок:** `.cursor/backups/20261105T155003/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261105T155003`


### 2026-11-05 15:48 — ANT24C auto-width horizontal-stack gauges

- **Агент:** cursor
- **Проект:** Apple HomeKit accessory
- **Файлы:** \`Проекты/Apple HomeKit accessory/home_assistant/config/dashboards/ant-bms-24c.yaml\`
- **Снимок:** `.cursor/backups/20261105T154833/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261105T154833`


### 2026-11-05 15:41 — ANT24C square gauges aspect-ratio 1:1

- **Агент:** cursor
- **Проект:** Apple HomeKit accessory
- **Файлы:** \`Проекты/Apple HomeKit accessory/home_assistant/config/dashboards/ant-bms-24c.yaml\`
- **Снимок:** `.cursor/backups/20261105T154146/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261105T154146`


### 2026-11-05 15:39 — ANT24C bigger gauges, cubes 2x2 below

- **Агент:** cursor
- **Проект:** Apple HomeKit accessory
- **Файлы:** \`Проекты/Apple HomeKit accessory/home_assistant/config/dashboards/ant-bms-24c.yaml\`
- **Снимок:** `.cursor/backups/20261105T153951/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261105T153951`


### 2026-11-05 15:38 — ANT24C tiles equal rows 6 no scroll

- **Агент:** cursor
- **Проект:** Apple HomeKit accessory
- **Файлы:** \`Проекты/Apple HomeKit accessory/home_assistant/config/dashboards/ant-bms-24c.yaml\`
- **Снимок:** `.cursor/backups/20261105T153801/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261105T153801`


### 2026-11-05 15:36 — ANT24C volt axis 39-55, fix pack_v_min

- **Агент:** cursor
- **Проект:** Apple HomeKit accessory
- **Файлы:** \`Проекты/Apple HomeKit accessory/home_assistant/config/dashboards/ant-bms-24c.yaml\`, \`bms-tools/ant24c_logger.py\`
- **Снимок:** `.cursor/backups/20261105T153635/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261105T153635`


### 2026-11-05 15:35 — ANT24C wider tiles columns 6

- **Агент:** cursor
- **Проект:** Apple HomeKit accessory
- **Файлы:** \`Проекты/Apple HomeKit accessory/home_assistant/config/dashboards/ant-bms-24c.yaml\`
- **Снимок:** `.cursor/backups/20261105T153545/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261105T153545`


### 2026-11-05 15:35 — ANT24C chart top, tiles below

- **Агент:** cursor
- **Проект:** Apple HomeKit accessory
- **Файлы:** \`Проекты/Apple HomeKit accessory/home_assistant/config/dashboards/ant-bms-24c.yaml\`
- **Снимок:** `.cursor/backups/20261105T153502/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261105T153502`


### 2026-11-05 15:33 — ANT24C chart full width horizontal

- **Агент:** cursor
- **Проект:** Apple HomeKit accessory
- **Файлы:** \`Проекты/Apple HomeKit accessory/home_assistant/config/dashboards/ant-bms-24c.yaml\`
- **Снимок:** `.cursor/backups/20261105T153322/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261105T153322`


### 2026-11-05 15:32 — ANT24C one tall chart again

- **Агент:** cursor
- **Проект:** Apple HomeKit accessory
- **Файлы:** \`Проекты/Apple HomeKit accessory/home_assistant/config/dashboards/ant-bms-24c.yaml\`
- **Снимок:** `.cursor/backups/20261105T153214/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261105T153214`


### 2026-11-05 15:30 — ANT24C dashboard declutter

- **Агент:** cursor
- **Проект:** Apple HomeKit accessory
- **Файлы:** \`Проекты/Apple HomeKit accessory/home_assistant/config/dashboards/ant-bms-24c.yaml\`, \`Проекты/Apple HomeKit accessory/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261105T153039/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261105T153039`


### 2026-11-05 15:28 — ANT24C combined apexcharts week+zoom

- **Агент:** cursor
- **Проект:** Apple HomeKit accessory
- **Файлы:** \`Проекты/Apple HomeKit accessory/home_assistant/config/dashboards/ant-bms-24c.yaml\`, \`Проекты/Apple HomeKit accessory/home_assistant/config/configuration.yaml\`, \`Проекты/Apple HomeKit accessory/home_assistant/config/www/apexcharts-card.js\`, \`Проекты/Apple HomeKit accessory/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261105T152837/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261105T152837`


### 2026-11-05 15:25 — ANT24C capacity gauge+graphs

- **Агент:** cursor
- **Проект:** Apple HomeKit accessory
- **Файлы:** \`Проекты/Apple HomeKit accessory/home_assistant/config/dashboards/ant-bms-24c.yaml\`, \`Проекты/Apple HomeKit accessory/home_assistant/config/packages/ant24c.yaml\`, \`Проекты/Apple HomeKit accessory/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261105T152511/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261105T152511`


### 2026-11-05 15:22 — ANT24C HA nominal capacity card

- **Агент:** cursor
- **Проект:** Apple HomeKit accessory
- **Файлы:** \`bms-tools/ant24c_logger.py\`, \`Проекты/Apple HomeKit accessory/home_assistant/config/packages/ant24c.yaml\`, \`Проекты/Apple HomeKit accessory/home_assistant/config/dashboards/ant-bms-24c.yaml\`, \`Проекты/Apple HomeKit accessory/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261105T152245/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261105T152245`


### 2026-11-05 15:12 — ANT24C SILA reg47=101 MAC attempt

- **Агент:** cursor
- **Проект:** bms-tools
- **Файлы:** \`bms-tools/ant_bt_mac_change_2026-11-05.json\`, \`bms-tools/notes_ANT24C_SILA_MAC.md\`
- **Снимок:** `.cursor/backups/20261105T151255/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261105T151255`


### 2026-11-05 12:52 — plant 19.8 kWp

- **Агент:** cursor
- **Проект:** Deye_SUN-6.6K
- **Файлы:** \`Платы и модули/Солнечные_инверторы/Deye_SUN-6.6K-OG03LP1-EU-AM2/notes/DEYE_CLOUD_AK_YAK_33.md\`
- **Снимок:** `.cursor/backups/20261105T125215/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261105T125215`


### 2026-11-05 11:42 — проверка настроек Ак-Як 33

- **Агент:** cursor
- **Проект:** Deye_SUN-6.6K
- **Файлы:** \`Платы и модули/Солнечные_инверторы/Deye_SUN-6.6K-OG03LP1-EU-AM2/notes/DEYE_CLOUD_AK_YAK_33_ПРОВЕРКА_2026-11-05.md\`, \`Платы и модули/Солнечные_инверторы/Deye_SUN-6.6K-OG03LP1-EU-AM2/notes/DEYE_CLOUD_AK_YAK_33.md\`
- **Снимок:** `.cursor/backups/20261105T114215/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261105T114215`


### 2026-11-05 11:31 — исправление OG03 на шильдиках

- **Агент:** cursor
- **Проект:** Deye_SUN-6.6K
- **Файлы:** \`Платы и модули/Солнечные_инверторы/Deye_SUN-6.6K-OG03LP1-EU-AM2/notes/DEYE_CLOUD_AK_YAK_33.md\`
- **Снимок:** `.cursor/backups/20261105T113118/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261105T113118`


### 2026-11-05 11:28 — Ак-Як 33 топология 3ф параллель

- **Агент:** cursor
- **Проект:** Deye_SUN-6.6K
- **Файлы:** \`Платы и модули/Солнечные_инверторы/Deye_SUN-6.6K-OG03LP1-EU-AM2/notes/DEYE_CLOUD_AK_YAK_33.md\`
- **Снимок:** `.cursor/backups/20261105T112840/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261105T112840`


### 2026-11-05 11:14 — Ак-Як 33: +2 logger в Cloud

- **Агент:** cursor
- **Проект:** Deye_SUN-6.6K
- **Файлы:** \`Платы и модули/Солнечные_инверторы/Deye_SUN-6.6K-OG03LP1-EU-AM2/notes/DEYE_CLOUD_AK_YAK_33.md\`, \`Платы и модули/Солнечные_инверторы/Deye_SUN-6.6K-OG03LP1-EU-AM2/notes/README.md\`, \`Платы и модули/Солнечные_инверторы/Deye_SUN-6.6K-OG03LP1-EU-AM2/notes/instances_2026-11-05\`
- **Снимок:** `.cursor/backups/20261105T111442/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261105T111442`


### 2026-11-05 08:26 — HC-06: канон Bluetooth 2.1+EDR

- **Агент:** cursor
- **Проект:** modules
- **Файлы:** \`Платы и модули/HC-06_Bluetooth_Module/TECH_SUMMARY.md\`, \`Платы и модули/HC-06_Bluetooth_Module/README.md\`, \`.cursor/rules/module-docs-priority.mdc\`
- **Снимок:** `.cursor/backups/20261105T082631/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261105T082631`


### 2026-11-05 08:17 — HC-06_Bluetooth_Module folder created 2026-11-05

- **Агент:** cursor
- **Проект:** modules
- **Файлы:** \`Платы и модули/HC-06_Bluetooth_Module/README.md\`, \`Платы и модули/HC-06_Bluetooth_Module/PINOUT.md\`, \`Платы и модули/HC-06_Bluetooth_Module/TECH_SUMMARY.md\`, \`Платы и модули/HC-06_Bluetooth_Module/source_url.txt\`, \`Платы и модули/HC-06_Bluetooth_Module/download_report.json\`, \`.cursor/rules/module-docs-priority.mdc\`
- **Снимок:** `.cursor/backups/20261105T081725/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261105T081725`


### 2026-10-31 20:19 — JK4S dashboard + poll button BLE disconnect

- **Агент:** cursor
- **Проект:** apple-homekit-ha
- **Файлы:** \`Проекты/Apple HomeKit accessory/home_assistant/config/packages/jk4s.yaml\`, \`Проекты/Apple HomeKit accessory/home_assistant/config/dashboards/jk-akb-4s-230.yaml\`, \`bms-tools/jk4s_ha_poll.sh\`, \`bms-tools/jk4s-ha-poll.service\`, \`bms-tools/jk4s-ha-poll.path\`, \`bms-tools/jk4s_run_once.sh\`, \`bms-tools/jk4s_bumble_probe.py\`, \`bms-tools/README_jk4s_logger.md\`
- **Снимок:** `.cursor/backups/20261031T201924/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261031T201924`


### 2026-10-31 20:08 — BLE root cause + probe without wifi-off

- **Агент:** cursor
- **Проект:** jk4s-ble
- **Файлы:** \`bms-tools/jk4s_bumble_probe.py\`, \`bms-tools/jk4s_run_once.sh\`, \`.cursor/rules/garage-wifi-never-off.mdc\`, \`Платы и модули/АКБ_LiFePO4_12V_230Ah/notes/BLE_PI3_ROOT_CAUSE_2026-10-31.md\`
- **Снимок:** `.cursor/backups/20261031T200827/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261031T200827`


### 2026-10-30 16:09 — BLE name AKB-4S-230

- **Агент:** cursor
- **Проект:** АКБ_LiFePO4_12V_230Ah
- **Файлы:** \`Платы и модули/АКБ_LiFePO4_12V_230Ah/notes/INSTANCE.md\`, \`Платы и модули/АКБ_LiFePO4_12V_230Ah/notes/SETTINGS.md\`, \`Платы и модули/АКБ_LiFePO4_12V_230Ah/notes/ble_name_2026-10-30.json\`, \`.cursor/rules/my-battery-4s.mdc\`
- **Снимок:** `.cursor/backups/20261030T160919/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261030T160919`


### 2026-10-30 15:48 — Правило: моя батарея = 4S

- **Агент:** cursor
- **Проект:** АКБ_LiFePO4_12V_230Ah
- **Файлы:** \`.cursor/rules/my-battery-4s.mdc\`, \`Платы и модули/АКБ_LiFePO4_12V_230Ah/notes/INSTANCE.md\`
- **Снимок:** `.cursor/backups/20261030T154810/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261030T154810`


### 2026-10-30 15:05 — Шаблон 16S 235Ah как 4S + display ON

- **Агент:** cursor
- **Проект:** JK_B2A20S20P
- **Файлы:** \`Платы и модули/BMS/JK_B2A20S20P/scripts/make_jkcfg.py\`, \`Платы и модули/BMS/JK_B2A20S20P/scripts/generate_jk_template_pdf.py\`, \`Платы и модули/BMS/JK_B2A20S20P/notes/SETTINGS_16S_235Ah.md\`, \`Платы и модули/BMS/JK_B2A20S20P/README.md\`, \`Платы и модули/BMS/JK_B2A20S20P/notes/configs/ELTAVR_48V235Ah_16S_template\`, \`Платы и модули/BMS/JK_B2A20S20P/generated/ШАБЛОН_НАСТРОЕК_JK-B2A20S20P_АКБ_ЭЛЬТАВР_48V235Ah.pdf\`
- **Снимок:** `.cursor/backups/20261030T150510/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261030T150510`


### 2026-10-30 14:40 — Display always on OFF + Smart Sleep

- **Агент:** cursor
- **Проект:** АКБ_LiFePO4_12V_230Ah
- **Файлы:** \`Платы и модули/АКБ_LiFePO4_12V_230Ah/notes/SETTINGS.md\`, \`Платы и модули/АКБ_LiFePO4_12V_230Ah/notes/display_sleep_2026-10-30.json\`, \`Платы и модули/АКБ_LiFePO4_12V_230Ah/notes/settings_frame_0x01_after.bin\`
- **Снимок:** `.cursor/backups/20261030T144018/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261030T144018`


### 2026-10-30 14:32 — Доводка настроек JK под EVE LF230

- **Агент:** cursor
- **Проект:** АКБ_LiFePO4_12V_230Ah
- **Файлы:** \`Платы и модули/АКБ_LiFePO4_12V_230Ah/notes\`
- **Снимок:** `.cursor/backups/20261030T143243/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261030T143243`


### 2026-10-30 14:28 — Температуры JK по EVE LF230

- **Агент:** cursor
- **Проект:** АКБ_LiFePO4_12V_230Ah
- **Файлы:** \`Платы и модули/АКБ_LiFePO4_12V_230Ah\`
- **Снимок:** `.cursor/backups/20261030T142818/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261030T142818`


### 2026-10-30 14:18 — Настройки JK 12V проверены и применены

- **Агент:** cursor
- **Проект:** АКБ_LiFePO4_12V_230Ah
- **Файлы:** \`Платы и модули/АКБ_LiFePO4_12V_230Ah\`
- **Снимок:** `.cursor/backups/20261030T141839/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261030T141839`


### 2026-10-30 14:07 — Восстановлен BMS/JK_B2A8S20P; instance в АКБ

- **Агент:** cursor
- **Проект:** BMS
- **Файлы:** \`Платы и модули/BMS/JK_B2A8S20P\`, \`Платы и модули/BMS/README.md\`, \`Платы и модули/АКБ_LiFePO4_12V_230Ah/README.md\`, \`.cursor/rules/module-docs-priority.mdc\`
- **Снимок:** `.cursor/backups/20261030T140715/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261030T140715`


### 2026-10-30 14:04 — Вынесена отдельная папка АКБ 12V; убрано из BMS/

- **Агент:** cursor
- **Проект:** АКБ_LiFePO4_12V_230Ah
- **Файлы:** \`Платы и модули/АКБ_LiFePO4_12V_230Ah\`, \`Платы и модули/BMS/README.md\`, \`.cursor/rules/module-docs-priority.mdc\`
- **Снимок:** `.cursor/backups/20261030T140401/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261030T140401`


### 2026-10-30 14:01 — JK-B2A8S20P BLE connect + module folder

- **Агент:** cursor
- **Проект:** BMS
- **Файлы:** \`Платы и модули/BMS/JK_B2A8S20P\`, \`Платы и модули/BMS/README.md\`, \`.cursor/rules/module-docs-priority.mdc\`
- **Снимок:** `.cursor/backups/20261030T140141/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261030T140141`


### 2026-10-30 11:25 — downloads: manuals/ + fault_codes/

- **Агент:** cursor
- **Проект:** Curtis_Controller
- **Файлы:** \`Платы и модули/Электрокары/Curtis_Controller/downloads\`, \`Платы и модули/Электрокары/Curtis_Controller/README.md\`, \`Платы и модули/Электрокары/Curtis_Controller/FAULT_CODES.md\`, \`Платы и модули/Электрокары/Curtis_Controller/CAN.md\`, \`Платы и модули/Электрокары/Curtis_Controller/PINOUT.md\`, \`Платы и модули/Электрокары/Curtis_Controller/download_report.json\`, \`Платы и модули/Электрокары/Curtis_Controller/scripts/generate_fault_codes_pdf.py\`
- **Снимок:** `.cursor/backups/20261030T112519/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261030T112519`


### 2026-10-30 11:19 — FAULT_CODES PDF: полный список 74 строки, OEM 51-67, варианты

- **Агент:** cursor
- **Проект:** Curtis_Controller
- **Файлы:** \`Платы и модули/Электрокары/Curtis_Controller/downloads/Curtis_FAULT_CODES_RU.pdf\`, \`Платы и модули/Электрокары/Curtis_Controller/scripts/generate_fault_codes_pdf.py\`, \`Платы и модули/Электрокары/Curtis_Controller/FAULT_CODES.md\`
- **Снимок:** `.cursor/backups/20261030T111911/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261030T111911`


### 2026-10-30 11:15 — PDF полной таблицы FAULT_CODES RU

- **Агент:** cursor
- **Проект:** Curtis_Controller
- **Файлы:** \`Платы и модули/Электрокары/Curtis_Controller/downloads/Curtis_FAULT_CODES_RU.pdf\`, \`Платы и модули/Электрокары/Curtis_Controller/scripts/generate_fault_codes_pdf.py\`, \`Платы и модули/Электрокары/Curtis_Controller/FAULT_CODES.md\`, \`Платы и модули/Электрокары/Curtis_Controller/README.md\`
- **Снимок:** `.cursor/backups/20261030T111516/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261030T111516`


### 2026-10-30 11:12 — FAULT_CODES полная RU-таблица 1236/1238 + PDF Roxie/RICO

- **Агент:** cursor
- **Проект:** Curtis_Controller
- **Файлы:** \`Платы и модули/Электрокары/Curtis_Controller/FAULT_CODES.md\`, \`Платы и модули/Электрокары/Curtis_Controller/README.md\`, \`Платы и модули/Электрокары/Curtis_Controller/source_url.txt\`, \`Платы и модули/Электрокары/Curtis_Controller/notes/hpevs_troubleshooting_acos26_extract.txt\`, \`Платы и модули/Электрокары/Curtis_Controller/downloads/Curtis_Fault_Code_Roxie.pdf\`, \`Платы и модули/Электрокары/Curtis_Controller/downloads/Curtis_RICO_1236E_Troubleshooting.pdf\`
- **Снимок:** `.cursor/backups/20261030T111209/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261030T111209`


### 2026-10-28 21:09 — Профиль Артёма + сводка + Drive

- **Агент:** cursor
- **Проект:** artem-study-drive
- **Файлы:** \`Проекты/artem-study-drive/data/00_Профиль_Артём.md\`, \`Проекты/artem-study-drive/data/00_Сводка_учёба_Артём.md\`, \`Проекты/artem-study-drive/config/knowledge-base.json\`, \`Проекты/artem-study-drive/CHANGELOG.md\`, \`Проекты/artem-study-drive/README.md\`, \`.cursor/rules/artem-study-drive.mdc\`
- **Снимок:** `.cursor/backups/20261028T210933/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261028T210933`


### 2026-10-27 16:07 — Curtis 1236/1238 CAN docs

- **Агент:** cursor
- **Проект:** modules
- **Файлы:** \`Платы и модули/Электрокары/Curtis_Controller\`, \`Платы и модули/Электрокары/README.md\`
- **Снимок:** `.cursor/backups/20261027T160732/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261027T160732`


### 2026-10-27 14:33 — Lcd_can v2.8 pack V from charger CAN

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/Lcd_can_battery_controller/Lcd_can_battery_controller.ino\`, \`Проекты/Arduino/firmware/Lcd_can_battery_controller/Lcd_can_battery_controller.hex\`, \`Проекты/Arduino/firmware/Lcd_can_battery_controller/README.md\`, \`Проекты/Arduino/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261027T143311/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261027T143311`


### 2026-10-27 14:25 — Lcd_can v2.7 clear UI

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/Lcd_can_battery_controller/Lcd_can_battery_controller.ino\`, \`Проекты/Arduino/firmware/Lcd_can_battery_controller/Lcd_can_battery_controller.hex\`, \`Проекты/Arduino/firmware/Lcd_can_battery_controller/README.md\`, \`Проекты/Arduino/firmware/Lcd_can_battery_controller/notes/elcon/ELCON_CAN.md\`, \`Проекты/Arduino/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261027T142522/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261027T142522`


### 2026-10-27 14:20 — Lcd_can v2.6.2 E125/E250 on charge page

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/Lcd_can_battery_controller/Lcd_can_battery_controller.ino\`, \`Проекты/Arduino/firmware/Lcd_can_battery_controller/Lcd_can_battery_controller.hex\`, \`Проекты/Arduino/firmware/Lcd_can_battery_controller/README.md\`, \`Проекты/Arduino/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261027T142054/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261027T142054`


### 2026-10-27 14:15 — Lcd_can v2.6.1 LCD uint8 print fix

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/Lcd_can_battery_controller/Lcd_can_battery_controller.ino\`, \`Проекты/Arduino/firmware/Lcd_can_battery_controller/Lcd_can_battery_controller.hex\`, \`Проекты/Arduino/firmware/Lcd_can_battery_controller/README.md\`, \`Проекты/Arduino/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261027T141509/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261027T141509`


### 2026-10-27 14:11 — Lcd_can v2.6 Elcon U+I

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/Lcd_can_battery_controller/Lcd_can_battery_controller.ino\`, \`Проекты/Arduino/firmware/Lcd_can_battery_controller/Lcd_can_battery_controller.hex\`, \`Проекты/Arduino/firmware/Lcd_can_battery_controller/README.md\`, \`Проекты/Arduino/firmware/Lcd_can_battery_controller/notes/elcon/ELCON_CAN.md\`, \`Проекты/Arduino/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261027T141103/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261027T141103`


### 2026-10-27 14:04 — Elcon/TC CAN spec saved locally

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/Lcd_can_battery_controller/notes/elcon/ELCON_CAN.md\`, \`Проекты/Arduino/firmware/Lcd_can_battery_controller/notes/elcon/source_url.txt\`, \`Проекты/Arduino/firmware/Lcd_can_battery_controller/downloads/Elcon-CAN-Specification.pdf\`, \`Проекты/Arduino/firmware/Lcd_can_battery_controller/downloads/Elcon-CAN-Commands.txt\`, \`Проекты/Arduino/firmware/Lcd_can_battery_controller/downloads/Elcon-CAN-3865.pdf\`, \`Проекты/Arduino/firmware/Lcd_can_battery_controller/README.md\`, \`Проекты/Arduino/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261027T140437/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261027T140437`


### 2026-10-27 12:20 — Lcd_can v2.4 BMS cmd not echo

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/Lcd_can_battery_controller/Lcd_can_battery_controller.ino\`, \`Проекты/Arduino/firmware/Lcd_can_battery_controller/notes/CH4200_CAN.md\`, \`Проекты/Arduino/firmware/Lcd_can_battery_controller/README.md\`, \`Проекты/Arduino/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261027T122006/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261027T122006`


### 2026-10-27 12:12 — Lcd_can v2.3 CH4200

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/Lcd_can_battery_controller/Lcd_can_battery_controller.ino\`, \`Проекты/Arduino/firmware/Lcd_can_battery_controller/README.md\`, \`Проекты/Arduino/firmware/Lcd_can_battery_controller/notes/CH4200_CAN.md\`, \`Проекты/Arduino/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261027T121252/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261027T121252`


### 2026-10-27 10:19 — заливка рабочего профиля 20/20 OK 2026-10-27

- **Агент:** cursor
- **Проект:** Must_PV18-4024_PRO_II
- **Файлы:** \`Платы и модули/Солнечные_инверторы/Must_PV18-4024_PRO_II/CHANGELOG.md\`, \`Платы и модули/Солнечные_инверторы/Must_PV18-4024_PRO_II/applied-settings/inverter_working.json\`, \`Платы и модули/Солнечные_инверторы/Must_PV18-4024_PRO_II/applied-settings/inverter_working.txt\`, \`Платы и модули/Солнечные_инверторы/Must_PV18-4024_PRO_II/applied-settings/working_profile.registers.json\`, \`Платы и модули/Солнечные_инверторы/Must_PV18-4024_PRO_II/applied-settings/WORKING_PROFILE.md\`, \`Платы и модули/Солнечные_инверторы/Must_PV18-4024_PRO_II/applied-settings/README.md\`, \`Платы и модули/Солнечные_инверторы/Must_PV18-4024_PRO_II/factory-settings/inverter_factory_20261027_101116.json\`, \`Платы и модули/Солнечные_инверторы/Must_PV18-4024_PRO_II/factory-settings/inverter_factory_20261027_101116.txt\`, \`Платы и модули/Солнечные_инверторы/Must_PV18-4024_PRO_II/factory-settings/README.md\`
- **Снимок:** `.cursor/backups/20261027T101931/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261027T101931`


### 2026-10-27 08:19 — DO 3.3V under load correction

- **Агент:** cursor
- **Проект:** Daly_BMS_7-17S_200A
- **Файлы:** \`Платы и модули/BMS/Daly_BMS_7-17S_200A/notes/HEATING.md\`, \`Платы и модули/BMS/Daly_BMS_7-17S_200A/PINOUT.md\`, \`Платы и модули/BMS/Daly_BMS_7-17S_200A/notes/INSTANCE.md\`
- **Снимок:** `.cursor/backups/20261027T081920/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261027T081920`


### 2026-10-26 19:28 — Curtis LED код 47 HPD

- **Агент:** cursor
- **Проект:** Электрокары
- **Файлы:** \`Платы и модули/Электрокары/Curtis_Controller/FAULT_CODES.md\`, \`Платы и модули/Электрокары/Curtis_Controller/README.md\`, \`Платы и модули/Электрокары/Curtis_Controller/TECH_SUMMARY.md\`, \`Платы и модули/Электрокары/README.md\`
- **Снимок:** `.cursor/backups/20261026T192846/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261026T192846`


### 2026-10-26 16:43 — укорочен текст PDF, убрана Основа

- **Агент:** cursor
- **Проект:** Pushkina_29
- **Файлы:** \`Пушкина_29/Приложение 1 - Схема зон покрытия (плитка-асфальт) - Пушкина 29.pdf\`, \`Пушкина_29/scripts/generate_coverage_scheme_pdf.py\`
- **Снимок:** `.cursor/backups/20261026T164300/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261026T164300`


### 2026-10-26 14:36 — Стиль как Схема двора 08.10

- **Агент:** cursor
- **Проект:** Pushkina_29
- **Файлы:** \`Пушкина_29/scripts/generate_coverage_scheme_pdf.py\`, \`Пушкина_29/Приложение 1 - Схема зон покрытия (плитка-асфальт) - Пушкина 29.pdf\`, \`Пушкина_29/notes/zu3_fragment_zones_2026-10-26.png\`
- **Снимок:** `.cursor/backups/20261026T143623/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261026T143623`


### 2026-10-26 14:32 — Оформление схемы плитка/асфальт

- **Агент:** cursor
- **Проект:** Pushkina_29
- **Файлы:** \`Пушкина_29/scripts/generate_coverage_scheme_pdf.py\`, \`Пушкина_29/Приложение 1 - Схема зон покрытия (плитка-асфальт) - Пушкина 29.pdf\`, \`Пушкина_29/notes/zu3_fragment_zones_2026-10-26.png\`, \`Пушкина_29/notes/zu3_fragment_vertical_2026-10-26.png\`
- **Снимок:** `.cursor/backups/20261026T143224/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261026T143224`


### 2026-10-26 14:21 — зоны асфальт/плитка на схеме ЗУ3

- **Агент:** cursor
- **Проект:** Pushkina_29
- **Файлы:** \`Пушкина_29/Приложение 1 - Схема зон покрытия (плитка-асфальт) - Пушкина 29.pdf\`, \`Пушкина_29/scripts/generate_coverage_scheme_pdf.py\`, \`Пушкина_29/notes/zu3_fragment_zones_2026-10-26.png\`
- **Снимок:** `.cursor/backups/20261026T142114/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261026T142114`


### 2026-10-26 14:16 — ЗУ3 фрагмент вертикально

- **Агент:** cursor
- **Проект:** Pushkina_29
- **Файлы:** \`Пушкина_29/Приложение 1 - Схема зон покрытия (плитка-асфальт) - Пушкина 29.pdf\`, \`Пушкина_29/scripts/generate_coverage_scheme_pdf.py\`, \`Пушкина_29/notes/zu3_fragment_source_2026-10-26.png\`, \`Пушкина_29/notes/zu3_fragment_vertical_2026-10-26.png\`
- **Снимок:** `.cursor/backups/20261026T141645/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261026T141645`


### 2026-10-26 14:12 — ЗУ3 вырез по чёрному контуру Paint

- **Агент:** cursor
- **Проект:** Pushkina_29
- **Файлы:** \`Пушкина_29/Приложение 1 - Схема зон покрытия (плитка-асфальт) - Пушкина 29.pdf\`, \`Пушкина_29/scripts/generate_coverage_scheme_pdf.py\`, \`Пушкина_29/notes/zu3_black_contour_guide_2026-10-26.jpg\`
- **Снимок:** `.cursor/backups/20261026T141207/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261026T141207`


### 2026-10-26 14:02 — ЗУ3 строго по красному контуру

- **Агент:** cursor
- **Проект:** pushkina29
- **Файлы:** \`Пушкина_29/Приложение 1 - Схема зон покрытия (плитка-асфальт) - Пушкина 29.pdf\`, \`Пушкина_29/scripts/generate_coverage_scheme_pdf.py\`
- **Снимок:** `.cursor/backups/20261026T140253/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261026T140253`


### 2026-10-26 13:53 — вырез ЗУ3 по чёрной рамке со скрина

- **Агент:** cursor
- **Проект:** pushkina29
- **Файлы:** \`Пушкина_29/Приложение 1 - Схема зон покрытия (плитка-асфальт) - Пушкина 29.pdf\`, \`Пушкина_29/scripts/generate_coverage_scheme_pdf.py\`
- **Снимок:** `.cursor/backups/20261026T135316/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261026T135316`


### 2026-10-26 13:39 — обрезка схемы ЗУ3 по красному контуру

- **Агент:** cursor
- **Проект:** pushkina29
- **Файлы:** \`Пушкина_29/Приложение 1 - Схема зон покрытия (плитка-асфальт) - Пушкина 29.pdf\`, \`Пушкина_29/scripts/generate_coverage_scheme_pdf.py\`
- **Снимок:** `.cursor/backups/20261026T133934/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261026T133934`


### 2026-10-26 13:32 — схема ЗУ3 из Прил.2 без плитки/асфальта

- **Агент:** cursor
- **Проект:** pushkina29
- **Файлы:** \`Пушкина_29/Приложение 1 - Схема зон покрытия (плитка-асфальт) - Пушкина 29.pdf\`, \`Пушкина_29/scripts/generate_coverage_scheme_pdf.py\`
- **Снимок:** `.cursor/backups/20261026T133250/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261026T133250`


### 2026-10-26 13:07 — схема зон покрытия плитка-асфальт 2026-10-26

- **Агент:** cursor
- **Проект:** pushkina29
- **Файлы:** \`Пушкина_29/Приложение 1 - Схема зон покрытия (плитка-асфальт) - Пушкина 29.pdf\`, \`Пушкина_29/scripts/generate_coverage_scheme_pdf.py\`
- **Снимок:** `.cursor/backups/20261026T130743/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261026T130743`


### 2026-10-26 11:43 — BLE HCI USER connect+read OK

- **Агент:** cursor
- **Проект:** Daly_BMS_7-17S_200A
- **Файлы:** \`Платы и модули/BMS/Daly_BMS_7-17S_200A/scripts/daly_ble_probe.py\`, \`Платы и модули/BMS/Daly_BMS_7-17S_200A/scripts/daly_ble_connect.sh\`, \`Платы и модули/BMS/Daly_BMS_7-17S_200A/notes/BLE_PI5.md\`, \`Платы и модули/BMS/Daly_BMS_7-17S_200A/notes/INSTANCE.md\`, \`Платы и модули/BMS/Daly_BMS_7-17S_200A/README.md\`, \`Платы и модули/BMS/Daly_BMS_7-17S_200A/PINOUT.md\`
- **Снимок:** `.cursor/backups/20261026T114352/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261026T114352`


### 2026-10-26 10:51 — Daly DO 12V при ручном нагреве

- **Агент:** cursor
- **Проект:** BMS
- **Файлы:** \`Платы и модули/BMS/Daly_BMS_7-17S_200A/notes/HEATING.md\`, \`Платы и модули/BMS/Daly_BMS_7-17S_200A/PINOUT.md\`, \`Платы и модули/BMS/Daly_BMS_7-17S_200A/notes/INSTANCE.md\`
- **Снимок:** `.cursor/backups/20261026T105139/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261026T105139`


### 2026-10-26 10:48 — Daly APP RS485/CAN протокол

- **Агент:** cursor
- **Проект:** BMS
- **Файлы:** \`Платы и модули/BMS/Daly_BMS_7-17S_200A/TECH_SUMMARY.md\`, \`Платы и модули/BMS/Daly_BMS_7-17S_200A/notes/HEATING.md\`, \`Платы и модули/BMS/Daly_BMS_7-17S_200A/notes/INSTANCE.md\`, \`Платы и модули/BMS/Daly_BMS_7-17S_200A/PINOUT.md\`, \`Платы и модули/BMS/Daly_BMS_7-17S_200A/notes/app_protocol_overview.png\`, \`Платы и модули/BMS/Daly_BMS_7-17S_200A/notes/app_protocol_rs485_can.png\`
- **Снимок:** `.cursor/backups/20261026T104830/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261026T104830`


### 2026-10-26 10:22 — Daly APP ручной нагрев подтверждён

- **Агент:** cursor
- **Проект:** BMS
- **Файлы:** \`Платы и модули/BMS/Daly_BMS_7-17S_200A/notes/HEATING.md\`, \`Платы и модули/BMS/Daly_BMS_7-17S_200A/notes/INSTANCE.md\`, \`Платы и модули/BMS/Daly_BMS_7-17S_200A/notes/app_quick_settings_heating.png\`
- **Снимок:** `.cursor/backups/20261026T102253/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261026T102253`


### 2026-10-26 10:07 — Daly HEATING DO реле + BLE probe

- **Агент:** cursor
- **Проект:** BMS
- **Файлы:** \`Платы и модули/BMS/Daly_BMS_7-17S_200A/notes/HEATING.md\`, \`Платы и модули/BMS/Daly_BMS_7-17S_200A/notes/INSTANCE.md\`, \`Платы и модули/BMS/Daly_BMS_7-17S_200A/notes/app_scan_DL-73C142001510.png\`, \`Платы и модули/BMS/Daly_BMS_7-17S_200A/PINOUT.md\`, \`Платы и модули/BMS/Daly_BMS_7-17S_200A/README.md\`, \`Платы и модули/BMS/README.md\`
- **Снимок:** `.cursor/backups/20261026T100730/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261026T100730`


### 2026-10-26 09:50 — папка Daly Smart BMS 7-17S 200A

- **Агент:** cursor
- **Проект:** BMS
- **Файлы:** \`Платы и модули/BMS/Daly_BMS_7-17S_200A\`, \`Платы и модули/BMS/README.md\`, \`.cursor/rules/module-docs-priority.mdc\`
- **Снимок:** `.cursor/backups/20261026T095017/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261026T095017`


### 2026-10-23 20:14 — Мануалы TSS RE + готовность подключения

- **Агент:** cursor
- **Проект:** deye20k-tss
- **Файлы:** \`Платы и модули/Дизельные_генераторы/TSS_TQc_22TS_ST_АД-16С-Т400/downloads/TSS_AD-16C-T400_Standart_RE.pdf\`, \`Платы и модули/Дизельные_генераторы/TSS_TQc_22TS_ST_АД-16С-Т400/downloads/TSS_AD-16S-T400-1RKM5_datasheet.pdf\`, \`Платы и модули/Дизельные_генераторы/TSS_TQc_22TS_ST_АД-16С-Т400/notes/ГОТОВНОСТЬ_ПОДКЛЮЧЕНИЕ_2026-10-23.md\`, \`Платы и модули/Дизельные_генераторы/TSS_TQc_22TS_ST_АД-16С-Т400/TECH_SUMMARY.md\`, \`Платы и модули/Дизельные_генераторы/TSS_TQc_22TS_ST_АД-16С-Т400/README.md\`, \`Платы и модули/Дизельные_генераторы/TSS_TQc_22TS_ST_АД-16С-Т400/source_url.txt\`
- **Снимок:** `.cursor/backups/20261023T201458/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261023T201458`


### 2026-10-23 20:07 — Параллель dry contact оба INV + один автомат GEN

- **Агент:** cursor
- **Проект:** deye20k-tss
- **Файлы:** \`Платы и модули/Солнечные_инверторы/Deye_SUN-20K-SG05LP3-EU-SM2/notes/АВТОЗАПУСК_ГЕНЕРАТОР_TSS_2xDeye20K.md\`, \`Платы и модули/Солнечные_инверторы/Deye_SUN-20K-SG05LP3-EU-SM2/generated/АВТОЗАПУСК_TSS_TQc22_2xDeye20K.pdf\`, \`Платы и модули/Солнечные_инверторы/Deye_SUN-20K-SG05LP3-EU-SM2/scripts/generate_autostart_tss_pdf.py\`, \`Платы и модули/Дизельные_генераторы/TSS_TQc_22TS_ST_АД-16С-Т400/TECH_SUMMARY.md\`, \`Платы и модули/Дизельные_генераторы/TSS_TQc_22TS_ST_АД-16С-Т400/README.md\`, \`Платы и модули/Дизельные_генераторы/TSS_TQc_22TS_ST_АД-16С-Т400/pic/panel_INV1_INV2_GEN_breaker_2026-10-23.jpg\`, \`.cursor/chat.md\`
- **Снимок:** `.cursor/backups/20261023T200749/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261023T200749`


### 2026-10-23 19:56 — Автозапуск TSS TQc22 + 2x Deye20K чеклист PDF

- **Агент:** cursor
- **Проект:** deye20k-tss
- **Файлы:** \`Платы и модули/Дизельные_генераторы/TSS_TQc_22TS_ST_АД-16С-Т400/README.md\`, \`Платы и модули/Дизельные_генераторы/TSS_TQc_22TS_ST_АД-16С-Т400/TECH_SUMMARY.md\`, \`Платы и модули/Солнечные_инверторы/Deye_SUN-20K-SG05LP3-EU-SM2/notes/АВТОЗАПУСК_ГЕНЕРАТОР_TSS_2xDeye20K.md\`, \`Платы и модули/Солнечные_инверторы/Deye_SUN-20K-SG05LP3-EU-SM2/generated/АВТОЗАПУСК_TSS_TQc22_2xDeye20K.pdf\`, \`Платы и модули/Солнечные_инверторы/Deye_SUN-20K-SG05LP3-EU-SM2/scripts/generate_autostart_tss_pdf.py\`, \`Платы и модули/Солнечные_инверторы/Deye_SUN-20K-SG05LP3-EU-SM2/TECH_SUMMARY.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20261023T195616/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261023T195616`


### 2026-10-23 15:45 — date-stamp-on-changes alwaysApply

- **Агент:** cursor
- **Проект:** cursor-rules
- **Файлы:** \`.cursor/rules/date-stamp-on-changes.mdc\`, \`.cursor/rules/core-standards-and-workflow.mdc\`, \`.cursor/rules/workspace-global-mandatory.mdc\`, \`.cursor/RULES_MASTER_PLAN.md\`, \`.cursor/chat.md\`
- **Снимок:** `.cursor/backups/20261023T154546/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261023T154546`


### 2026-10-23 11:41 — jk_ble_pylon_deye 0.1.7 CAN лог TX+RX флеш

- **Агент:** cursor
- **Проект:** ESP32-S3-RS485-CAN
- **Файлы:** \`Платы и модули/ESP32-S3-RS485-CAN/firmware/jk_ble_pylon_deye/include/can_rx_log.h\`, \`Платы и модули/ESP32-S3-RS485-CAN/firmware/jk_ble_pylon_deye/src/can_rx_log.cpp\`, \`Платы и модули/ESP32-S3-RS485-CAN/firmware/jk_ble_pylon_deye/src/twai_bus.cpp\`, \`Платы и модули/ESP32-S3-RS485-CAN/firmware/jk_ble_pylon_deye/src/web_ui.cpp\`, \`Платы и модули/ESP32-S3-RS485-CAN/firmware/jk_ble_pylon_deye/src/main.cpp\`, \`Платы и модули/ESP32-S3-RS485-CAN/firmware/jk_ble_pylon_deye/platformio.ini\`
- **Снимок:** `.cursor/backups/20261023T114109/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261023T114109`


### 2026-10-23 11:28 — jk_ble_pylon_deye 0.1.6 CAN RX лог во флеш LittleFS

- **Агент:** cursor
- **Проект:** ESP32-S3-RS485-CAN
- **Файлы:** \`Платы и модули/ESP32-S3-RS485-CAN/firmware/jk_ble_pylon_deye/include/can_rx_log.h\`, \`Платы и модули/ESP32-S3-RS485-CAN/firmware/jk_ble_pylon_deye/src/can_rx_log.cpp\`, \`Платы и модули/ESP32-S3-RS485-CAN/firmware/jk_ble_pylon_deye/src/main.cpp\`, \`Платы и модули/ESP32-S3-RS485-CAN/firmware/jk_ble_pylon_deye/src/web_ui.cpp\`, \`Платы и модули/ESP32-S3-RS485-CAN/firmware/jk_ble_pylon_deye/platformio.ini\`, \`Платы и модули/ESP32-S3-RS485-CAN/firmware/jk_ble_pylon_deye/README.md\`, \`Платы и модули/ESP32-S3-RS485-CAN/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261023T112816/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261023T112816`


### 2026-10-23 11:15 — v0.1.5 can rx log

- **Агент:** cursor
- **Проект:** ESP32-S3-RS485-CAN
- **Файлы:** \`Платы и модули/ESP32-S3-RS485-CAN/firmware/jk_ble_pylon_deye/src/can_rx_log.cpp\`, \`Платы и модули/ESP32-S3-RS485-CAN/firmware/jk_ble_pylon_deye/src/web_ui.cpp\`, \`Платы и модули/ESP32-S3-RS485-CAN/firmware/jk_ble_pylon_deye/src/twai_bus.cpp\`
- **Снимок:** `.cursor/backups/20261023T111526/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261023T111526`


### 2026-10-23 11:11 — v0.1.4 no auto after scan, CAN SOC hold

- **Агент:** cursor
- **Проект:** ESP32-S3-RS485-CAN
- **Файлы:** \`Платы и модули/ESP32-S3-RS485-CAN/firmware/jk_ble_pylon_deye/src/jk_ble.cpp\`, \`Платы и модули/ESP32-S3-RS485-CAN/firmware/jk_ble_pylon_deye/src/pylon_can.cpp\`, \`Платы и модули/ESP32-S3-RS485-CAN/firmware/jk_ble_pylon_deye/src/web_ui.cpp\`
- **Снимок:** `.cursor/backups/20261023T111102/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261023T111102`


### 2026-10-23 10:51 — v0.1.3 ble reset pairing

- **Агент:** cursor
- **Проект:** ESP32-S3-RS485-CAN
- **Файлы:** \`Платы и модули/ESP32-S3-RS485-CAN/firmware/jk_ble_pylon_deye/src/jk_ble.cpp\`, \`Платы и модули/ESP32-S3-RS485-CAN/firmware/jk_ble_pylon_deye/src/web_ui.cpp\`, \`Платы и модули/ESP32-S3-RS485-CAN/firmware/jk_ble_pylon_deye/include/jk_ble.h\`
- **Снимок:** `.cursor/backups/20261023T105141/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261023T105141`


### 2026-10-23 10:40 — v0.1.2 scan disconnect discover-only

- **Агент:** cursor
- **Проект:** ESP32-S3-RS485-CAN
- **Файлы:** \`Платы и модули/ESP32-S3-RS485-CAN/firmware/jk_ble_pylon_deye/src/jk_ble.cpp\`, \`Платы и модули/ESP32-S3-RS485-CAN/firmware/jk_ble_pylon_deye/src/web_ui.cpp\`, \`Платы и модули/ESP32-S3-RS485-CAN/firmware/jk_ble_pylon_deye/platformio.ini\`
- **Снимок:** `.cursor/backups/20261023T104034/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261023T104034`


### 2026-10-23 10:14 — XKeen OOM-guard офисный роутер

- **Агент:** cursor
- **Проект:** keenetic-office
- **Файлы:** \`keenetic-routers.md\`, \`.cursor/scripts/install-office-xkeen-oom-guard.sh\`
- **Снимок:** `.cursor/backups/20261023T101434/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261023T101434`


### 2026-10-23 10:06 — jk_ble_pylon_deye v0.1.1 captive portal

- **Агент:** cursor
- **Проект:** ESP32-S3-RS485-CAN
- **Файлы:** \`Платы и модули/ESP32-S3-RS485-CAN/firmware/jk_ble_pylon_deye/src/web_ui.cpp\`, \`Платы и модули/ESP32-S3-RS485-CAN/firmware/jk_ble_pylon_deye/platformio.ini\`, \`Платы и модули/ESP32-S3-RS485-CAN/firmware/jk_ble_pylon_deye/README.md\`, \`Платы и модули/ESP32-S3-RS485-CAN/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261023T100615/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261023T100615`


### 2026-10-23 09:55 — jk_ble_pylon_deye v0.1.0: JK BLE → Pylon CAN Deye + SoftAP

- **Агент:** cursor
- **Проект:** ESP32-S3-RS485-CAN
- **Файлы:** \`Платы и модули/ESP32-S3-RS485-CAN/firmware/jk_ble_pylon_deye\`, \`Платы и модули/ESP32-S3-RS485-CAN/README.md\`, \`Платы и модули/ESP32-S3-RS485-CAN/CHANGELOG.md\`, \`Платы и модули/ESP32-S3-RS485-CAN/TECH_SUMMARY.md\`, \`Платы и модули/BMS/JK_B2A20S20P/README.md\`, \`Платы и модули/BMS/JK_B2A20S20P/TECH_SUMMARY.md\`, \`Платы и модули/Солнечные_инверторы/Deye_SUN-6.6K-OG03LP1-EU-AM2/notes/README.md\`
- **Снимок:** `.cursor/backups/20261023T095559/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261023T095559`


### 2026-10-21 16:57 — MIN v0.4.6 radioForceOff no SoftAP

- **Агент:** cursor
- **Проект:** Polaris_GEM_e6_2017
- **Файлы:** \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/src/main_can_min.cpp\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/platformio.ini\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/README.md\`
- **Снимок:** `.cursor/backups/20261021T165700/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261021T165700`


### 2026-10-21 16:51 — MIN v0.4.5b LED heartbeat mostly-ON

- **Агент:** cursor
- **Проект:** Polaris_GEM_e6_2017
- **Файлы:** \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/src/main_can_min.cpp\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/README.md\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/scripts/flash-can-min.sh\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/scripts/build.sh\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/releases/gem_bmc_esp32c3_v0.4.5_MCP2515.bin\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/releases/gem_bmc_esp32c3_v0.4.5_TJA1050.bin\`
- **Снимок:** `.cursor/backups/20261021T165102/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261021T165102`


### 2026-10-21 16:46 — v0.4.4 LED blink fix

- **Агент:** cursor
- **Проект:** gem-bmc-esp32c3
- **Файлы:** \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/src/main_can_min.cpp\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/src/main.cpp\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/README.md\`
- **Снимок:** `.cursor/backups/20261021T164653/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261021T164653`


### 2026-10-21 16:24 — v0.4.3 10F3=1Hz factory

- **Агент:** cursor
- **Проект:** gem-bmc-esp32c3
- **Файлы:** \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/src/main_can_min.cpp\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/src/main.cpp\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/README.md\`
- **Снимок:** `.cursor/backups/20261021T162448/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261021T162448`


### 2026-10-21 15:31 — Pi5 worker auth gmail + REMOTE_CONTROL

- **Агент:** cursor
- **Проект:** remote-control
- **Файлы:** \`REMOTE_CONTROL.md\`
- **Снимок:** `.cursor/backups/20261021T153105/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261021T153105`


### 2026-10-21 15:14 — PINOUT: делитель SO для MCP2515 5V

- **Агент:** cursor
- **Проект:** gem-bmc-esp32c3
- **Файлы:** \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/PINOUT.md\`
- **Снимок:** `.cursor/backups/20261021T151456/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261021T151456`


### 2026-10-21 14:25 — bench-bmc-gap-check.sh стенд без машины

- **Агент:** cursor
- **Проект:** gem-bmc
- **Файлы:** \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/scripts/bench-bmc-gap-check.sh\`
- **Снимок:** `.cursor/backups/20261021T142541/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261021T142541`


### 2026-10-21 14:22 — v0.4.2 up/GAP + can-watch-bmc-vcm

- **Агент:** cursor
- **Проект:** gem-bmc-esp32c3
- **Файлы:** \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/scripts/can-watch-bmc-vcm.py\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/src/main_can_min.cpp\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/README.md\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/releases/gem_bmc_esp32c3_v0.4.2_TJA1050.bin\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/releases/gem_bmc_esp32c3_v0.4.2_MCP2515.bin\`
- **Снимок:** `.cursor/backups/20261021T142230/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261021T142230`


### 2026-10-21 14:09 — MIN v0.4.1 P1820/PAYLOAD_10

- **Агент:** cursor
- **Проект:** gem-bmc-esp32c3
- **Файлы:** \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/src/bmc_can_gen.cpp\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/include/bmc_can_gen.h\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/src/main_can_min.cpp\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/README.md\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/scripts/build.sh\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/scripts/flash-can-min.sh\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/releases/gem_bmc_esp32c3_v0.4.1_TJA1050.bin\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/releases/gem_bmc_esp32c3_v0.4.1_MCP2515.bin\`
- **Снимок:** `.cursor/backups/20261021T140923/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261021T140923`


### 2026-10-21 14:08 — до фикса P1820/PAYLOAD_10

- **Агент:** cursor
- **Проект:** gem-bmc-esp32c3
- **Файлы:** \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/src/bmc_can_gen.cpp\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/include/bmc_can_gen.h\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/README.md\`
- **Снимок:** `.cursor/backups/20261021T140819/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261021T140819`


### 2026-10-21 13:07 — ёмкость АКБ 235 Ah факт

- **Агент:** cursor
- **Проект:** Deye_SUN-6.6K
- **Файлы:** \`Платы и модули/Солнечные_инверторы/Deye_SUN-6.6K-OG03LP1-EU-AM2/notes/DEYE_CLOUD_AK_YAK_33_НАСТРОЙКИ.md\`
- **Снимок:** `.cursor/backups/20261021T130755/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261021T130755`


### 2026-10-21 13:03 — настройки Ак-Як 33 по шаблону ЭЛЬТАВР

- **Агент:** cursor
- **Проект:** Deye_SUN-6.6K
- **Файлы:** \`Платы и модули/Солнечные_инверторы/Deye_SUN-6.6K-OG03LP1-EU-AM2/notes/DEYE_CLOUD_AK_YAK_33_НАСТРОЙКИ.md\`
- **Снимок:** `.cursor/backups/20261021T130317/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261021T130317`


### 2026-10-21 10:48 — snapshot inverter settings Ak-Yak

- **Агент:** cursor
- **Проект:** Deye_SUN-6.6K
- **Файлы:** \`Платы и модули/Солнечные_инверторы/Deye_SUN-6.6K-OG03LP1-EU-AM2/notes/DEYE_CLOUD_AK_YAK_33_НАСТРОЙКИ.md\`, \`Платы и модули/Солнечные_инверторы/Deye_SUN-6.6K-OG03LP1-EU-AM2/notes/DEYE_CLOUD_AK_YAK_33.md\`, \`Платы и модули/Солнечные_инверторы/Deye_SUN-6.6K-OG03LP1-EU-AM2/notes/README.md\`
- **Снимок:** `.cursor/backups/20261021T104834/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261021T104834`


### 2026-10-21 10:20 — RUB Moscow plant settings

- **Агент:** cursor
- **Проект:** Deye_SUN-6.6K
- **Файлы:** \`Платы и модули/Солнечные_инверторы/Deye_SUN-6.6K-OG03LP1-EU-AM2/notes/DEYE_CLOUD_AK_YAK_33.md\`
- **Снимок:** `.cursor/backups/20261021T102039/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261021T102039`


### 2026-10-21 10:14 — Deye Cloud Ак-Як 33 plant+logger

- **Агент:** cursor
- **Проект:** Deye_SUN-6.6K
- **Файлы:** \`Платы и модули/Солнечные_инверторы/Deye_SUN-6.6K-OG03LP1-EU-AM2/notes/DEYE_CLOUD_AK_YAK_33.md\`, \`Платы и модули/Солнечные_инверторы/Deye_SUN-6.6K-OG03LP1-EU-AM2/notes/README.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20261021T101458/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261021T101458`


### 2026-10-20 15:58 — PDF GEN: FAQ Gen Force vs Start

- **Агент:** cursor
- **Проект:** Deye_SUN-6.6K
- **Файлы:** \`Платы и модули/Солнечные_инверторы/Deye_SUN-6.6K-OG03LP1-EU-AM2/scripts/generate_gen_setup_pdf.py\`, \`Платы и модули/Солнечные_инверторы/Deye_SUN-6.6K-OG03LP1-EU-AM2/generated/НАСТРОЙКА_ГЕНЕРАТОРА_Deye6.6K_Load_и_заряд_АКБ.pdf\`
- **Снимок:** `.cursor/backups/20261020T155858/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261020T155858`


### 2026-10-20 15:19 — PDF настройка генератора Load+заряд без Gen Force

- **Агент:** cursor
- **Проект:** Deye_SUN-6.6K
- **Файлы:** \`Платы и модули/Солнечные_инверторы/Deye_SUN-6.6K-OG03LP1-EU-AM2/scripts/generate_gen_setup_pdf.py\`, \`Платы и модули/Солнечные_инверторы/Deye_SUN-6.6K-OG03LP1-EU-AM2/generated/НАСТРОЙКА_ГЕНЕРАТОРА_Deye6.6K_Load_и_заряд_АКБ.pdf\`, \`Платы и модули/Солнечные_инверторы/Deye_SUN-6.6K-OG03LP1-EU-AM2/notes/README.md\`
- **Снимок:** `.cursor/backups/20261020T151936/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261020T151936`


### 2026-10-20 13:46 — PDF описания неисправности для СЦ + материалы video Drive

- **Агент:** cursor
- **Проект:** Must_PV18-4024_PRO_II
- **Файлы:** \`Платы и модули/Солнечные_инверторы/Must_PV18-4024_PRO_II/notes/service_fault_2026-10-20\`, \`Платы и модули/Солнечные_инверторы/Must_PV18-4024_PRO_II/CHANGELOG.md\`, \`Платы и модули/Солнечные_инверторы/Must_PV18-4024_PRO_II/notes/README.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20261020T134633/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261020T134633`


### 2026-10-19 18:08 — client3 audio+photos analysis

- **Агент:** cursor
- **Проект:** Deye_SUN-6.6K
- **Файлы:** \`Платы и модули/Солнечные_инверторы/Deye_SUN-6.6K-OG03LP1-EU-AM2/notes/client3_2026-10-19\`, \`Платы и модули/Солнечные_инверторы/Deye_SUN-6.6K-OG03LP1-EU-AM2/notes/README.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20261019T180836/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261019T180836`


### 2026-10-16 15:19 — RC ON 2026-10-16

- **Агент:** cursor
- **Проект:** cursor-remote-control
- **Файлы:** \`REMOTE_CONTROL.md\`
- **Снимок:** `.cursor/backups/20261016T151929/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261016T151929`


### 2026-10-13 18:11 — manual PDF + TECH_SUMMARY

- **Агент:** cursor
- **Проект:** aqara-e1
- **Файлы:** \`Платы и модули/Aqara_Camera_E1_CH-C01E/README.md\`, \`Платы и модули/Aqara_Camera_E1_CH-C01E/TECH_SUMMARY.md\`, \`Платы и модули/Aqara_Camera_E1_CH-C01E/source_url.txt\`, \`Платы и модули/Aqara_Camera_E1_CH-C01E/downloads/Camera-E1_User-Manual_V7_2023-11.pdf\`
- **Снимок:** `.cursor/backups/20261013T181140/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261013T181140`


### 2026-10-12 12:25 — Русский мануал Adion восстановлен и переименован

- **Агент:** cursor
- **Проект:** Adion_Expert_6kW_Twin
- **Файлы:** \`Платы и модули/Солнечные_инверторы/Adion_Expert_6kW_Twin/downloads/ADION_AXPERT_KING_II_6.0kW_TWIN-B_manual_RU.pdf\`, \`Платы и модули/Солнечные_инверторы/Adion_Expert_6kW_Twin/source_url.txt\`, \`Платы и модули/Солнечные_инверторы/Adion_Expert_6kW_Twin/PINOUT.md\`, \`Платы и модули/Солнечные_инверторы/Adion_Expert_6kW_Twin/TECH_SUMMARY.md\`, \`Платы и модули/Солнечные_инверторы/Adion_Expert_6kW_Twin/НАСТРОЙКА_ЭКСПЛУАТАЦИЯ.md\`, \`Платы и модули/Солнечные_инверторы/Adion_Expert_6kW_Twin/download_report.json\`, \`Платы и модули/Солнечные_инверторы/Adion_Expert_6kW_Twin/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261012T122507/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261012T122507`


### 2026-10-12 08:56 — UART bootloop CH-C01E, заметка и контекст

- **Агент:** cursor
- **Проект:** aqara-e1
- **Файлы:** \`Платы и модули/Aqara_Camera_E1_CH-C01E/README.md\`, \`Платы и модули/Aqara_Camera_E1_CH-C01E/notes/UART_BOOTLOOP_2026-10-12.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20261012T085622/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261012T085622`


### 2026-10-08 20:49 — Удалено слово межевание; приложение 2 переименовано в чертёж территории

- **Агент:** cursor
- **Проект:** Пушкина_29
- **Файлы:** \`Пушкина_29/Обращение - Пушкина 29.docx\`, \`Пушкина_29/Приложение 1 - Схема двора - Пушкина 29.pdf\`, \`Пушкина_29/Приложение 2 - Чертёж территории - Пушкина 29.pdf\`
- **Снимок:** `.cursor/backups/20261008T204907/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261008T204907`


### 2026-10-08 20:45 — Перед удалением слова межевание

- **Агент:** cursor
- **Проект:** Пушкина_29
- **Файлы:** \`Пушкина_29/Обращение - Пушкина 29.docx\`, \`Пушкина_29/Приложение 1 - Схема двора - Пушкина 29.pdf\`, \`Пушкина_29/Приложение 2 - Чертёж межевания - Пушкина 29.pdf\`
- **Снимок:** `.cursor/backups/20261008T204528/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261008T204528`


### 2026-10-08 20:39 — Добавлена Меджитова А.Н., кв. 10; таблица пересортирована

- **Агент:** cursor
- **Проект:** Пушкина_29
- **Файлы:** \`Пушкина_29/Обращение - Пушкина 29.docx\`
- **Снимок:** `.cursor/backups/20261008T203927/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261008T203927`


### 2026-10-08 20:37 — Перед добавлением Меджитовой А.Н., кв. 10

- **Агент:** cursor
- **Проект:** Пушкина_29
- **Файлы:** \`Пушкина_29/Обращение - Пушкина 29.docx\`
- **Снимок:** `.cursor/backups/20261008T203735/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261008T203735`


### 2026-10-08 20:21 — Исправлены инициалы: Аверина Е.И.

- **Агент:** cursor
- **Проект:** Пушкина_29
- **Файлы:** \`Пушкина_29/Обращение - Пушкина 29.docx\`
- **Снимок:** `.cursor/backups/20261008T202128/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261008T202128`


### 2026-10-08 20:21 — Перед исправлением инициалов Авериной Е.Н. → Е.И.

- **Агент:** cursor
- **Проект:** Пушкина_29
- **Файлы:** \`Пушкина_29/Обращение - Пушкина 29.docx\`
- **Снимок:** `.cursor/backups/20261008T202109/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261008T202109`


### 2026-10-08 20:13 — Добавлена 8-я стойка бельевой сушилки под снос; схема и обращение

- **Агент:** cursor
- **Проект:** Пушкина_29
- **Файлы:** \`Пушкина_29/Обращение - Пушкина 29.docx\`, \`Пушкина_29/Приложение 1 - Схема двора - Пушкина 29.pdf\`
- **Снимок:** `.cursor/backups/20261008T201340/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261008T201340`


### 2026-10-08 20:11 — Перед добавлением 8-й стойки бельевой сушилки под снос

- **Агент:** cursor
- **Проект:** Пушкина_29
- **Файлы:** \`Пушкина_29/Обращение - Пушкина 29.docx\`, \`Пушкина_29/Приложение 1 - Схема двора - Пушкина 29.pdf\`
- **Снимок:** `.cursor/backups/20261008T201155/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261008T201155`


### 2026-10-08 19:52 — Кирпичная клумба П укорочена точно до уровня Д1

- **Агент:** cursor
- **Проект:** Пушкина_29
- **Файлы:** \`Пушкина_29/Приложение 1 - Схема двора - Пушкина 29.pdf\`
- **Снимок:** `.cursor/backups/20261008T195214/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261008T195214`


### 2026-10-08 19:51 — Перед укорачиванием клумбы до уровня Д1

- **Агент:** cursor
- **Проект:** Пушкина_29
- **Файлы:** \`Пушкина_29/Приложение 1 - Схема двора - Пушкина 29.pdf\`
- **Снимок:** `.cursor/backups/20261008T195108/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261008T195108`


### 2026-10-08 19:33 — Кирпичная клумба П продлена выше дерева Д1

- **Агент:** cursor
- **Проект:** Пушкина_29
- **Файлы:** \`Пушкина_29/Приложение 1 - Схема двора - Пушкина 29.pdf\`
- **Снимок:** `.cursor/backups/20261008T193337/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261008T193337`


### 2026-10-08 19:31 — Перед продлением кирпичной клумбы П за Д1

- **Агент:** cursor
- **Проект:** Пушкина_29
- **Файлы:** \`Пушкина_29/Приложение 1 - Схема двора - Пушкина 29.pdf\`
- **Снимок:** `.cursor/backups/20261008T193133/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261008T193133`


### 2026-10-08 18:51 — Явные чёрные рамки таблицы подписей для мобильного просмотра

- **Агент:** cursor
- **Проект:** Пушкина_29
- **Файлы:** \`Пушкина_29/Обращение - Пушкина 29.docx\`
- **Снимок:** `.cursor/backups/20261008T185100/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261008T185100`


### 2026-10-08 18:50 — Перед явными рамками таблицы подписей

- **Агент:** cursor
- **Проект:** Пушкина_29
- **Файлы:** \`Пушкина_29/Обращение - Пушкина 29.docx\`
- **Снимок:** `.cursor/backups/20261008T185022/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261008T185022`


### 2026-10-08 18:23 — Финал: аккуратная схема без С2, обращение на 2 страницы

- **Агент:** cursor
- **Проект:** Пушкина_29
- **Файлы:** \`Пушкина_29/Обращение - Пушкина 29.docx\`, \`Пушкина_29/Приложение 1 - Схема двора - Пушкина 29.pdf\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20261008T182353/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261008T182353`


### 2026-10-08 18:20 — Аккуратная пересборка схемы без С2 и исправление формулировок

- **Агент:** cursor
- **Проект:** Пушкина_29
- **Файлы:** \`Пушкина_29/Обращение - Пушкина 29.docx\`, \`Пушкина_29/Приложение 1 - Схема двора - Пушкина 29.pdf\`
- **Снимок:** `.cursor/backups/20261008T182058/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261008T182058`


### 2026-10-08 18:11 — С2 не трогать, кирpичная клумба

- **Агент:** cursor
- **Проект:** Пушкина_29
- **Файлы:** \`Пушкина_29/Обращение - Пушкина 29.docx\`, \`Пушкина_29/Приложение 1 - Схема двора - Пушкина 29.pdf\`
- **Снимок:** `.cursor/backups/20261008T181142/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261008T181142`


### 2026-10-08 15:20 — Опоры ЛЭП под замену: схема + п.3 обращения

- **Агент:** cursor
- **Проект:** Пушкина_29
- **Файлы:** \`Пушкина_29/Обращение - Пушкина 29.docx\`
- **Снимок:** `.cursor/backups/20261008T152031/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261008T152031`


### 2026-10-08 14:50 — Новый проект зеркала Пушкина_29 → Drive + правило

- **Агент:** cursor
- **Проект:** drive-folder-sync
- **Файлы:** \`Проекты/drive-folder-sync\`, \`.cursor/rules/pushkina29-drive-sync.mdc\`, \`Проекты/README.md\`
- **Снимок:** `.cursor/backups/20261008T145049/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261008T145049`


### 2026-10-08 14:39 — Деревья на схеме + текст обращения

- **Агент:** cursor
- **Проект:** Пушкина_29
- **Файлы:** \`Пушкина_29/Обращение - Пушкина 29.docx\`, \`Пушкина_29/Схема двора (межевание) - Пушкина 29.pdf\`
- **Снимок:** `.cursor/backups/20261008T143917/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261008T143917`


### 2026-10-08 14:17 — Правки обращения + схема двора

- **Агент:** cursor
- **Проект:** Пушкина_29
- **Файлы:** \`Пушкина_29/Обращение - Пушкина 29.docx\`
- **Снимок:** `.cursor/backups/20261008T141717/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261008T141717`


### 2026-10-08 07:48 — resolve() для запуска через симлинки ~/.local/bin

- **Агент:** cursor
- **Проект:** bybit
- **Файлы:** \`.cursor/scripts/bybit-balance.py\`, \`.cursor/scripts/bybit-dashboard.py\`, \`.cursor/scripts/bybit-recommendations.py\`, \`.cursor/scripts/bybit-spot-order.py\`, \`.cursor/scripts/bybit-watch.py\`
- **Снимок:** `.cursor/backups/20261008T074804/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261008T074804`


### 2026-10-07 18:02 — xray nightly update timer

- **Агент:** cursor
- **Проект:** ai_assistant
- **Файлы:** \`Проекты/ai_assistant/scripts/xray-nightly-update.sh\`, \`Проекты/ai_assistant/scripts/install-xray-nightly-update-timer.sh\`, \`Проекты/ai_assistant/CHANGELOG.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20261007T180259/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261007T180259`


### 2026-10-07 15:10 — 3x-ui client Владимир + vpn-guide

- **Агент:** cursor
- **Проект:** ai_assistant
- **Файлы:** \`vpn-guide.md\`
- **Снимок:** `.cursor/backups/20261007T151029/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261007T151029`


### 2026-10-07 14:30 — HA: удаление ESP Camera (карточка, кэш HK, YAML-комментарий)

- **Агент:** cursor
- **Проект:** Apple HomeKit accessory
- **Файлы:** \`Проекты/Apple HomeKit accessory/home_assistant/config/.storage/lovelace.lovelace\`, \`Проекты/Apple HomeKit accessory/home_assistant/config/.storage/homekit_controller-entity-map\`, \`Проекты/Apple HomeKit accessory/home_assistant/config/configuration.yaml\`
- **Снимок:** `.cursor/backups/20261007T143018/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261007T143018`


### 2026-10-07 14:29 — README: аудио

- **Агент:** cursor
- **Проект:** Hikvision
- **Файлы:** \`Платы и модули/Hikvision_DS-2CD2122FWD-IS/README.md\`
- **Снимок:** `.cursor/backups/20261007T142934/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261007T142934`


### 2026-10-07 14:27 — Hikvision: движение+push+HomeKit, доки

- **Агент:** cursor
- **Проект:** Apple HomeKit accessory
- **Файлы:** \`Проекты/Apple HomeKit accessory/home_assistant/CHANGELOG.md\`, \`Платы и модули/Hikvision_DS-2CD2122FWD-IS/README.md\`, \`Проекты/Apple HomeKit accessory/home_assistant/config/packages/hikvision_elektrotsekh.yaml\`
- **Снимок:** `.cursor/backups/20261007T142745/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261007T142745`


### 2026-10-07 14:26 — HA: до снятия exclude_accessory_mode у HASS Bridge

- **Агент:** cursor
- **Проект:** Apple HomeKit accessory
- **Файлы:** \`Проекты/Apple HomeKit accessory/home_assistant/config/.storage/core.config_entries\`, \`Проекты/Apple HomeKit accessory/home_assistant/config/configuration.yaml\`
- **Снимок:** `.cursor/backups/20261007T142645/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261007T142645`


### 2026-10-07 14:19 — HA: до датчика движения Hikvision и HomeKit

- **Агент:** cursor
- **Проект:** Apple HomeKit accessory
- **Файлы:** \`Проекты/Apple HomeKit accessory/home_assistant/config/configuration.yaml\`, \`Проекты/Apple HomeKit accessory/home_assistant/config/.storage/core.entity_registry\`, \`Проекты/Apple HomeKit accessory/home_assistant/config/.storage/core.config_entries\`
- **Снимок:** `.cursor/backups/20261007T141919/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261007T141919`


### 2026-10-07 14:16 — HA Pi5: камера Hikvision camera.elektrotsekh + stream

- **Агент:** cursor
- **Проект:** Apple HomeKit accessory
- **Файлы:** \`Проекты/Apple HomeKit accessory/home_assistant/config/configuration.yaml\`, \`Проекты/Apple HomeKit accessory/home_assistant/CHANGELOG.md\`, \`Платы и модули/Hikvision_DS-2CD2122FWD-IS/README.md\`
- **Снимок:** `.cursor/backups/20261007T141613/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261007T141613`


### 2026-10-07 14:14 — HA: до добавления камеры Hikvision

- **Агент:** cursor
- **Проект:** Apple HomeKit accessory
- **Файлы:** \`Проекты/Apple HomeKit accessory/home_assistant/config/.storage/lovelace.lovelace\`, \`Проекты/Apple HomeKit accessory/home_assistant/config/.storage/core.entity_registry\`, \`Проекты/Apple HomeKit accessory/home_assistant/config/.storage/core.config_entries\`
- **Снимок:** `.cursor/backups/20261007T141453/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261007T141453`


### 2026-10-07 14:12 — README: пароль, NTP/MSK

- **Агент:** cursor
- **Проект:** Hikvision_DS-2CD2122FWD-IS
- **Файлы:** \`Платы и модули/Hikvision_DS-2CD2122FWD-IS/README.md\`
- **Снимок:** `.cursor/backups/20261007T141229/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261007T141229`


### 2026-10-07 14:11 — Перепрошивка 5.5.82_190909 через TFTP, README, скрипты

- **Агент:** cursor
- **Проект:** Hikvision_DS-2CD2122FWD-IS
- **Файлы:** \`Платы и модули/Hikvision_DS-2CD2122FWD-IS/README.md\`, \`Платы и модули/Hikvision_DS-2CD2122FWD-IS/scripts/hikvision_tftpd.py\`, \`Платы и модули/Hikvision_DS-2CD2122FWD-IS/scripts/uboot_catch.py\`
- **Снимок:** `.cursor/backups/20261007T141120/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261007T141120`


### 2026-10-07 13:34 — README: раздел Доступ

- **Агент:** cursor
- **Проект:** Hikvision_DS-2CD2122FWD-IS
- **Файлы:** \`Платы и модули/Hikvision_DS-2CD2122FWD-IS/README.md\`
- **Снимок:** `.cursor/backups/20261007T133435/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261007T133435`


### 2026-10-07 13:33 — IP камеры 10.1.30.64

- **Агент:** cursor
- **Проект:** Hikvision_DS-2CD2122FWD-IS
- **Файлы:** \`Платы и модули/Hikvision_DS-2CD2122FWD-IS/README.md\`
- **Снимок:** `.cursor/backups/20261007T133339/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261007T133339`


### 2026-10-07 13:31 — UART-проверка камеры, README

- **Агент:** cursor
- **Проект:** Hikvision_DS-2CD2122FWD-IS
- **Файлы:** \`Платы и модули/Hikvision_DS-2CD2122FWD-IS/README.md\`
- **Снимок:** `.cursor/backups/20261007T133143/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261007T133143`


### 2026-10-07 08:15 — JK PDF: QR на jkcfg в Google Drive

- **Агент:** cursor
- **Проект:** Платы и модули
- **Файлы:** \`Платы и модули/BMS/JK_B2A20S20P/scripts\`, \`Платы и модули/BMS/JK_B2A20S20P/generated\`, \`Платы и модули/BMS/JK_B2A20S20P/notes/configs/ELTAVR_48V230Ah_16S_template\`, \`Платы и модули/BMS/JK_B2A20S20P/README.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20261007T081548/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261007T081548`


### 2026-10-07 08:06 — JK B2A20S20P: PDF шаблона настроек

- **Агент:** cursor
- **Проект:** Платы и модули
- **Файлы:** \`Платы и модули/BMS/JK_B2A20S20P/scripts\`, \`Платы и модули/BMS/JK_B2A20S20P/generated\`, \`Платы и модули/BMS/JK_B2A20S20P/README.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20261007T080625/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261007T080625`


### 2026-10-06 16:57 — PWA без стилей при обрыве: sw v75 network-first для страницы/style.css, шрифты Google неблокирующие

- **Агент:** cursor
- **Проект:** Cursor Agent
- **Файлы:** \`Проекты/Cursor Agent/pwa/sw.js\`, \`Проекты/Cursor Agent/pwa/index.html\`, \`Проекты/Cursor Agent/pwa/app.js\`
- **Снимок:** `.cursor/backups/20261006T165728/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261006T165728`


### 2026-10-06 14:10 — Тарифы: текущий тариф + мини-график истории на карточках, data/tariffs.json, /api/tariffs

- **Агент:** cursor
- **Проект:** komunalka
- **Файлы:** \`Проекты/komunalka/server.js\`, \`Проекты/komunalka/tariffs.js\`, \`Проекты/komunalka/app.js\`, \`Проекты/komunalka/index.html\`, \`Проекты/komunalka/styles.css\`, \`Проекты/komunalka/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20261006T141043/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261006T141043`


### 2026-10-06 13:59 — Тарифы: текущий + история + график (до правок)

- **Агент:** cursor
- **Проект:** komunalka
- **Файлы:** \`Проекты/komunalka/server.js\`, \`Проекты/komunalka/app.js\`, \`Проекты/komunalka/styles.css\`, \`Проекты/komunalka/index.html\`
- **Снимок:** `.cursor/backups/20261006T135925/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261006T135925`


### 2026-10-06 10:29 — K8-K16 освобождены

- **Агент:** cursor
- **Проект:** M350_CNC_Controller
- **Файлы:** \`Платы и модули/M350_CNC_Controller/MACHINE.md\`
- **Снимок:** `.cursor/backups/20261006T102919/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261006T102919`


### 2026-10-06 10:24 — M3K LED: карта #1951-1956 = индикаторы M350; K14 сканер

- **Агент:** cursor
- **Проект:** M350_CNC_Controller
- **Файлы:** \`Платы и модули/M350_CNC_Controller/MACHINE.md\`, \`Платы и модули/M350_CNC_Controller/generated/m3k_led_scan\`
- **Снимок:** `.cursor/backups/20261006T102408/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261006T102408`


### 2026-10-06 10:18 — M3K = K8-K16, заметка о синхронизации LED с выходом

- **Агент:** cursor
- **Проект:** M350_CNC_Controller
- **Файлы:** \`Платы и модули/M350_CNC_Controller/MACHINE.md\`
- **Снимок:** `.cursor/backups/20261006T101846/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261006T101846`


### 2026-10-06 10:16 — K8-K16: только LED #1951-#1959

- **Агент:** cursor
- **Проект:** M350_CNC_Controller
- **Файлы:** \`Платы и модули/M350_CNC_Controller/MACHINE.md\`, \`Платы и модули/M350_CNC_Controller/generated/k8k16_led\`
- **Снимок:** `.cursor/backups/20261006T101619/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261006T101619`


### 2026-10-06 10:11 — K3-K7: только LED #1946-#1950, пар. 212-216=0

- **Агент:** cursor
- **Проект:** M350_CNC_Controller
- **Файлы:** \`Платы и модули/M350_CNC_Controller/MACHINE.md\`, \`Платы и модули/M350_CNC_Controller/generated/k3k7_led\`
- **Снимок:** `.cursor/backups/20261006T101149/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261006T101149`


### 2026-10-05 16:33 — DM856: раздел ProTuner/RS232

- **Агент:** cursor
- **Проект:** Leadshine_DM856
- **Файлы:** \`Платы и модули/Leadshine_DM856/TECH_SUMMARY.md\`
- **Снимок:** `.cursor/backups/20261005T163316/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261005T163316`


### 2026-10-05 16:27 — K1 = вкл/выкл OUT20 (СОЖ) + LED #1944

- **Агент:** cursor
- **Проект:** M350_CNC_Controller
- **Файлы:** \`Платы и модули/M350_CNC_Controller/MACHINE.md\`, \`Платы и модули/M350_CNC_Controller/generated/k1_toggle/SYSDISK/key-1.nc\`
- **Снимок:** `.cursor/backups/20261005T162718/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261005T162718`


### 2026-10-05 16:26 — K2 = вкл/выкл OUT19 (обдув датчика длины) + LED #1945

- **Агент:** cursor
- **Проект:** M350_CNC_Controller
- **Файлы:** \`Платы и модули/M350_CNC_Controller/MACHINE.md\`, \`Платы и модули/M350_CNC_Controller/generated/k2_toggle/SYSDISK/key-2.nc\`
- **Снимок:** `.cursor/backups/20261005T162632/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261005T162632`


### 2026-10-05 16:25 — K2 = вкл/выкл OUT20 (СОЖ+обдув) + светодиод #1945

- **Агент:** cursor
- **Проект:** M350_CNC_Controller
- **Файлы:** \`Платы и модули/M350_CNC_Controller/MACHINE.md\`, \`Платы и модули/M350_CNC_Controller/generated/k2_toggle/SYSDISK/key-2.nc\`
- **Снимок:** `.cursor/backups/20261005T162537/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261005T162537`


### 2026-10-05 16:22 — M350 выходы: #789=19 (обдув замера), #730=20 (СОЖ M8)

- **Агент:** cursor
- **Проект:** M350_CNC_Controller
- **Файлы:** \`Платы и модули/M350_CNC_Controller/MACHINE.md\`, \`Платы и модули/M350_CNC_Controller/generated/outputs_fix/SYSDISK/setting\`
- **Снимок:** `.cursor/backups/20261005T162221/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261005T162221`


### 2026-10-05 16:19 — SPINDLE: ACM/VS0/COM/FOR; OUT20 — реле вместе с M3

- **Агент:** cursor
- **Проект:** M350_CNC_Controller
- **Файлы:** \`Платы и модули/M350_CNC_Controller/MACHINE.md\`
- **Снимок:** `.cursor/backups/20261005T161910/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261005T161910`


### 2026-10-05 16:15 — Карта выходов M350 по фото: подключены только OUT19/OUT20, OUT18 пуст

- **Агент:** cursor
- **Проект:** M350_CNC_Controller
- **Файлы:** \`Платы и модули/M350_CNC_Controller/MACHINE.md\`
- **Снимок:** `.cursor/backups/20261005T161555/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261005T161555`


### 2026-10-05 16:04 — MACHINE.md: клапаны OUT18/OUT19, M50-M91, M7 не работает

- **Агент:** cursor
- **Проект:** M350_CNC_Controller
- **Файлы:** \`Платы и модули/M350_CNC_Controller/MACHINE.md\`
- **Снимок:** `.cursor/backups/20261005T160417/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261005T160417`


### 2026-10-05 15:28 — MACHINE.md: полная карта IO, кнопки HOME/START/PAUSE

- **Агент:** cursor
- **Проект:** M350_CNC_Controller
- **Файлы:** \`Платы и модули/M350_CNC_Controller/MACHINE.md\`
- **Снимок:** `.cursor/backups/20261005T152801/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261005T152801`


### 2026-10-05 12:44 — MACHINE.md: часы контроллера

- **Агент:** cursor
- **Проект:** M350_CNC_Controller
- **Файлы:** \`Платы и модули/M350_CNC_Controller/MACHINE.md\`
- **Снимок:** `.cursor/backups/20261005T124423/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261005T124423`


### 2026-10-05 12:29 — ускорение G00 300, Z 1500/800

- **Агент:** cursor
- **Проект:** M350_CNC_Controller
- **Файлы:** \`Платы и модули/M350_CNC_Controller/generated/accel_fix/SYSDISK/setting\`, \`Платы и модули/M350_CNC_Controller/MACHINE.md\`, \`Платы и модули/M350_CNC_Controller/README.md\`, \`Платы и модули/M350_CNC_Controller/notes/O502_SLOW_TRAVEL_FIX_20261005.md\`
- **Снимок:** `.cursor/backups/20261005T122903/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261005T122903`


### 2026-10-05 12:22 — двигатели X/Y ШДГ-57 4.4A, рекомендация SW3 ON

- **Агент:** cursor
- **Проект:** M350_CNC_Controller
- **Файлы:** \`Платы и модули/M350_CNC_Controller/MACHINE.md\`, \`Платы и модули/Leadshine_DM856/TECH_SUMMARY.md\`
- **Снимок:** `.cursor/backups/20261005T122229/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261005T122229`


### 2026-10-05 12:17 — двигатели X/Y/Z в MACHINE.md

- **Агент:** cursor
- **Проект:** M350_CNC_Controller
- **Файлы:** \`Платы и модули/M350_CNC_Controller/MACHINE.md\`, \`Платы и модули/M350_CNC_Controller/README.md\`, \`Платы и модули/Leadshine_DM856/TECH_SUMMARY.md\`, \`Платы и модули/M350_CNC_Controller/pic/motor_xy_label.png\`, \`Платы и модули/M350_CNC_Controller/pic/motor_z_pl57h110.png\`
- **Снимок:** `.cursor/backups/20261005T121754/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261005T121754`


### 2026-10-05 12:12 — Leadshine DM856: папка модуля, DIP расшифровка, MACHINE.md

- **Агент:** cursor
- **Проект:** M350_CNC_Controller
- **Файлы:** \`Платы и модули/Leadshine_DM856\`, \`Платы и модули/M350_CNC_Controller/MACHINE.md\`, \`.cursor/rules/module-docs-priority.mdc\`
- **Снимок:** `.cursor/backups/20261005T121242/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261005T121242`


### 2026-10-05 12:08 — O9053 G00 без F/ABC, G00+XY 3000

- **Агент:** cursor
- **Проект:** M350_CNC_Controller
- **Файлы:** \`Платы и модули/M350_CNC_Controller/generated/rapid_fix/SYSDISK/slib-g.nc\`, \`Платы и модули/M350_CNC_Controller/generated/rapid_fix/SYSDISK/setting\`, \`Платы и модули/M350_CNC_Controller/MACHINE.md\`, \`Платы и модули/M350_CNC_Controller/README.md\`, \`Платы и модули/M350_CNC_Controller/notes/O502_SLOW_TRAVEL_FIX_20261005.md\`
- **Снимок:** `.cursor/backups/20261005T120816/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261005T120816`


### 2026-10-05 11:55 — slib-g O502 та же длина (фикс хоуминга Y)

- **Агент:** cursor
- **Проект:** M350_CNC_Controller
- **Файлы:** \`Платы и модули/M350_CNC_Controller/generated/o502_fix/SYSDISK/slib-g.nc\`, \`Платы и модули/M350_CNC_Controller/notes/O502_SLOW_TRAVEL_FIX_20261005.md\`
- **Снимок:** `.cursor/backups/20261005T115510/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261005T115510`


### 2026-10-05 11:48 — O502: переезд к датчику без A/B/C (медленно из дальнего угла)

- **Агент:** cursor
- **Проект:** M350_CNC_Controller
- **Файлы:** \`Платы и модули/M350_CNC_Controller/notes/O502_SLOW_TRAVEL_FIX_20261005.md\`, \`Платы и модули/M350_CNC_Controller/README.md\`, \`Платы и модули/M350_CNC_Controller/generated/o502_fix/SYSDISK/slib-g.nc\`
- **Снимок:** `.cursor/backups/20261005T114834/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261005T114834`


### 2026-10-05 11:20 — CAM: защита шаг Z=0, наклонное врезание cam31-33, новые картинки cam10-39

- **Агент:** cursor
- **Проект:** M350_CNC_Controller
- **Файлы:** \`Платы и модули/M350_CNC_Controller/scripts/m350-cam-pics.py\`, \`Платы и модули/M350_CNC_Controller/scripts/m350-cam-fix.py\`, \`Платы и модули/M350_CNC_Controller/scripts/m350-cam-sim.py\`, \`Платы и модули/M350_CNC_Controller/generated/cam_fix\`, \`Платы и модули/M350_CNC_Controller/generated/cam_pics\`, \`Платы и модули/M350_CNC_Controller/notes/CAM_REVIEW_20261005.md\`, \`Платы и модули/M350_CNC_Controller/notes/CAM10-19_NEW_20261005.md\`, \`Платы и модули/M350_CNC_Controller/README.md\`, \`Платы и модули/M350_CNC_Controller/pic/cam_menu_pictures.png\`
- **Снимок:** `.cursor/backups/20261005T112007/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261005T112007`


### 2026-10-05 11:03 — Ревизия CAM: исправлены cam20-27,32,33, симулятор --fix

- **Агент:** cursor
- **Проект:** M350_CNC_Controller
- **Файлы:** \`Платы и модули/M350_CNC_Controller/scripts/m350-cam-fix.py\`, \`Платы и модули/M350_CNC_Controller/scripts/m350-cam-sim.py\`, \`Платы и модули/M350_CNC_Controller/generated/cam_fix\`, \`Платы и модули/M350_CNC_Controller/notes/CAM_REVIEW_20261005.md\`, \`Платы и модули/M350_CNC_Controller/README.md\`
- **Снимок:** `.cursor/backups/20261005T110318/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261005T110318`


### 2026-10-05 10:48 — cam10-19 заменены улучшенными макросами щупа; генератор, симулятор, заметка

- **Агент:** cursor
- **Проект:** M350_CNC_Controller
- **Файлы:** \`Платы и модули/M350_CNC_Controller/scripts/m350-cam10-19.py\`, \`Платы и модули/M350_CNC_Controller/scripts/m350-cam-sim.py\`, \`Платы и модули/M350_CNC_Controller/notes/CAM10-19_NEW_20261005.md\`, \`Платы и модули/M350_CNC_Controller/notes/CAM_ADDONS_20261005.md\`, \`Платы и модули/M350_CNC_Controller/README.md\`
- **Снимок:** `.cursor/backups/20261005T104813/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261005T104813`


### 2026-10-05 10:19 — m350-proc.sh, ОЗУ/CPU в TECH_SUMMARY

- **Агент:** cursor
- **Проект:** M350_CNC_Controller
- **Файлы:** \`Платы и модули/M350_CNC_Controller/scripts/m350-proc.sh\`, \`Платы и модули/M350_CNC_Controller/TECH_SUMMARY.md\`, \`Платы и модули/M350_CNC_Controller/README.md\`
- **Снимок:** `.cursor/backups/20261005T101904/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261005T101904`


### 2026-10-05 10:01 — паспорт станка MACHINE.md, фото, cam38 обдув=1

- **Агент:** cursor
- **Проект:** M350_CNC_Controller
- **Файлы:** \`Платы и модули/M350_CNC_Controller/MACHINE.md\`, \`Платы и модули/M350_CNC_Controller/README.md\`, \`Платы и модули/M350_CNC_Controller/pic\`, \`Платы и модули/M350_CNC_Controller/notes/CAM_ADDONS_20261005.md\`, \`Платы и модули/M350_CNC_Controller/scripts/m350-cam-addons.py\`, \`Платы и модули/M350_CNC_Controller/generated/cam_addons\`
- **Снимок:** `.cursor/backups/20261005T100148/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261005T100148`


### 2026-10-05 09:58 — #141=3000 восстановлен; cam38/39 щуп+датчик длины

- **Агент:** cursor
- **Проект:** M350_CNC_Controller
- **Файлы:** \`Платы и модули/M350_CNC_Controller/scripts\`, \`Платы и модули/M350_CNC_Controller/notes/CAM_ADDONS_20261005.md\`, \`Платы и модули/M350_CNC_Controller/notes/FIRMWARE_UPDATE_20261005.md\`, \`Платы и модули/M350_CNC_Controller/README.md\`, \`Платы и модули/M350_CNC_Controller/generated\`
- **Снимок:** `.cursor/backups/20261005T095844/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261005T095844`


### 2026-10-05 09:47 — cam36 резьбофрезерование, cam37 выравнивание стола

- **Агент:** cursor
- **Проект:** M350_CNC_Controller
- **Файлы:** \`Платы и модули/M350_CNC_Controller/scripts/m350-cam-addons.py\`, \`Платы и модули/M350_CNC_Controller/notes/CAM_ADDONS_20261005.md\`, \`Платы и модули/M350_CNC_Controller/README.md\`, \`Платы и модули/M350_CNC_Controller/generated/cam_addons\`
- **Снимок:** `.cursor/backups/20261005T094700/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261005T094700`


### 2026-10-05 09:31 — Доп. CAM-макросы cam20-35 из FB-группы (Savelev/Al Tie), старые cam10-19 сохранены

- **Агент:** cursor
- **Проект:** M350_CNC_Controller
- **Файлы:** \`Платы и модули/M350_CNC_Controller/README.md\`, \`Платы и модули/M350_CNC_Controller/notes/CAM_ADDONS_20261005.md\`, \`Платы и модули/M350_CNC_Controller/notes/FACEBOOK_GROUP_USEFUL.md\`, \`Платы и модули/M350_CNC_Controller/scripts/m350-cam-addons.py\`
- **Снимок:** `.cursor/backups/20261005T093110/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261005T093110`


### 2026-10-01 11:32 — ANT «Ячейки»: max красный, min синий

- **Агент:** cursor
- **Проект:** Apple HomeKit accessory
- **Файлы:** \`Проекты/Apple HomeKit accessory/home_assistant/config/dashboards/ant-bms-24c.yaml\`
- **Снимок:** `.cursor/backups/20261001T113234/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261001T113234`


### 2026-10-01 11:29 — card-mod + строка разброса ячеек в «Сейчас»

- **Агент:** cursor
- **Проект:** Apple HomeKit accessory
- **Файлы:** \`Проекты/Apple HomeKit accessory/home_assistant/config/configuration.yaml\`, \`Проекты/Apple HomeKit accessory/home_assistant/config/dashboards/ant-bms-24c.yaml\`
- **Снимок:** `.cursor/backups/20261001T112911/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261001T112911`


### 2026-10-01 11:26 — ANT24C: display_precision напряжений (1 знак пакет, 3 ячейки)

- **Агент:** cursor
- **Проект:** Apple HomeKit accessory
- **Файлы:** \`Проекты/Apple HomeKit accessory/home_assistant/config/.storage/core.entity_registry\`, \`Проекты/Apple HomeKit accessory/home_assistant/config/dashboards/ant-bms-24c.yaml\`
- **Снимок:** `.cursor/backups/20261001T112655/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261001T112655`


### 2026-10-01 10:53 — JK B2A20S20P: готовый jkcfg ЭЛЬТАВР 230Ah + make_jkcfg.py

- **Агент:** cursor
- **Проект:** Платы и модули
- **Файлы:** \`Платы и модули/BMS/JK_B2A20S20P/scripts/make_jkcfg.py\`, \`Платы и модули/BMS/JK_B2A20S20P/notes/configs/ELTAVR_48V230Ah_16S_template\`, \`Платы и модули/BMS/JK_B2A20S20P/README.md\`, \`Платы и модули/Солнечные_инверторы/Deye_SUN-6.6K-OG03LP1-EU-AM2/scripts/generate_battery_template_pdf.py\`, \`Платы и модули/Солнечные_инверторы/Deye_SUN-6.6K-OG03LP1-EU-AM2/generated\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20261001T105338/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261001T105338`


### 2026-10-01 10:31 — Deye 6.6K: шаблон настроек АКБ ЭЛЬТАВР 230Ah (PDF+генератор)

- **Агент:** cursor
- **Проект:** Платы и модули
- **Файлы:** \`Платы и модули/Солнечные_инверторы/Deye_SUN-6.6K-OG03LP1-EU-AM2/scripts/generate_battery_template_pdf.py\`, \`Платы и модули/Солнечные_инверторы/Deye_SUN-6.6K-OG03LP1-EU-AM2/generated\`, \`Платы и модули/Солнечные_инверторы/Deye_SUN-6.6K-OG03LP1-EU-AM2/TECH_SUMMARY.md\`, \`Платы и модули/Солнечные_инверторы/Deye_SUN-6.6K-OG03LP1-EU-AM2/notes/diag_2026-10-01_АКБ_SOC/README.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20261001T103132/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261001T103132`


### 2026-10-01 09:53 — Deye 6.6K + JK B2A20S20P: диагностика SOC, decode_jkcfg.py

- **Агент:** cursor
- **Проект:** Платы и модули
- **Файлы:** \`Платы и модули/Солнечные_инверторы/Deye_SUN-6.6K-OG03LP1-EU-AM2/notes/diag_2026-10-01_АКБ_SOC\`, \`Платы и модули/Солнечные_инверторы/Deye_SUN-6.6K-OG03LP1-EU-AM2/notes/README.md\`, \`Платы и модули/BMS/JK_B2A20S20P/scripts/decode_jkcfg.py\`, \`Платы и модули/BMS/JK_B2A20S20P/notes/configs\`, \`Платы и модули/BMS/JK_B2A20S20P/README.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20261001T095359/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20261001T095359`


### 2026-09-30 14:16 — Жилсервис: обороты/последняя оплата — CHANGELOG

- **Агент:** cursor
- **Проект:** komunalka
- **Файлы:** \`Проекты/komunalka/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260930T141617/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260930T141617`


### 2026-09-30 14:12 — Жилсервис: cookie jar, обороты, последняя оплата, retry

- **Агент:** cursor
- **Проект:** komunalka
- **Файлы:** \`Проекты/komunalka/server.js\`, \`Проекты/komunalka/app.js\`
- **Снимок:** `.cursor/backups/20260930T141232/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260930T141232`


### 2026-09-30 14:08 — Крымэнерго: история оплат через меню + ожидания, CHANGELOG

- **Агент:** cursor
- **Проект:** komunalka
- **Файлы:** \`Проекты/komunalka/CHANGELOG.md\`, \`Проекты/Cursor Agent/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260930T140853/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260930T140853`


### 2026-09-30 13:30 — Крымэнерго: таймаут прокси Сайты 60с→300с; дата ISO→ДД.ММ.ГГГГ

- **Агент:** cursor
- **Проект:** komunalka
- **Файлы:** \`Проекты/komunalka/server.js\`, \`Проекты/Cursor Agent/api/sites_proxy.py\`
- **Снимок:** `.cursor/backups/20260930T133002/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260930T133002`


### 2026-09-30 12:36 — README-карты «что где лежит» для ANT и обеих JK; правило §5.1

- **Агент:** cursor
- **Проект:** bms
- **Файлы:** \`Платы и модули/BMS/ANT_BMS_16ZNJ6-16S-130A/README.md\`, \`Платы и модули/BMS/JK_PB1A16S10P/README.md\`, \`Платы и модули/BMS/JK_B2A20S20P/README.md\`, \`.cursor/rules/module-docs-priority.mdc\`
- **Снимок:** `.cursor/backups/20260930T123640/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260930T123640`


### 2026-09-30 12:32 — ANT BMS 16ZNJ6 + общая папка Платы и модули/BMS, перенос JK, пути обновлены

- **Агент:** cursor
- **Проект:** bms
- **Файлы:** \`Платы и модули/BMS/README.md\`, \`Платы и модули/BMS/ANT_BMS_16ZNJ6-16S-130A/PINOUT.md\`, \`Платы и модули/BMS/ANT_BMS_16ZNJ6-16S-130A/TECH_SUMMARY.md\`, \`Платы и модули/BMS/ANT_BMS_16ZNJ6-16S-130A/notes/INSTANCE.md\`, \`Платы и модули/BMS/ANT_BMS_16ZNJ6-16S-130A/download_report.json\`, \`.cursor/rules/module-docs-priority.mdc\`, \`.cursor/rules/separate-folder-per-topic.mdc\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260930T123226/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260930T123226`


### 2026-09-30 12:31 — перед переносом BMS в Платы и модули/BMS

- **Агент:** cursor
- **Проект:** bms
- **Файлы:** \`.cursor/rules/module-docs-priority.mdc\`, \`.cursor/rules/separate-folder-per-topic.mdc\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260930T123100/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260930T123100`


### 2026-09-30 12:21 — ESPHome подогрев АКБ: firmware/esphome_heater (yaml, build.sh, README), ссылки в HEATING/INSTANCE/PINOUT

- **Агент:** cursor
- **Проект:** JK_B2A20S20P
- **Файлы:** \`Платы и модули/JK_B2A20S20P/firmware/esphome_heater\`, \`Платы и модули/JK_B2A20S20P/notes/HEATING.md\`, \`Платы и модули/JK_B2A20S20P/notes/INSTANCE.md\`, \`Платы и модули/JK_B2A20S20P/PINOUT.md\`
- **Снимок:** `.cursor/backups/20260930T122101/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260930T122101`


### 2026-09-30 12:02 — Подогрев АКБ: notes/HEATING.md + схема, ссылки в PINOUT B2A и PB

- **Агент:** cursor
- **Проект:** JK_B2A20S20P
- **Файлы:** \`Платы и модули/JK_B2A20S20P/notes/HEATING.md\`, \`Платы и модули/JK_B2A20S20P/pic/heating_wiring_B-series_JK_guide_p3.png\`, \`Платы и модули/JK_B2A20S20P/PINOUT.md\`, \`Платы и модули/JK_PB1A16S10P/PINOUT.md\`
- **Снимок:** `.cursor/backups/20260930T120223/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260930T120223`


### 2026-09-30 12:00 — PINOUT под ревизию V19 по фото торца (P8 报警 для реле), мануал V19.1.1; PB: номинал DRY 30В/1А

- **Агент:** cursor
- **Проект:** JK_B2A20S20P
- **Файлы:** \`Платы и модули/JK_B2A20S20P/PINOUT.md\`, \`Платы и модули/JK_B2A20S20P/TECH_SUMMARY.md\`, \`Платы и модули/JK_B2A20S20P/notes/INSTANCE.md\`, \`Платы и модули/JK_B2A20S20P/download_report.json\`, \`Платы и модули/JK_PB1A16S10P/PINOUT.md\`
- **Снимок:** `.cursor/backups/20260930T120033/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260930T120033`


### 2026-09-30 11:49 — esphome-jk-bms @6a59290 в extracted/, памятка notes/ESPHOME_JK_BMS.md, ссылка из JK_PB1A16S10P

- **Агент:** cursor
- **Проект:** JK_B2A20S20P
- **Файлы:** \`Платы и модули/JK_B2A20S20P/notes/ESPHOME_JK_BMS.md\`, \`Платы и модули/JK_B2A20S20P/download_report.json\`, \`Платы и модули/JK_PB1A16S10P/notes/FIRMWARE_AND_PROTOCOLS.md\`
- **Снимок:** `.cursor/backups/20260930T114913/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260930T114913`


### 2026-09-30 11:48 — Перед удалением дублей downloads/protocols и zip esphome-jk-bms (оставлен extracted/)

- **Агент:** cursor
- **Проект:** JK_B2A20S20P
- **Файлы:** \`Платы и модули/JK_B2A20S20P/downloads/protocols\`, \`Платы и модули/JK_B2A20S20P/PINOUT.md\`, \`Платы и модули/JK_B2A20S20P/TECH_SUMMARY.md\`, \`Платы и модули/JK_B2A20S20P/download_report.json\`
- **Снимок:** `.cursor/backups/20260930T114842/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260930T114842`


### 2026-09-30 11:42 — Новая папка модуля JK-B2A20S20P + строка в module-docs-priority.mdc

- **Агент:** cursor
- **Проект:** Платы и модули/JK_B2A20S20P
- **Файлы:** \`Платы и модули/JK_B2A20S20P\`, \`.cursor/rules/module-docs-priority.mdc\`
- **Снимок:** `.cursor/backups/20260930T114246/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260930T114246`


### 2026-09-30 11:18 — GEM S3: команда cores

- **Агент:** cursor
- **Проект:** gem-bmc-esp32s3
- **Файлы:** \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32s3_rs485can/src/main.cpp\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32s3_rs485can/README.md\`
- **Снимок:** `.cursor/backups/20260930T111832/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260930T111832`


### 2026-09-30 11:03 — GEM S3 v0.2.1 captive portal + wifi log

- **Агент:** cursor
- **Проект:** gem-bmc-esp32s3
- **Файлы:** \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32s3_rs485can/src/web_ui.cpp\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32s3_rs485can/platformio.ini\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32s3_rs485can/README.md\`, \`.cursor/chat.md\`
- **Снимок:** `.cursor/backups/20260930T110337/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260930T110337`


### 2026-09-30 10:55 — GEM S3 v0.2.0 BLE+SoftAP, MIN 0.1.1, README/PINOUT

- **Агент:** cursor
- **Проект:** gem-bmc-esp32s3
- **Файлы:** \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32s3_rs485can/README.md\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32s3_rs485can/PINOUT.md\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32s3_rs485can/platformio.ini\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32s3_rs485can/src\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32s3_rs485can/include\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32s3_rs485can/scripts\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/README.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260930T105548/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260930T105548`


### 2026-09-30 10:21 — GEM BMC эмулятор для ESP32-S3-RS485-CAN v0.1.0

- **Агент:** cursor
- **Проект:** GEM_e6
- **Файлы:** \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32s3_rs485can/platformio.ini\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32s3_rs485can/src/main.cpp\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32s3_rs485can/src/twai_gem.cpp\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32s3_rs485can/src/bmc_can_gen.cpp\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32s3_rs485can/include/hw_pins.h\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32s3_rs485can/include/twai_gem.h\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32s3_rs485can/include/bmc_can_gen.h\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32s3_rs485can/scripts/build.sh\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32s3_rs485can/scripts/flash.sh\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32s3_rs485can/README.md\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32s3_rs485can/PINOUT.md\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/README.md\`, \`Платы и модули/ESP32-S3-RS485-CAN/TECH_SUMMARY.md\`
- **Снимок:** `.cursor/backups/20260930T102119/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260930T102119`


### 2026-09-30 10:14 — Перенос в Платы и модули/ESP32-S3-RS485-CAN, правка путей и .dockerignore

- **Агент:** cursor
- **Проект:** ESP32-S3-RS485-CAN
- **Файлы:** \`Платы и модули/ESP32-S3-RS485-CAN/README.md\`, \`Платы и модули/ESP32-S3-RS485-CAN/CHANGELOG.md\`, \`Платы и модули/ESP32-S3-RS485-CAN/TECH_SUMMARY.md\`, \`Платы и модули/ESP32-S3-RS485-CAN/.dockerignore\`, \`Проекты/README.md\`
- **Снимок:** `.cursor/backups/20260930T101400/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260930T101400`


### 2026-09-30 10:13 — Перед переносом Проекты/ESP32-S3-RS485-CAN → Платы и модули/ESP32-S3-RS485-CAN

- **Агент:** cursor
- **Проект:** ESP32-S3-RS485-CAN
- **Файлы:** \`Проекты/ESP32-S3-RS485-CAN/Dockerfile\`, \`Проекты/ESP32-S3-RS485-CAN/docker-compose.yml\`, \`Проекты/ESP32-S3-RS485-CAN/.dockerignore\`, \`Проекты/ESP32-S3-RS485-CAN/README.md\`, \`Проекты/ESP32-S3-RS485-CAN/CHANGELOG.md\`, \`Проекты/ESP32-S3-RS485-CAN/scripts/pio.sh\`, \`Проекты/ESP32-S3-RS485-CAN/scripts/flash.sh\`, \`Проекты/ESP32-S3-RS485-CAN/scripts/monitor.sh\`, \`Проекты/ESP32-S3-RS485-CAN/scripts/detect.sh\`, \`Проекты/ESP32-S3-RS485-CAN/firmware/board_test/platformio.ini\`, \`Проекты/ESP32-S3-RS485-CAN/firmware/board_test/src/main.cpp\`, \`Проекты/ESP32-S3-RS485-CAN/.cursor/rules/docker-cleanup-after-rebuild.mdc\`, \`Проекты/README.md\`, \`Платы и модули/ESP32-S3-RS485-CAN/TECH_SUMMARY.md\`
- **Снимок:** `.cursor/backups/20260930T101323/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260930T101323`


### 2026-09-30 10:01 — releases: 2 бинаря TJA1050/MCP2515; build.sh; README

- **Агент:** cursor
- **Проект:** gem-bmc-esp32c3
- **Файлы:** \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/releases/gem_bmc_esp32c3_v0.4.0_TJA1050.bin\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/releases/gem_bmc_esp32c3_v0.4.0_MCP2515.bin\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/scripts/build.sh\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/scripts/flash-can-min.sh\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/README.md\`
- **Снимок:** `.cursor/backups/20260930T100152/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260930T100152`


### 2026-09-30 10:01 — снимок releases/ перед чисткой (оставить 2 бинаря)

- **Агент:** cursor
- **Проект:** gem-bmc-esp32c3
- **Файлы:** \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/releases/gem_bmc_can_emu_esp32c3_v0.1.bin\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/releases/gem_bmc_can_emu_esp32c3_v0.2.bin\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/releases/gem_bmc_can_emu_esp32c3_v0.3.1.bin\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/releases/gem_bmc_can_emu_esp32c3_v0.3.2.bin\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/releases/gem_bmc_can_emu_esp32c3_v0.3.3.bin\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/releases/gem_bmc_can_emu_esp32c3_v0.3.4.bin\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/releases/gem_bmc_can_emu_esp32c3_v0.3.5.bin\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/releases/gem_bmc_can_emu_esp32c3_v0.3.6.bin\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/releases/gem_bmc_can_emu_esp32c3_v0.3.7.bin\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/releases/gem_bmc_can_emu_esp32c3_v0.3.bin\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/releases/gem_bmc_can_emu_esp32c3_v0.4.0.bin\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/releases/gem_bmc_can_emu_esp32c3_v0.4.1-bench.bin\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/releases/gem_bmc_can_emu_esp32c3_v0.4.2-bench-swap.bin\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/releases/gem_bmc_can_emu_esp32c3_v0.4.3-bench.bin\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/releases/gem_bmc_can_emu_esp32c3_v0.5.0.bin\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/releases/gem_bmc_can_emu_esp32c3_v0.5.1-echo.bin\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/releases/gem_bmc_can_emu_esp32c3_v0.5.2.bin\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/releases/gem_bmc_can_emu_esp32c3_v0.5.3.bin\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/releases/gem_bmc_can_emu_esp32c3_v0.6.0.bin\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/releases/gem_bmc_can_emu_esp32c3_v0.6.10.bin\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/releases/gem_bmc_can_emu_esp32c3_v0.6.11.bin\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/releases/gem_bmc_can_emu_esp32c3_v0.6.12.bin\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/releases/gem_bmc_can_emu_esp32c3_v0.6.13.bin\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/releases/gem_bmc_can_emu_esp32c3_v0.6.14.bin\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/releases/gem_bmc_can_emu_esp32c3_v0.6.1.bin\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/releases/gem_bmc_can_emu_esp32c3_v0.6.4.bin\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/releases/gem_bmc_can_emu_esp32c3_v0.6.6.bin\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/releases/gem_bmc_can_emu_esp32c3_v0.6.7.bin\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/releases/gem_bmc_can_emu_esp32c3_v0.6.8.bin\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/releases/gem_bmc_can_emu_esp32c3_v0.6.9.bin\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/releases/gem_bmc_can_emu_esp32c3_v0.7.0.bin\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/releases/gem_bmc_can_min_esp32c3_v0.1.0.bin\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/releases/gem_bmc_can_min_esp32c3_v0.2.0.bin\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/releases/gem_bmc_can_min_esp32c3_v0.3.0.bin\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/releases/gem_bmc_can_min_esp32c3_v0.3.1.bin\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/releases/gem_bmc_can_min_esp32c3_v0.3.2.bin\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/releases/gem_bmc_can_min_esp32c3_v0.4.0.bin\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/releases/gem_can_simple_esp32c3_v0.1.bin\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/releases/gem_vp230_diag_esp32c3_v0.1.bin\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/scripts/build.sh\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/scripts/flash-can-min.sh\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/README.md\`
- **Снимок:** `.cursor/backups/20260930T100114/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260930T100114`


### 2026-09-30 10:00 — MIN v0.4.0 / v0.7.0: TWAI+TJA1050, can_gem.h

- **Агент:** cursor
- **Проект:** gem-bmc-esp32c3
- **Файлы:** \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/include/can_gem.h\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/include/twai_gem.h\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/src/twai_gem.cpp\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/src/main.cpp\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/src/main_can_min.cpp\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/platformio.ini\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/PINOUT.md\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/README.md\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/scripts/build.sh\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/scripts/flash-can-min.sh\`
- **Снимок:** `.cursor/backups/20260930T100002/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260930T100002`


### 2026-09-30 09:57 — до перевода на TWAI+TJA1050 (снимок)

- **Агент:** cursor
- **Проект:** gem-bmc-esp32c3
- **Файлы:** \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/src/main.cpp\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/src/main_can_min.cpp\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/platformio.ini\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/README.md\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/PINOUT.md\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/scripts/build.sh\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/scripts/flash.sh\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/scripts/flash-can-min.sh\`
- **Снимок:** `.cursor/backups/20260930T095715/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260930T095715`


### 2026-09-30 09:46 — PINOUT: диагностика перепутанных TX/RX

- **Агент:** cursor
- **Проект:** gem-bmc-h503
- **Файлы:** \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_h503/PINOUT.md\`
- **Снимок:** `.cursor/backups/20260930T094640/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260930T094640`


### 2026-09-30 09:41 — v4.3.0 TJA1050 + fix TX stall

- **Агент:** cursor
- **Проект:** gem-bmc-h503
- **Файлы:** \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_h503/src/main.cpp\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_h503/src/fdcan_gem.cpp\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_h503/include/fdcan_gem.h\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_h503/PINOUT.md\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_h503/README.md\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_h503/scripts/build.sh\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_h503/scripts/flash.sh\`
- **Снимок:** `.cursor/backups/20260930T094117/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260930T094117`


### 2026-09-29 17:45 — Deye Cloud: исправлены параметры станции 62712642

- **Агент:** cursor
- **Проект:** Мирное_Никольская_10
- **Файлы:** \`Проекты/Мирное_Никольская_10/notes/БЛОКНОТ.md\`
- **Снимок:** `.cursor/backups/20260929T174523/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260929T174523`


### 2026-09-29 17:24 — Deye Cloud: станция у заказчика в EMEA 62712642, онлайн

- **Агент:** cursor
- **Проект:** Мирное_Никольская_10
- **Файлы:** \`Проекты/Мирное_Никольская_10/notes/БЛОКНОТ.md\`
- **Снимок:** `.cursor/backups/20260929T172436/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260929T172436`


### 2026-09-29 17:08 — Deye Cloud: перенос на заказчика, логгер офлайн (AMER vs EMEA)

- **Агент:** cursor
- **Проект:** Мирное_Никольская_10
- **Файлы:** \`Проекты/Мирное_Никольская_10/notes/БЛОКНОТ.md\`
- **Снимок:** `.cursor/backups/20260929T170845/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260929T170845`


### 2026-09-29 16:38 — Deye Cloud онлайн, настройки прочитаны

- **Агент:** cursor
- **Проект:** Мирное_Никольская_10
- **Файлы:** \`Проекты/Мирное_Никольская_10/notes/БЛОКНОТ.md\`
- **Снимок:** `.cursor/backups/20260929T163835/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260929T163835`


### 2026-09-29 16:19 — блокнот: Solarman отклонён, статус Deye Cloud

- **Агент:** cursor
- **Проект:** Мирное_Никольская_10
- **Файлы:** \`Проекты/Мирное_Никольская_10/notes/БЛОКНОТ.md\`
- **Снимок:** `.cursor/backups/20260929T161904/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260929T161904`


### 2026-09-29 16:17 — DL1000B = Deye Cloud, не Solarman

- **Агент:** cursor
- **Проект:** Мирное_Никольская_10
- **Файлы:** \`Проекты/Мирное_Никольская_10/notes/БЛОКНОТ.md\`, \`Проекты/Мирное_Никольская_10/notes/SOLARMAN_PRO.md\`
- **Снимок:** `.cursor/backups/20260929T161720/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260929T161720`


### 2026-09-29 15:40 — PDF 3× RW-F16 + общий генератор 2x/3x

- **Агент:** cursor
- **Проект:** Deye_RW-F16
- **Файлы:** \`Платы и модули/Солнечные_инверторы/Deye_SUN-20K-SG05LP3-EU-SM2/scripts/generate_rwf16_system_pdf.py\`, \`Платы и модули/Солнечные_инверторы/Deye_RW-F16/generated/Deye_SUN-20K_3xRW-F16_Installation_Setup_RU.pdf\`, \`Платы и модули/Солнечные_инверторы/Deye_RW-F16/TECH_SUMMARY.md\`, \`Платы и модули/Солнечные_инверторы/Deye_RW-F16/PINOUT.md\`, \`Платы и модули/Солнечные_инверторы/Deye_SUN-20K-SG05LP3-EU-SM2/TECH_SUMMARY.md\`, \`Платы и модули/Солнечные_инверторы/README.md\`
- **Снимок:** `.cursor/backups/20260929T154053/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260929T154053`


### 2026-09-29 15:38 — до генератора 2x/3x в одном скрипте

- **Агент:** cursor
- **Проект:** Deye_RW-F16
- **Файлы:** \`Платы и модули/Солнечные_инверторы/Deye_SUN-20K-SG05LP3-EU-SM2/scripts/generate_2x_rwf16_pdf.py\`, \`Платы и модули/Солнечные_инверторы/Deye_RW-F16\`, \`Платы и модули/Солнечные_инверторы/Deye_SUN-20K-SG05LP3-EU-SM2/TECH_SUMMARY.md\`
- **Снимок:** `.cursor/backups/20260929T153806/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260929T153806`


### 2026-09-29 08:08 — удалён мануал 3x RW-F16 (2 PDF + 2 генератора), хелперы перенесены в generate_2x, доки обновлены

- **Агент:** cursor
- **Проект:** Deye_RW-F16
- **Файлы:** \`Платы и модули/Солнечные_инверторы/Deye_SUN-20K-SG05LP3-EU-SM2\`, \`Платы и модули/Солнечные_инверторы/Deye_RW-F16\`, \`Платы и модули/Солнечные_инверторы/README.md\`
- **Снимок:** `.cursor/backups/20260929T080813/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260929T080813`


### 2026-09-29 08:07 — до удаления мануала 3x RW-F16

- **Агент:** cursor
- **Проект:** Deye_RW-F16
- **Файлы:** \`Платы и модули/Солнечные_инверторы/Deye_SUN-20K-SG05LP3-EU-SM2/scripts/generate_2x_rwf16_pdf.py\`, \`Платы и модули/Солнечные_инверторы/Deye_SUN-20K-SG05LP3-EU-SM2/scripts/generate_3x_rwf16_pdf.py\`, \`Платы и модули/Солнечные_инверторы/Deye_SUN-20K-SG05LP3-EU-SM2/scripts/generate_menu_settings_3x_pdf.py\`, \`Платы и модули/Солнечные_инверторы/Deye_SUN-20K-SG05LP3-EU-SM2/generated\`, \`Платы и модули/Солнечные_инверторы/Deye_SUN-20K-SG05LP3-EU-SM2/TECH_SUMMARY.md\`, \`Платы и модули/Солнечные_инверторы/Deye_RW-F16/PINOUT.md\`, \`Платы и модули/Солнечные_инверторы/Deye_RW-F16/TECH_SUMMARY.md\`, \`Платы и модули/Солнечные_инверторы/README.md\`
- **Снимок:** `.cursor/backups/20260929T080748/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260929T080748`


### 2026-09-29 08:07 — 2x RW-F16: один PDF (установка+схема+меню); удалены Menu_Settings 2x, общий RW-F16 PDF, Full_System_Guide 2x и их генераторы

- **Агент:** cursor
- **Проект:** Deye_RW-F16
- **Файлы:** \`Платы и модули/Солнечные_инверторы/Deye_SUN-20K-SG05LP3-EU-SM2/scripts\`, \`Платы и модули/Солнечные_инверторы/Deye_SUN-20K-SG05LP3-EU-SM2/generated\`, \`Платы и модули/Солнечные_инверторы/Deye_RW-F16\`, \`Платы и модули/Солнечные_инверторы/README.md\`
- **Снимок:** `.cursor/backups/20260929T080726/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260929T080726`


### 2026-09-29 08:06 — до объединения 2x в один PDF

- **Агент:** cursor
- **Проект:** Deye_RW-F16
- **Файлы:** \`Платы и модули/Солнечные_инверторы/Deye_SUN-20K-SG05LP3-EU-SM2/scripts/generate_menu_settings_2x_pdf.py\`, \`Платы и модули/Солнечные_инверторы/Deye_SUN-20K-SG05LP3-EU-SM2/scripts/generate_pdfs.py\`, \`Платы и модули/Солнечные_инверторы/Deye_SUN-20K-SG05LP3-EU-SM2/scripts/generate_2x_rwf16_pdf.py\`, \`Платы и модули/Солнечные_инверторы/Deye_RW-F16\`
- **Снимок:** `.cursor/backups/20260929T080609/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260929T080609`


### 2026-09-29 08:04 — блок ОБЯЗАТЕЛЬНО связь BMS (PCS→инвертор, OUT→IN) в 2x PDF, TECH_SUMMARY, PINOUT

- **Агент:** cursor
- **Проект:** Deye_RW-F16
- **Файлы:** \`Платы и модули/Солнечные_инверторы/Deye_SUN-20K-SG05LP3-EU-SM2/scripts\`, \`Платы и модули/Солнечные_инверторы/Deye_RW-F16\`
- **Снимок:** `.cursor/backups/20260929T080444/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260929T080444`


### 2026-09-29 08:03 — до блока ОБЯЗАТЕЛЬНО связь PCS/IN/OUT

- **Агент:** cursor
- **Проект:** Deye_RW-F16
- **Файлы:** \`Платы и модули/Солнечные_инверторы/Deye_SUN-20K-SG05LP3-EU-SM2/scripts/generate_2x_rwf16_pdf.py\`, \`Платы и модули/Солнечные_инверторы/Deye_SUN-20K-SG05LP3-EU-SM2/scripts/generate_menu_settings_2x_pdf.py\`, \`Платы и модули/Солнечные_инверторы/Deye_RW-F16\`
- **Снимок:** `.cursor/backups/20260929T080358/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260929T080358`


### 2026-09-28 16:12 — pi3-ha-proxy Pi5:8124

- **Агент:** cursor
- **Проект:** Apple HomeKit accessory
- **Файлы:** \`Проекты/Apple HomeKit accessory/home_assistant/scripts/pi3_ha_proxy.py\`
- **Снимок:** `.cursor/backups/20260928T161228/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260928T161228`


### 2026-09-28 15:54 — Графики Pi5: оси CPU

- **Агент:** cursor
- **Проект:** Apple HomeKit accessory
- **Файлы:** \`Проекты/Apple HomeKit accessory/home_assistant/config/dashboards/pi5.yaml\`, \`Проекты/Apple HomeKit accessory/home_assistant/config/.storage/lovelace.lovelace\`
- **Снимок:** `.cursor/backups/20260928T155427/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260928T155427`


### 2026-09-28 15:46 — ANT24C графики: мёртвая зона + фикс. оси

- **Агент:** cursor
- **Проект:** Apple HomeKit accessory
- **Файлы:** \`Проекты/Apple HomeKit accessory/home_assistant/config/packages/ant24c.yaml\`, \`Проекты/Apple HomeKit accessory/home_assistant/config/dashboards/ant-bms-24c.yaml\`
- **Снимок:** `.cursor/backups/20260928T154644/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260928T154644`


### 2026-09-28 14:32 — убраны дубли 2x PDF из SUN-20K/generated; генераторы пишут в одно место; правило 'без копий' в separate-folder-per-topic.mdc

- **Агент:** cursor
- **Проект:** Deye_RW-F16
- **Файлы:** \`Платы и модули/Солнечные_инверторы/Deye_SUN-20K-SG05LP3-EU-SM2/scripts\`, \`.cursor/rules/separate-folder-per-topic.mdc\`
- **Снимок:** `.cursor/backups/20260928T143241/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260928T143241`


### 2026-09-28 14:27 — Batt Mode = радиокнопка: только Lithium; убраны ошибочные 'Use Batt % включить' в 2x/3x/общих PDF; 3x больше не копируется в RW-F16/generated

- **Агент:** cursor
- **Проект:** Deye_RW-F16
- **Файлы:** \`Платы и модули/Солнечные_инверторы/Deye_SUN-20K-SG05LP3-EU-SM2/scripts\`, \`Платы и модули/Солнечные_инверторы/Deye_SUN-20K-SG05LP3-EU-SM2/generated\`, \`Платы и модули/Солнечные_инверторы/Deye_RW-F16/generated\`
- **Снимок:** `.cursor/backups/20260928T142740/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260928T142740`


### 2026-09-28 14:26 — до исправления Batt Mode (радиокнопка)

- **Агент:** cursor
- **Проект:** Deye_RW-F16
- **Файлы:** \`Платы и модули/Солнечные_инверторы/Deye_SUN-20K-SG05LP3-EU-SM2/scripts/generate_2x_rwf16_pdf.py\`, \`Платы и модули/Солнечные_инверторы/Deye_SUN-20K-SG05LP3-EU-SM2/scripts/generate_menu_settings_2x_pdf.py\`, \`Платы и модули/Солнечные_инверторы/Deye_SUN-20K-SG05LP3-EU-SM2/scripts/generate_3x_rwf16_pdf.py\`, \`Платы и модули/Солнечные_инверторы/Deye_SUN-20K-SG05LP3-EU-SM2/scripts/generate_menu_settings_3x_pdf.py\`, \`Платы и модули/Солнечные_инверторы/Deye_SUN-20K-SG05LP3-EU-SM2/generated\`, \`Платы и модули/Солнечные_инверторы/Deye_RW-F16/generated\`
- **Снимок:** `.cursor/backups/20260928T142619/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260928T142619`


### 2026-09-28 13:53 — generated переделан под 2x RW-F16: Installation_Setup + Menu_Settings (Max A 240/250), 3x-копия удалена (оригинал в SUN-20K/generated)

- **Агент:** cursor
- **Проект:** Deye_RW-F16
- **Файлы:** \`Платы и модули/Солнечные_инверторы/Deye_RW-F16/generated\`, \`Платы и модули/Солнечные_инверторы/Deye_RW-F16/TECH_SUMMARY.md\`, \`Платы и модули/Солнечные_инверторы/Deye_RW-F16/PINOUT.md\`, \`Платы и модули/Солнечные_инверторы/README.md\`, \`Платы и модули/Солнечные_инверторы/Deye_SUN-20K-SG05LP3-EU-SM2/scripts/generate_2x_rwf16_pdf.py\`, \`Платы и модули/Солнечные_инверторы/Deye_SUN-20K-SG05LP3-EU-SM2/scripts/generate_menu_settings_2x_pdf.py\`
- **Снимок:** `.cursor/backups/20260928T135311/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260928T135311`


### 2026-09-28 13:51 — generated: переделка под 2x RW-F16 (до)

- **Агент:** cursor
- **Проект:** Deye_RW-F16
- **Файлы:** \`Платы и модули/Солнечные_инверторы/Deye_RW-F16/generated\`, \`Платы и модули/Солнечные_инверторы/Deye_RW-F16/TECH_SUMMARY.md\`, \`Платы и модули/Солнечные_инверторы/Deye_RW-F16/PINOUT.md\`
- **Снимок:** `.cursor/backups/20260928T135125/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260928T135125`


### 2026-09-28 08:45 — PlatformIO Docker для ESP32-S3-RS485-CAN

- **Агент:** cursor
- **Проект:** ESP32-S3-RS485-CAN
- **Файлы:** \`Проекты/ESP32-S3-RS485-CAN/Dockerfile\`, \`Проекты/ESP32-S3-RS485-CAN/docker-compose.yml\`, \`Проекты/ESP32-S3-RS485-CAN/README.md\`, \`Проекты/ESP32-S3-RS485-CAN/CHANGELOG.md\`, \`Проекты/ESP32-S3-RS485-CAN/scripts/pio.sh\`, \`Проекты/ESP32-S3-RS485-CAN/scripts/flash.sh\`, \`Проекты/ESP32-S3-RS485-CAN/scripts/monitor.sh\`, \`Проекты/ESP32-S3-RS485-CAN/scripts/detect.sh\`, \`Проекты/ESP32-S3-RS485-CAN/firmware/board_test/platformio.ini\`, \`Проекты/ESP32-S3-RS485-CAN/firmware/board_test/src/main.cpp\`, \`Проекты/README.md\`
- **Снимок:** `.cursor/backups/20260928T084505/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260928T084505`


### 2026-09-28 08:28 — Новый модуль ESP32-S3-RS485-CAN (Waveshare)

- **Агент:** cursor
- **Проект:** Платы и модули
- **Файлы:** \`Платы и модули/ESP32-S3-RS485-CAN/PINOUT.md\`, \`Платы и модули/ESP32-S3-RS485-CAN/TECH_SUMMARY.md\`, \`.cursor/rules/module-docs-priority.mdc\`
- **Снимок:** `.cursor/backups/20260928T082827/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260928T082827`


### 2026-09-25 18:03 — silent deny чужих в Telegram

- **Агент:** cursor
- **Проект:** ai_assistant
- **Файлы:** \`Проекты/ai_assistant/telegram_relay.py\`, \`Проекты/ai_assistant/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260925T180305/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260925T180305`


### 2026-09-25 17:52 — VIN search: restart hung polling + pool timeouts + auto VIN

- **Агент:** cursor
- **Проект:** telegram_bot
- **Файлы:** \`Проекты/telegram_bot/bot.py\`, \`Проекты/telegram_bot/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260925T175200/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260925T175200`


### 2026-09-23 14:53 — проверка прошивки EOS 0606i

- **Агент:** cursor
- **Проект:** Hyperion_EOS_0606i
- **Файлы:** \`Платы и модули/Hyperion_EOS_0606i\`
- **Снимок:** `.cursor/backups/20260923T145346/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260923T145346`


### 2026-09-22 15:15 — док M350 + smb скрипт

- **Агент:** cursor
- **Проект:** M350_CNC_Controller
- **Файлы:** \`Платы и модули/M350_CNC_Controller\`
- **Снимок:** `.cursor/backups/20260922T151549/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260922T151549`


### 2026-09-22 10:45 — Солнечные_панели: Trina TSM-NED9R.28 + Jinko JKM605-630N

- **Агент:** cursor
- **Проект:** Солнечные_инверторы
- **Файлы:** \`Платы и модули/Солнечные_инверторы/Солнечные_панели\`, \`Платы и модули/Солнечные_инверторы/README.md\`
- **Снимок:** `.cursor/backups/20260922T104553/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260922T104553`


### 2026-09-18 15:53 — MIN v0.3.2 no relay OFF pulse

- **Агент:** cursor
- **Проект:** Polaris_GEM_e6_2017
- **Файлы:** \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/include/hw_pins.h\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/src/main_can_min.cpp\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/README.md\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/scripts/flash-can-min.sh\`
- **Снимок:** `.cursor/backups/20260918T155307/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260918T155307`


### 2026-09-18 15:48 — MIN v0.3.1 CAN+relay no radio

- **Агент:** cursor
- **Проект:** Polaris_GEM_e6_2017
- **Файлы:** \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/src/main_can_min.cpp\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/platformio.ini\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/scripts/flash-can-min.sh\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/README.md\`
- **Снимок:** `.cursor/backups/20260918T154852/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260918T154852`


### 2026-09-18 15:45 — MIN v0.3.0 pure CAN emu

- **Агент:** cursor
- **Проект:** Polaris_GEM_e6_2017
- **Файлы:** \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/src/main_can_min.cpp\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/platformio.ini\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/scripts/flash-can-min.sh\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/README.md\`
- **Снимок:** `.cursor/backups/20260918T154554/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260918T154554`


### 2026-09-18 15:40 — ESP v0.6.14 CAN watchdog USB

- **Агент:** cursor
- **Проект:** Polaris_GEM_e6_2017
- **Файлы:** \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/src/main.cpp\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/src/mcp_gem.cpp\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/include/mcp_gem.h\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/releases/gem_bmc_can_emu_esp32c3_v0.6.14.bin\`
- **Снимок:** `.cursor/backups/20260918T154037/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260918T154037`


### 2026-09-18 15:20 — ESP v0.6.13b single-frame pump

- **Агент:** cursor
- **Проект:** Polaris_GEM_e6_2017
- **Файлы:** \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/src/main.cpp\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/src/mcp_gem.cpp\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/releases/gem_bmc_can_emu_esp32c3_v0.6.13.bin\`
- **Снимок:** `.cursor/backups/20260918T152034/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260918T152034`


### 2026-09-18 15:18 — ESP v0.6.13 P1824/P1827 slot-skip fix

- **Агент:** cursor
- **Проект:** Polaris_GEM_e6_2017
- **Файлы:** \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/src/main.cpp\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/src/bmc_can_gen.cpp\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/src/web_ui.cpp\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/platformio.ini\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/releases/gem_bmc_can_emu_esp32c3_v0.6.13.bin\`
- **Снимок:** `.cursor/backups/20260918T151850/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260918T151850`


### 2026-09-18 15:07 — ESP BMC v0.6.12 ANT_BLE off

- **Агент:** cursor
- **Проект:** Polaris_GEM_e6_2017
- **Файлы:** \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/platformio.ini\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/src/main.cpp\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/src/ant_ble.cpp\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/releases/gem_bmc_can_emu_esp32c3_v0.6.12.bin\`
- **Снимок:** `.cursor/backups/20260918T150741/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260918T150741`


### 2026-09-18 14:57 — ESP BMC v0.6.11: async BLE + CAN task + phased TX

- **Агент:** cursor
- **Проект:** Polaris_GEM_e6_2017
- **Файлы:** \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/src/main.cpp\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/src/ant_ble.cpp\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/src/mcp_gem.cpp\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/README.md\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/scripts/build.sh\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/releases/gem_bmc_can_emu_esp32c3_v0.6.11.bin\`
- **Снимок:** `.cursor/backups/20260918T145716/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260918T145716`


### 2026-09-18 11:06 — v0.6.10 emul U+SOC

- **Агент:** cursor
- **Проект:** gem-bmc-esp
- **Файлы:** \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/src/bmc_can_gen.cpp\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/include/bmc_can_gen.h\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/README.md\`
- **Снимок:** `.cursor/backups/20260918T110612/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260918T110612`


### 2026-09-18 10:54 — README пометки dual proto

- **Агент:** cursor
- **Проект:** gem-bmc-esp
- **Файлы:** \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/README.md\`
- **Снимок:** `.cursor/backups/20260918T105449/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260918T105449`


### 2026-09-18 10:50 — v0.6.9 dual ANT proto web

- **Агент:** cursor
- **Проект:** gem-bmc-esp
- **Файлы:** \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/src/ant_ble.cpp\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/src/web_ui.cpp\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/src/settings.cpp\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/include/settings.h\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/include/ant_ble.h\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/README.md\`
- **Снимок:** `.cursor/backups/20260918T105028/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260918T105028`


### 2026-09-18 10:44 — v0.6.8 harden verify PASS

- **Агент:** cursor
- **Проект:** gem-bmc-esp
- **Файлы:** \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/src/main.cpp\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/src/mcp_gem.cpp\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/src/bmc_can_gen.cpp\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/src/ant_ble.cpp\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/README.md\`
- **Снимок:** `.cursor/backups/20260918T104457/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260918T104457`


### 2026-09-18 10:35 — EF3 live U/I/SOC overlay v0.6.7

- **Агент:** cursor
- **Проект:** Polaris_GEM_e6_2017
- **Файлы:** \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/src/bmc_can_gen.cpp\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/include/bmc_can_gen.h\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/src/main.cpp\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/notes/CAN_BUS_MAP.md\`
- **Снимок:** `.cursor/backups/20260918T103547/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260918T103547`


### 2026-09-18 10:23 — ANT BLE legacy DBDB v0.6.6

- **Агент:** cursor
- **Проект:** Polaris_GEM_e6_2017
- **Файлы:** \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/src/ant_ble.cpp\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/src/main.cpp\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/README.md\`
- **Снимок:** `.cursor/backups/20260918T102307/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260918T102307`


### 2026-09-17 13:18 — PDF полный LCD снова + Master×3

- **Агент:** cursor
- **Проект:** Deye_SUN-6.6K-OG03LP1-EU-AM2
- **Файлы:** \`Платы и модули/Солнечные_инверторы/Deye_SUN-6.6K-OG03LP1-EU-AM2/notes/LCD_НАСТРОЙКА_3Ф_3шт.pdf\`
- **Снимок:** `.cursor/backups/20260917T131819/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260917T131819`


### 2026-09-17 12:38 — F41 fix: Master на всех 3 фазах

- **Агент:** cursor
- **Проект:** Deye_SUN-6.6K-OG03LP1-EU-AM2
- **Файлы:** \`Платы и модули/Солнечные_инверторы/Deye_SUN-6.6K-OG03LP1-EU-AM2/РУКОВОДСТВО_RU.md\`, \`Платы и модули/Солнечные_инверторы/Deye_SUN-6.6K-OG03LP1-EU-AM2/notes/LCD_НАСТРОЙКА_3Ф_3шт.pdf\`
- **Снимок:** `.cursor/backups/20260917T123844/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260917T123844`


### 2026-09-17 10:36 — TWAI→MCP2515 v0.6.0

- **Агент:** cursor
- **Проект:** gem_bmc_esp32c3
- **Файлы:** \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/src/mcp_gem.cpp\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/src/main.cpp\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/src/main_can_min.cpp\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/include/mcp_gem.h\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/platformio.ini\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/PINOUT.md\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/README.md\`
- **Снимок:** `.cursor/backups/20260917T103640/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260917T103640`


### 2026-09-17 10:33 — PDF LCD чеклист 3ф×3

- **Агент:** cursor
- **Проект:** Deye_SUN-6.6K-OG03LP1-EU-AM2
- **Файлы:** \`Платы и модули/Солнечные_инверторы/Deye_SUN-6.6K-OG03LP1-EU-AM2/notes/LCD_НАСТРОЙКА_3Ф_3шт.pdf\`, \`Платы и модули/Солнечные_инверторы/Deye_SUN-6.6K-OG03LP1-EU-AM2/notes/README.md\`, \`Платы и модули/Солнечные_инверторы/Deye_SUN-6.6K-OG03LP1-EU-AM2/РУКОВОДСТВО_RU.md\`
- **Снимок:** `.cursor/backups/20260917T103308/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260917T103308`


### 2026-09-17 09:58 — Uno+Shield V1.2 CS=D9 16MHz

- **Агент:** cursor
- **Проект:** gem_bmc_can_emu
- **Файлы:** \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu/gem_bmc_can_emu.ino\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu/PINOUT.md\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu/README.md\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu/hw_pins.h\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu/scripts/build.sh\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu/scripts/flash.sh\`
- **Снимок:** `.cursor/backups/20260917T095852/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260917T095852`


### 2026-09-17 09:50 — flash.sh: OpenOCD none+halt

- **Агент:** cursor
- **Проект:** gem_bmc_h503
- **Файлы:** \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_h503/scripts/flash.sh\`
- **Снимок:** `.cursor/backups/20260917T095022/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260917T095022`


### 2026-09-17 09:43 — v4.2.2 FDCAN PLL1Q 250k fix

- **Агент:** cursor
- **Проект:** gem_bmc_h503
- **Файлы:** \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_h503/src/fdcan_gem.cpp\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_h503/src/main.cpp\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_h503/include/fdcan_gem.h\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_h503/PINOUT.md\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_h503/README.md\`
- **Снимок:** `.cursor/backups/20260917T094337/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260917T094337`


### 2026-09-16 16:44 — RX diag + sniffer MCP_8MHZ

- **Агент:** cursor
- **Проект:** gem_can_simple
- **Файлы:** \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/src/main_can_simple.cpp\`, \`Проекты/Arduino/firmware/CAN_Sniffer_Shield_LCD/CAN_Sniffer_Shield_LCD.ino\`, \`Проекты/Arduino/firmware/CAN_Sniffer_Shield_LCD/README.md\`
- **Снимок:** `.cursor/backups/20260916T164453/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260916T164453`


### 2026-09-16 16:11 — CAN sniffer setMode NORMAL after begin

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/CAN_Sniffer_Shield_LCD/CAN_Sniffer_Shield_LCD.ino\`, \`Проекты/Arduino/firmware/CAN_Sniffer_Shield_LCD/CAN_Sniffer_Shield_LCD.hex\`, \`Проекты/Arduino/firmware/CAN_Sniffer_Shield_LCD/README.md\`, \`Проекты/Arduino/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260916T161117/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260916T161117`


### 2026-09-16 16:06 — CAN_Sniffer default 250 kbps

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/CAN_Sniffer_Shield_LCD/CAN_Sniffer_Shield_LCD.ino\`, \`Проекты/Arduino/firmware/CAN_Sniffer_Shield_LCD/CAN_Sniffer_Shield_LCD.hex\`, \`Проекты/Arduino/firmware/CAN_Sniffer_Shield_LCD/README.md\`, \`Проекты/Arduino/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260916T160625/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260916T160625`


### 2026-09-16 14:20 — ESP TWAI NO_ACK bench v0.4.1

- **Агент:** cursor
- **Проект:** Polaris_GEM_e6_2017
- **Файлы:** \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/src/twai_gem.cpp\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/platformio.ini\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/PINOUT.md\`
- **Снимок:** `.cursor/backups/20260916T142046/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260916T142046`


### 2026-09-16 14:09 — ESP BMC v0.4.0 = Pi CAN v4 + relays X3

- **Агент:** cursor
- **Проект:** Polaris_GEM_e6_2017
- **Файлы:** \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/src/main.cpp\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/include/bmc_can_gen.h\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/scripts/build.sh\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_esp32c3/README.md\`
- **Снимок:** `.cursor/backups/20260916T140900/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260916T140900`


### 2026-09-16 08:26 — apply 13S via i.Solar + script

- **Агент:** cursor
- **Проект:** SILA_VM_II_Premium_Plus_6.2K
- **Файлы:** \`Платы и модули/Солнечные_инверторы/SILA_VM_II_Premium_Plus_6.2K/scripts/isolar-apply-13s.sh\`, \`Платы и модули/Солнечные_инверторы/SILA_VM_II_Premium_Plus_6.2K/notes/USER_13S_LION_SETTINGS.md\`, \`Платы и модули/Солнечные_инверторы/SILA_VM_II_Premium_Plus_6.2K/settings/apply_13s_latest.json\`, \`Платы и модули/Солнечные_инверторы/SILA_VM_II_Premium_Plus_6.2K/settings/НАСТРОЙКИ_latest.md\`
- **Снимок:** `.cursor/backups/20260916T082637/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260916T082637`


### 2026-09-16 08:18 — профиль User 13S Li-ion + правка руководства

- **Агент:** cursor
- **Проект:** SILA_VM_II_Premium_Plus_6.2K
- **Файлы:** \`Платы и модули/Солнечные_инверторы/SILA_VM_II_Premium_Plus_6.2K/notes/USER_13S_LION_SETTINGS.md\`, \`Платы и модули/Солнечные_инверторы/SILA_VM_II_Premium_Plus_6.2K/РУКОВОДСТВО_RU.md\`, \`Платы и модули/Солнечные_инверторы/SILA_VM_II_Premium_Plus_6.2K/notes/check_Li_ANT_BMS_2026-08-06.md\`
- **Снимок:** `.cursor/backups/20260916T081808/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260916T081808`


### 2026-09-15 14:50 — OSD timestamp mirrorH

- **Агент:** cursor
- **Проект:** Aqara_Camera_G2_ZNSXJ12LM
- **Файлы:** \`Платы и модули/Aqara_Camera_G2_ZNSXJ12LM/notes/CHH01_MAC_3D65.md\`, \`Платы и модули/Aqara_Camera_G2_ZNSXJ12LM/notes/CHH01_HIDDEN_FEATURES.md\`, \`Платы и модули/Aqara_Camera_G2_ZNSXJ12LM/dumps/osd_fonts/720.xx.mirrorH\`
- **Снимок:** `.cursor/backups/20260915T145017/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260915T145017`


### 2026-09-15 14:40 — CH-H01 upside-down mount: flip=3 + osd_flip180

- **Агент:** cursor
- **Проект:** Aqara_Camera_G2_ZNSXJ12LM
- **Файлы:** \`Платы и модули/Aqara_Camera_G2_ZNSXJ12LM/notes/CHH01_MAC_3D65.md\`, \`Платы и модули/Aqara_Camera_G2_ZNSXJ12LM/notes/CHH01_HIDDEN_FEATURES.md\`
- **Снимок:** `.cursor/backups/20260915T144046/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260915T144046`


### 2026-09-14 21:24 — eltavr-bot proxy+slim после ребута

- **Агент:** cursor
- **Проект:** telegram_bot
- **Файлы:** \`Проекты/telegram_bot/bot.py\`, \`Проекты/telegram_bot/docker-compose.yml\`, \`Проекты/telegram_bot/dockerfile\`, \`Проекты/telegram_bot/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260914T212426/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260914T212426`


### 2026-09-14 21:05 — fix false-positive SHELL_ALIVE check

- **Агент:** cursor
- **Проект:** Aqara_Camera_G2_ZNSXJ12LM
- **Файлы:** \`Платы и модули/Aqara_Camera_G2_ZNSXJ12LM/scripts/uart_wait_fix_motion.py\`
- **Снимок:** `.cursor/backups/20260914T210526/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260914T210526`


### 2026-09-14 21:04 — uart_wait_fix_motion: ждёт power-cycle для motion

- **Агент:** cursor
- **Проект:** Aqara_Camera_G2_ZNSXJ12LM
- **Файлы:** \`Платы и модули/Aqara_Camera_G2_ZNSXJ12LM/scripts/uart_wait_fix_motion.py\`, \`Платы и модули/Aqara_Camera_G2_ZNSXJ12LM/notes/CHH01_MAC_3D65.md\`, \`.cursor/chat.md\`
- **Снимок:** `.cursor/backups/20260914T210452/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260914T210452`


### 2026-09-14 13:52 — motion no-response analysis

- **Агент:** cursor
- **Проект:** Aqara_Camera_G2_ZNSXJ12LM
- **Файлы:** \`Платы и модули/Aqara_Camera_G2_ZNSXJ12LM/notes/CHH01_MAC_3D65.md\`
- **Снимок:** `.cursor/backups/20260914T135200/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260914T135200`


### 2026-09-14 13:40 — mDNS 3D65 via set_lumi_info

- **Агент:** cursor
- **Проект:** Aqara_Camera_G2_ZNSXJ12LM
- **Файлы:** \`Платы и модули/Aqara_Camera_G2_ZNSXJ12LM/notes/CHH01_MAC_3D65.md\`, \`Платы и модули/Aqara_Camera_G2_ZNSXJ12LM/scripts/acc.dat.3d65.15170.bin\`
- **Снимок:** `.cursor/backups/20260914T134031/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260914T134031`


### 2026-09-14 13:11 — mDNS still 1B6C; uart down

- **Агент:** cursor
- **Проект:** Aqara_Camera_G2_ZNSXJ12LM
- **Файлы:** \`Платы и модули/Aqara_Camera_G2_ZNSXJ12LM/notes/CHH01_MAC_3D65.md\`
- **Снимок:** `.cursor/backups/20260914T131115/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260914T131115`


### 2026-09-14 12:53 — root cause 1B6C=did.json

- **Агент:** cursor
- **Проект:** Aqara_Camera_G2_ZNSXJ12LM
- **Файлы:** \`Платы и модули/Aqara_Camera_G2_ZNSXJ12LM/notes/CHH01_MAC_3D65.md\`
- **Снимок:** `.cursor/backups/20260914T125352/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260914T125352`


### 2026-09-14 12:42 — unpair for 3D65 re-add; 1B6C is Home ghost

- **Агент:** cursor
- **Проект:** Aqara_Camera_G2_ZNSXJ12LM
- **Файлы:** \`Платы и модули/Aqara_Camera_G2_ZNSXJ12LM/notes/CHH01_MAC_3D65.md\`
- **Снимок:** `.cursor/backups/20260914T124230/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260914T124230`


### 2026-09-14 12:25 — wipe EE74 hap.dat; 1B6C not correct

- **Агент:** cursor
- **Проект:** Aqara_Camera_G2_ZNSXJ12LM
- **Файлы:** \`Платы и модули/Aqara_Camera_G2_ZNSXJ12LM/notes/CHH01_MAC_3D65.md\`
- **Снимок:** `.cursor/backups/20260914T122529/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260914T122529`


### 2026-09-14 12:17 — motion no-response: fix acc.dat 3D65 identity_watch

- **Агент:** cursor
- **Проект:** Aqara_Camera_G2_ZNSXJ12LM
- **Файлы:** \`Платы и модули/Aqara_Camera_G2_ZNSXJ12LM/notes/CHH01_MAC_3D65.md\`
- **Снимок:** `.cursor/backups/20260914T121759/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260914T121759`


### 2026-09-14 12:05 — WiFi priority GARAGE>AiNET v3 dual

- **Агент:** cursor
- **Проект:** Aqara_Camera_G2_ZNSXJ12LM
- **Файлы:** \`Платы и модули/Aqara_Camera_G2_ZNSXJ12LM/scripts/wifi_start_hardened.sh\`, \`Платы и модули/Aqara_Camera_G2_ZNSXJ12LM/scripts/wifi.conf.good\`, \`Платы и модули/Aqara_Camera_G2_ZNSXJ12LM/notes/CHH01_MAC_3D65.md\`, \`Платы и модули/Aqara_Camera_G2_ZNSXJ12LM/TECH_SUMMARY.md\`
- **Снимок:** `.cursor/backups/20260914T120527/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260914T120527`


### 2026-09-14 12:00 — WiFi GARAGE switch

- **Агент:** cursor
- **Проект:** Aqara_Camera_G2_ZNSXJ12LM
- **Файлы:** \`Платы и модули/Aqara_Camera_G2_ZNSXJ12LM/notes/CHH01_MAC_3D65.md\`, \`Платы и модули/Aqara_Camera_G2_ZNSXJ12LM/scripts/wifi.conf.good\`
- **Снимок:** `.cursor/backups/20260914T120054/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260914T120054`


### 2026-09-14 11:37 — Unable to add HAP diagnosis

- **Агент:** cursor
- **Проект:** Aqara_Camera_G2_ZNSXJ12LM
- **Файлы:** \`Платы и модули/Aqara_Camera_G2_ZNSXJ12LM/notes/CHH01_MAC_3D65.md\`
- **Снимок:** `.cursor/backups/20260914T113702/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260914T113702`


### 2026-09-14 11:02 — HK EE74 conflict note

- **Агент:** cursor
- **Проект:** Aqara_Camera_G2_ZNSXJ12LM
- **Файлы:** \`Платы и модули/Aqara_Camera_G2_ZNSXJ12LM/notes/CHH01_MAC_3D65.md\`
- **Снимок:** `.cursor/backups/20260914T110203/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260914T110203`


### 2026-09-14 10:49 — CH-H01 MAC 3D65 identity + boot hooks

- **Агент:** cursor
- **Проект:** Aqara_Camera_G2_ZNSXJ12LM
- **Файлы:** \`Платы и модули/Aqara_Camera_G2_ZNSXJ12LM/notes/CHH01_MAC_3D65.md\`, \`Платы и модули/Aqara_Camera_G2_ZNSXJ12LM/TECH_SUMMARY.md\`
- **Снимок:** `.cursor/backups/20260914T104953/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260914T104953`


### 2026-09-12 14:11 — Bybit via Tor on VPS: http helper, tunnel service, recv_window 60s

- **Агент:** cursor
- **Проект:** bybit
- **Файлы:** \`.cursor/scripts/bybit-http.py\`, \`.cursor/scripts/bybit-balance.py\`, \`.cursor/scripts/bybit-spot-order.py\`, \`.cursor/scripts/bybit-watch.py\`, \`.cursor/scripts/bybit-auto-trader.py\`, \`.cursor/scripts/bybit-tor-tunnel.service\`, \`.cursor/scripts/install-bybit-tor-tunnel.sh\`
- **Снимок:** `.cursor/backups/20260912T141157/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260912T141157`


### 2026-09-10 15:25 — скрипты полного MTD-дампа + заметка

- **Агент:** cursor
- **Проект:** Aqara_Camera_G2_ZNSXJ12LM
- **Файлы:** \`Платы и модули/Aqara_Camera_G2_ZNSXJ12LM/scripts/uart_dump_mtd_to_sd.py\`, \`Платы и модули/Aqara_Camera_G2_ZNSXJ12LM/scripts/copy_dump_from_sd.sh\`, \`Платы и модули/Aqara_Camera_G2_ZNSXJ12LM/notes/FULL_MTD_DUMP.md\`
- **Снимок:** `.cursor/backups/20260910T152515/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260910T152515`


### 2026-09-10 15:08 — UART root login/пароль в TECH_SUMMARY

- **Агент:** cursor
- **Проект:** Aqara_Camera_G2_ZNSXJ12LM
- **Файлы:** \`Платы и модули/Aqara_Camera_G2_ZNSXJ12LM/TECH_SUMMARY.md\`
- **Снимок:** `.cursor/backups/20260910T150833/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260910T150833`


### 2026-09-10 14:50 — FLASHKA formatted for OTA 2.2.6 SD

- **Агент:** cursor
- **Проект:** Aqara_Camera_G2_ZNSXJ12LM
- **Файлы:** \`Платы и модули/Aqara_Camera_G2_ZNSXJ12LM/notes/OTA_SD_2.2.6.0003.0616.md\`, \`Платы и модули/Aqara_Camera_G2_ZNSXJ12LM/downloads/2.2.6.0003.0616_ota/README_FLASH.txt\`, \`Платы и модули/Aqara_Camera_G2_ZNSXJ12LM/downloads/2.2.6.0003.0616_ota/source_url.txt\`
- **Снимок:** `.cursor/backups/20260910T145006/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260910T145006`


### 2026-09-10 14:26 — hardened wifi_start against optical QR bad psk

- **Агент:** cursor
- **Проект:** Aqara_Camera_G2_ZNSXJ12LM
- **Файлы:** \`Платы и модули/Aqara_Camera_G2_ZNSXJ12LM/scripts/wifi_start_hardened.sh\`, \`Платы и модули/Aqara_Camera_G2_ZNSXJ12LM/scripts/wifi.conf.good\`, \`Платы и модули/Aqara_Camera_G2_ZNSXJ12LM/notes/WIFI_QR_PSK_CORRUPTION.md\`, \`.cursor/chat.md\`
- **Снимок:** `.cursor/backups/20260910T142608/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260910T142608`


### 2026-09-10 09:25 — WAN configure + LOGGER_PORT

- **Агент:** cursor
- **Проект:** Deye_SUN-6.6K
- **Файлы:** \`Платы и модули/Солнечные_инверторы/Deye_SUN-6.6K-OG03LP1-EU-AM2/scripts/configure-logger-zaryadka.sh\`, \`Платы и модули/Солнечные_инверторы/Deye_SUN-6.6K-OG03LP1-EU-AM2/notes/WIFI_LOGGER_ЗАРЯДКА.md\`
- **Снимок:** `.cursor/backups/20260910T092504/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260910T092504`


### 2026-09-08 15:11 — Заливка рабочего профиля S/N 96342510600141

- **Агент:** cursor
- **Проект:** Adion_Expert_6kW_Twin
- **Файлы:** \`Платы и модули/Солнечные_инверторы/Adion_Expert_6kW_Twin/applied-settings/units/README.md\`, \`Платы и модули/Солнечные_инверторы/Adion_Expert_6kW_Twin/applied-settings/units/96342510600141.txt\`, \`Платы и модули/Солнечные_инверторы/Adion_Expert_6kW_Twin/applied-settings/inverter_working.txt\`, \`Платы и модули/Солнечные_инверторы/Adion_Expert_6kW_Twin/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260908T151106/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260908T151106`


### 2026-09-08 09:13 — папка модуля JK-PB1A16S10P по этикетке

- **Агент:** cursor
- **Проект:** JK_PB1A16S10P
- **Файлы:** \`Платы и модули/JK_PB1A16S10P\`, \`.cursor/rules/module-docs-priority.mdc\`
- **Снимок:** `.cursor/backups/20260908T091306/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260908T091306`


### 2026-09-07 16:49 — ANT BMS графики: убрать иголки (hold last + filter)

- **Агент:** cursor
- **Проект:** Apple HomeKit accessory
- **Файлы:** \`Проекты/Apple HomeKit accessory/home_assistant/config/packages/ant24c.yaml\`, \`Проекты/Apple HomeKit accessory/home_assistant/config/dashboards/ant-bms-24c.yaml\`, \`bms-tools/ant24c_logger.py\`, \`Проекты/Apple HomeKit accessory/home_assistant/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260907T164920/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260907T164920`


### 2026-09-07 16:26 — Filters and wipers reference Y921OE

- **Агент:** cursor
- **Проект:** audi-a4
- **Файлы:** \`.cursor/chat.md\`
- **Снимок:** `.cursor/backups/20260907T162615/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260907T162615`


### 2026-09-07 16:19 — список доп. QR-декодеров

- **Агент:** cursor
- **Проект:** LiFePO4_Cell_QR_Decoder
- **Файлы:** \`Платы и модули/LiFePO4_Cell_QR_Decoder/TECH_SUMMARY.md\`, \`Платы и модули/LiFePO4_Cell_QR_Decoder/source_url.txt\`, \`Платы и модули/LiFePO4_Cell_QR_Decoder/README.md\`
- **Снимок:** `.cursor/backups/20260907T161946/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260907T161946`


### 2026-09-07 16:10 — PWA UUID resume fix agent- prefix

- **Агент:** cursor
- **Проект:** Cursor Agent
- **Файлы:** \`Проекты/Cursor Agent/llm/cursor_cli_client.py\`, \`Проекты/Cursor Agent/api/chat_recovery.py\`, \`Проекты/Cursor Agent/api/ws_chat.py\`, \`Проекты/Cursor Agent/pwa/app.js\`, \`Проекты/Cursor Agent/pwa/sw.js\`, \`Проекты/Cursor Agent/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260907T161053/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260907T161053`


### 2026-09-07 15:40 — ANT BMS V2 account registration

- **Агент:** cursor
- **Проект:** ANT_BMS
- **Файлы:** \`Проекты/Arduino/firmware/ANT_BMS/notes/ANT_BMS_V2_ACCOUNT.md\`
- **Снимок:** `.cursor/backups/20260907T154041/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260907T154041`


### 2026-09-07 12:33 — RC region: proxy launch + keep-awake fix

- **Агент:** cursor
- **Проект:** cursor-remote-control
- **Файлы:** \`REMOTE_CONTROL.md\`
- **Снимок:** `.cursor/backups/20260907T123326/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260907T123326`


### 2026-09-07 11:47 — Telegram CURSOR_API_KEY auth fix

- **Агент:** cursor
- **Проект:** ai_assistant
- **Файлы:** \`Проекты/ai_assistant/cursor_agent_client.py\`, \`Проекты/ai_assistant/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260907T114704/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260907T114704`


### 2026-09-07 10:00 — PWA chat CLI backend

- **Агент:** cursor
- **Проект:** Cursor Agent
- **Файлы:** \`Проекты/Cursor Agent/llm/cursor_cli_client.py\`, \`Проекты/Cursor Agent/llm/factory.py\`, \`Проекты/Cursor Agent/api/mvp_app.py\`, \`Проекты/Cursor Agent/api/cursor_bridge.py\`, \`Проекты/Cursor Agent/config/settings.py\`, \`Проекты/Cursor Agent/scripts/cursor_http_socks_proxy.py\`
- **Снимок:** `.cursor/backups/20260907T100036/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260907T100036`


### 2026-09-07 09:58 — Telegram Cursor HTTPS_PROXY fix

- **Агент:** cursor
- **Проект:** ai_assistant
- **Файлы:** \`Проекты/ai_assistant/cursor_agent_client.py\`, \`Проекты/ai_assistant/CHANGELOG.md\`, \`Проекты/ai_assistant/.env\`
- **Снимок:** `.cursor/backups/20260907T095858/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260907T095858`


### 2026-09-07 09:31 — force bridge refresh despite active_chats

- **Агент:** cursor
- **Проект:** cursor-agent
- **Файлы:** \`Проекты/Cursor Agent/api/bridge_internal.py\`, \`Проекты/Cursor Agent/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260907T093159/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260907T093159`


### 2026-09-07 09:23 — MVP Wants proxy; MUTE no kill PWA

- **Агент:** cursor
- **Проект:** cursor-agent
- **Файлы:** \`Проекты/Cursor Agent/CHANGELOG.md\`, \`Проекты/ai_assistant/scripts/argon-vpn-toggle.sh\`
- **Снимок:** `.cursor/backups/20260907T092359/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260907T092359`


### 2026-09-07 09:20 — OLED V xray.service

- **Агент:** cursor
- **Проект:** oled_visual
- **Файлы:** \`Проекты/oled_visual/oled_visual.py\`
- **Снимок:** `.cursor/backups/20260907T092016/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260907T092016`


### 2026-09-07 09:14 — VPN /run flag reboot + mute

- **Агент:** cursor
- **Проект:** ai_assistant
- **Файлы:** \`Проекты/ai_assistant/scripts/argon-vpn-toggle.sh\`, \`Проекты/ai_assistant/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260907T091459/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260907T091459`


### 2026-09-07 09:07 — argon VPN toggle xray.service

- **Агент:** cursor
- **Проект:** ai_assistant
- **Файлы:** \`Проекты/ai_assistant/scripts/argon-vpn-toggle.sh\`, \`Проекты/ai_assistant/scripts/argon-ir-stb-remote-listener.py\`, \`Проекты/ai_assistant/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260907T090709/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260907T090709`


### 2026-09-07 09:01 — chat handoff cursor worker proxy

- **Агент:** cursor
- **Проект:** cursor-agent
- **Файлы:** \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260907T090113/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260907T090113`


### 2026-09-07 09:01 — worker proxy 10809 for region block

- **Агент:** cursor
- **Проект:** cursor-agent
- **Файлы:** \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260907T090104/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260907T090104`


### 2026-09-03 13:04 — Ещё один MUST PV18-4024: dump 130250, verify 20/20

- **Агент:** cursor
- **Проект:** Must_PV18-4024_PRO_II
- **Файлы:** \`Платы и модули/Солнечные_инверторы/Must_PV18-4024_PRO_II/CHANGELOG.md\`, \`Платы и модули/Солнечные_инверторы/Must_PV18-4024_PRO_II/factory-settings/inverter_factory_20260903_130250.txt\`, \`Платы и модули/Солнечные_инверторы/Must_PV18-4024_PRO_II/factory-settings/inverter_factory_20260903_130250.json\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260903T130449/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260903T130449`


### 2026-09-03 11:19 — Заливка рабочего профиля MUST PV18-4024, dump 20260903, verify 20/20

- **Агент:** cursor
- **Проект:** Must_PV18-4024_PRO_II
- **Файлы:** \`Платы и модули/Солнечные_инверторы/Must_PV18-4024_PRO_II/CHANGELOG.md\`, \`Платы и модули/Солнечные_инверторы/Must_PV18-4024_PRO_II/factory-settings/README.md\`, \`Платы и модули/Солнечные_инверторы/Must_PV18-4024_PRO_II/factory-settings/inverter_factory_20260903_111458.txt\`, \`Платы и модули/Солнечные_инверторы/Must_PV18-4024_PRO_II/factory-settings/inverter_factory_20260903_111458.json\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260903T111957/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260903T111957`


### 2026-09-03 10:00 — PDF 3x RW-F16 + SUN-20K схема и инструкция

- **Агент:** cursor
- **Проект:** deye-sun20k
- **Файлы:** \`Платы и модули/Солнечные_инверторы/Deye_SUN-20K-SG05LP3-EU-SM2/scripts/generate_3x_rwf16_pdf.py\`, \`Платы и модули/Солнечные_инверторы/Deye_SUN-20K-SG05LP3-EU-SM2/generated/Deye_SUN-20K_3xRW-F16_Installation_Setup_RU.pdf\`, \`Платы и модули/Солнечные_инверторы/Deye_RW-F16/generated/Deye_SUN-20K_3xRW-F16_Installation_Setup_RU.pdf\`, \`Платы и модули/Солнечные_инверторы/Deye_SUN-20K-SG05LP3-EU-SM2/TECH_SUMMARY.md\`, \`Платы и модули/Солнечные_инверторы/Deye_RW-F16/TECH_SUMMARY.md\`, \`Платы и модули/Солнечные_инверторы/Deye_RW-F16/PINOUT.md\`, \`Платы и модули/Солнечные_инверторы/README.md\`
- **Снимок:** `.cursor/backups/20260903T100009/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260903T100009`


### 2026-09-02 18:19 — H503 v4.2 build OK, releases bin, relay docs sync

- **Агент:** cursor
- **Проект:** gem-e6
- **Файлы:** \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_h503/scripts/build.sh\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_h503/src/main.cpp\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_h503/README.md\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/gem_bmc_can_emu_h503/releases/gem_bmc_can_emu_h503_v4.2.bin\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/README.md\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/notes/BMC_CAN_EMULATOR_v4_OK.md\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/notes/BMC_EMULATOR_PLAN.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260902T181918/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260902T181918`


### 2026-09-02 14:50 — Arduino Nano MCP2515 BMC CAN emu v4

- **Агент:** cursor
- **Проект:** gem_bmc_can_emu
- **Файлы:** \`Проекты/Arduino/firmware/gem_bmc_can_emu/gem_bmc_can_emu.ino\`, \`Проекты/Arduino/firmware/gem_bmc_can_emu/bmc_can_gen.h\`, \`Проекты/Arduino/firmware/gem_bmc_can_emu/README.md\`, \`Проекты/Arduino/firmware/gem_bmc_can_emu/PINOUT.md\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/firmware/README.md\`
- **Снимок:** `.cursor/backups/20260902T145023/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260902T145023`


### 2026-09-02 13:37 — BMC CAN emulator v4 подтверждён на неисправной e6, DTC нет

- **Агент:** cursor
- **Проект:** Polaris_GEM_e6_2017
- **Файлы:** \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/scripts/can-bmc-emulate.py\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/notes/BMC_CAN_EMULATOR_v4_OK.md\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/notes/CAN_BUS_MAP.md\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/notes/BMC_EMULATOR_PLAN.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260902T133711/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260902T133711`


### 2026-09-02 12:37 — CAN bus map BMC/VCM fixed 2026-09-02

- **Агент:** cursor
- **Проект:** gem-e6
- **Файлы:** \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/notes/CAN_BUS_MAP.md\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/notes/BMC_EMULATOR_PLAN.md\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/CAN_BUS.md\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/TECH_SUMMARY.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260902T123707/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260902T123707`


### 2026-08-28 13:49 — firmware_EmKit_to_Pylon_Must

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/Eltavr_firmware/A11096_can-rs485-adapter-master_vcs/firmware_EmKit_to_Pylon_Must/README.md\`, \`Проекты/Arduino/firmware/Eltavr_firmware/A11096_can-rs485-adapter-master_vcs/firmware_EmKit_to_Pylon_Must/CHANGELOG.md\`, \`Проекты/Arduino/firmware/Eltavr_firmware/A11096_can-rs485-adapter-master_vcs/firmware_EmKit_to_Pylon_Must/scripts/build-standalone.sh\`, \`Проекты/Arduino/firmware/Eltavr_firmware/A11096_can-rs485-adapter-master_vcs/firmware_EmKit_to_Pylon_Must/firmware/src/a11096vcs.c\`, \`Проекты/Arduino/firmware/Eltavr_firmware/A11096_can-rs485-adapter-master_vcs/firmware_EmKit_to_Pylon_Must/firmware/releases/firmware_EmKit_to_Pylon_Must_standalone.bin\`
- **Снимок:** `.cursor/backups/20260828T134937/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260828T134937`


### 2026-08-28 08:01 — firmware_EmKit_to_Pylon EmKit→Pylon bridge

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/Eltavr_firmware/A11096_can-rs485-adapter-master_vcs/firmware_EmKit_to_Pylon\`, \`Проекты/Arduino/firmware/Eltavr_firmware/A11096_can-rs485-adapter-master_vcs/README.md\`, \`Платы и модули/Солнечные_инверторы/Deye_SUN-6.6K-OG03LP1-EU-AM2/notes/СОВМЕСТИМОСТЬ_A11034R6.md\`, \`Проекты/Arduino/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260828T080129/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260828T080129`


### 2026-08-27 16:56 — cursorignore: open Проекты/Arduino again

- **Агент:** cursor
- **Проект:** Documents
- **Файлы:** \`.cursorignore\`
- **Снимок:** `.cursor/backups/20260827T165622/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260827T165622`


### 2026-08-25 18:38 — DHCP брони AiNET WiFi MAC→IP + apply script

- **Агент:** cursor
- **Проект:** Raspberry_Pi_3_HomePortable
- **Файлы:** \`Проекты/Raspberry_Pi_3_HomePortable/config/timecapsule/ainet-wifi-reservations.md\`, \`Проекты/Raspberry_Pi_3_HomePortable/config/timecapsule/dhcpd.ainet-wifi.fragment\`, \`Проекты/Raspberry_Pi_3_HomePortable/scripts/apply-ainet-wifi-dhcp-reservations.sh\`, \`Проекты/Raspberry_Pi_3_HomePortable/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260825T183828/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260825T183828`


### 2026-08-24 14:48 — HA fix: remove missing gpiochip0 after reboot

- **Агент:** cursor
- **Проект:** Apple_HomeKit_accessory
- **Файлы:** \`Проекты/Apple HomeKit accessory/home_assistant/docker-compose.yml\`, \`Проекты/Apple HomeKit accessory/home_assistant/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260824T144835/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260824T144835`


### 2026-08-24 14:43 — J75H write via RS485 documented

- **Агент:** cursor
- **Проект:** RS485_CAN_HAT
- **Файлы:** \`Платы и модули/RS485_CAN_HAT/ANT_BMS_J75H_RS485.md\`, \`bms-tools/README_ant_j75h_rs485.md\`
- **Снимок:** `.cursor/backups/20260824T144333/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260824T144333`


### 2026-08-24 14:34 — ANT J75H RS485 9600 зафиксировано

- **Агент:** cursor
- **Проект:** RS485_CAN_HAT
- **Файлы:** \`Платы и модули/RS485_CAN_HAT/ANT_BMS_J75H_RS485.md\`, \`Платы и модули/RS485_CAN_HAT/PINOUT.md\`, \`Платы и модули/RS485_CAN_HAT/RS485_CAN_HAT-1.md\`, \`bms-tools/README_ant_j75h_rs485.md\`, \`bms-tools/ant_bms_probe.py\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260824T143422/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260824T143422`


### 2026-08-20 09:46 — MUST PV18-4024: ещё один инвертор прошит рабочим профилем; chat/handoff обновлены

- **Агент:** cursor
- **Проект:** workspace
- **Файлы:** \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260820T094624/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260820T094624`


### 2026-08-18 16:16 — changelog/chat: открыт доступ к Платы и модули

- **Агент:** cursor
- **Проект:** workspace
- **Файлы:** \`.cursor/CHANGELOG.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260818T161622/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260818T161622`


### 2026-08-18 16:16 — открыть Платы и модули и .cursor (rules/skills/chat) в агенте; убрать из .cursorignore

- **Агент:** cursor
- **Проект:** workspace
- **Файлы:** \`.cursorignore\`
- **Снимок:** `.cursor/backups/20260818T161600/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260818T161600`


### 2026-08-18 13:06 — Vega MT X LTE: монтаж на Touareg GP переписан на все 3 CAN

- **Агент:** cursor
- **Проект:** workspace
- **Файлы:** \`Платы и модули/Vega_MT_X_LTE/INSTALL_Touareg_GP_2009_CASA.md\`, \`Платы и модули/Vega_MT_X_LTE/INSTALL_Touareg_GP_2009_CASA.html\`, \`Платы и модули/Vega_MT_X_LTE/INSTALL_Touareg_GP_2009_CASA.pdf\`, \`Платы и модули/Vega_MT_X_LTE/PINOUT.md\`, \`Платы и модули/Vega_MT_X_LTE/TECH_SUMMARY.md\`, \`Платы и модули/Vega_MT_X_LTE/download_report.json\`
- **Снимок:** `.cursor/backups/20260818T130623/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260818T130623`


### 2026-08-18 12:58 — Vega MT X LTE: монтажная инструкция оформлена в PDF

- **Агент:** cursor
- **Проект:** workspace
- **Файлы:** `Платы и модули/Vega_MT_X_LTE/INSTALL_Touareg_GP_2009_CASA.html`, `Платы и модули/Vega_MT_X_LTE/INSTALL_Touareg_GP_2009_CASA.pdf`
- **Снимок:** `.cursor/backups/20260818T125803/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260818T125803`


### 2026-08-18 12:58 — добавлен PDF монтажной инструкции Vega MT X LTE для Touareg GP 2009 CASA

- **Агент:** cursor
- **Проект:** workspace
- **Файлы:** \`Платы и модули/Vega_MT_X_LTE/INSTALL_Touareg_GP_2009_CASA.html\`, \`Платы и модули/Vega_MT_X_LTE/INSTALL_Touareg_GP_2009_CASA.pdf\`
- **Снимок:** `.cursor/backups/20260818T125818/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260818T125818`


### 2026-08-18 12:57 — Vega MT X LTE: собран модуль и инструкция для Touareg GP 2009 CASA

- **Агент:** cursor
- **Проект:** workspace
- **Файлы:** `Платы и модули/Vega_MT_X_LTE/source_url.txt`, `Платы и модули/Vega_MT_X_LTE/source_page.html`, `Платы и модули/Vega_MT_X_LTE/download_report.json`, `Платы и модули/Vega_MT_X_LTE/TECH_SUMMARY.md`, `Платы и модули/Vega_MT_X_LTE/PINOUT.md`, `Платы и модули/Vega_MT_X_LTE/INSTALL_Touareg_GP_2009_CASA.md`
- **Снимок:** `.cursor/backups/20260818T125717/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260818T125717`


### 2026-08-18 12:57 — добавлен модуль Vega_MT_X_LTE и инструкция установки для Touareg GP 2009 CASA

- **Агент:** cursor
- **Проект:** workspace
- **Файлы:** \`Платы и модули/Vega_MT_X_LTE/source_url.txt\`, \`Платы и модули/Vega_MT_X_LTE/source_page.html\`, \`Платы и модули/Vega_MT_X_LTE/download_report.json\`, \`Платы и модули/Vega_MT_X_LTE/TECH_SUMMARY.md\`, \`Платы и модули/Vega_MT_X_LTE/PINOUT.md\`, \`Платы и модули/Vega_MT_X_LTE/INSTALL_Touareg_GP_2009_CASA.md\`
- **Снимок:** `.cursor/backups/20260818T125717/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260818T125717`


### 2026-08-18 11:45 — удалён ungate: extension, ~/.ungate, UFW restore

- **Агент:** cursor
- **Проект:** workspace
- **Файлы:** \`.cursor/scripts/restore-pi5-ufw.sh\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260818T114556/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260818T114556`


### 2026-08-18 11:36 — ANT24C: одна компактная карточка для всех 13 ячеек

- **Агент:** cursor
- **Проект:** apple_homekit_accessory
- **Файлы:** \`Проекты/Apple HomeKit accessory/home_assistant/config/dashboards/ant-bms-24c.yaml\`, \`Проекты/Apple HomeKit accessory/home_assistant/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260818T113621/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260818T113621`


### 2026-08-18 11:34 — ANT24C: точный вывод ячеек и честная верификация balancer/last_cmd

- **Агент:** cursor
- **Проект:** apple_homekit_accessory
- **Файлы:** \`bms-tools/ant24c_logger.py\`, \`Проекты/Apple HomeKit accessory/home_assistant/config/dashboards/ant-bms-24c.yaml\`, \`Проекты/Apple HomeKit accessory/home_assistant/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260818T113421/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260818T113421`


### 2026-08-18 11:23 — ANT24C: точность 0.001 В и визуальная сетка gauge по 13 ячейкам

- **Агент:** cursor
- **Проект:** apple_homekit_accessory
- **Файлы:** \`Проекты/Apple HomeKit accessory/home_assistant/config/packages/ant24c.yaml\`, \`Проекты/Apple HomeKit accessory/home_assistant/config/dashboards/ant-bms-24c.yaml\`, \`Проекты/Apple HomeKit accessory/home_assistant/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260818T112346/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260818T112346`


### 2026-08-18 11:20 — ANT24C: добавлены напряжения 13 ячеек в JSON/HA/dashboard

- **Агент:** cursor
- **Проект:** apple_homekit_accessory
- **Файлы:** \`bms-tools/ant24c_logger.py\`, \`Проекты/Apple HomeKit accessory/home_assistant/config/packages/ant24c.yaml\`, \`Проекты/Apple HomeKit accessory/home_assistant/config/dashboards/ant-bms-24c.yaml\`, \`Проекты/Apple HomeKit accessory/home_assistant/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260818T112050/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260818T112050`


### 2026-08-17 16:40 — n8n удалён; дашборд Малинка 5 в Cursor Agent

- **Агент:** cursor
- **Проект:** Cursor Agent
- **Файлы:** \`Проекты/Cursor Agent/scripts/build-pi5-dash.py\`, \`Проекты/Cursor Agent/scripts/pi5-dash-refresh.service\`, \`Проекты/Cursor Agent/scripts/pi5-dash-refresh.timer\`, \`Проекты/Cursor Agent/pwa/index.html\`, \`Проекты/Cursor Agent/pwa/app.js\`, \`Проекты/Cursor Agent/pwa/sw.js\`, \`Проекты/Cursor Agent/CHANGELOG.md\`, \`Проекты/README.md\`
- **Снимок:** `.cursor/backups/20260817T164055/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260817T164055`


### 2026-08-17 15:24 — status bar Ungate show immediately

- **Агент:** cursor
- **Проект:** ungate
- **Файлы:** \`ungate/apps/extension/src/extension-controller.ts\`, \`ungate/apps/extension/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260817T152417/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260817T152417`


### 2026-08-17 15:16 — OAuth :1455 always-on + Keenetic :47821 + tunnel retry

- **Агент:** cursor
- **Проект:** ungate
- **Файлы:** \`ungate/apps/api/src/auth/openai/callback-server.ts\`, \`ungate/apps/api/src/server.ts\`, \`ungate/apps/api/src/routes/auth.ts\`, \`ungate/apps/extension/CHANGELOG.md\`, \`.cursor/scripts/restore-pi5-ufw.sh\`, \`.cursor/scripts/install-ungate-wan-portforward.sh\`
- **Снимок:** `.cursor/backups/20260817T151611/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260817T151611`


### 2026-08-17 14:45 — EmKit BMS HTTPS: TLS handshake в потоке + watchdog, чтобы сканеры не вешали :8443

- **Агент:** cursor
- **Проект:** web_config_bms
- **Файлы:** \`Проекты/web_config_bms/serve-https.py\`, \`Проекты/web_config_bms/scripts/watchdog.sh\`, \`Проекты/web_config_bms/install-pi.sh\`, \`Проекты/web_config_bms/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260817T144540/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260817T144540`


### 2026-08-17 10:51 — MUST LP16-48100 module folder + RU manual

- **Агент:** cursor
- **Проект:** solar-inverters
- **Файлы:** \`Платы и модули/Солнечные_инверторы/Must_LP16-48100\`, \`Платы и модули/Солнечные_инверторы/README.md\`, \`Платы и модули/Солнечные_инверторы/Must_PV18-4024_PRO_II/README.md\`
- **Снимок:** `.cursor/backups/20260817T105124/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260817T105124`


### 2026-08-14 16:38 — залиты lcd/bc/main без reset

- **Агент:** cursor
- **Проект:** audi_bc_pico
- **Файлы:** \`Проекты/audi_bc_pico/firmware/bc.py\`, \`Проекты/audi_bc_pico/firmware/main.py\`, \`Проекты/audi_bc_pico/scripts/upload.sh\`
- **Снимок:** `.cursor/backups/20260814T163820/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260814T163820`


### 2026-08-14 16:08 — без 5-baud, жёлтый старт, только JSON

- **Агент:** cursor
- **Проект:** audi_bc_pico
- **Файлы:** \`Проекты/audi_bc_pico/firmware/bc.py\`, \`Проекты/audi_bc_pico/firmware/main.py\`, \`Проекты/audi_bc_pico/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260814T160848/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260814T160848`


### 2026-08-14 16:06 — без машины, отладка JSON/KW1281

- **Агент:** cursor
- **Проект:** audi_bc_pico
- **Файлы:** \`Проекты/audi_bc_pico/firmware/bc.py\`, \`Проекты/audi_bc_pico/scripts/send-json.sh\`, \`Проекты/audi_bc_pico/README.md\`, \`Проекты/audi_bc_pico/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260814T160607/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260814T160607`


### 2026-08-14 16:02 — без перерисовки машины каждый кадр

- **Агент:** cursor
- **Проект:** audi_bc_pico
- **Файлы:** \`Проекты/audi_bc_pico/firmware/bc.py\`, \`Проекты/audi_bc_pico/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260814T160232/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260814T160232`


### 2026-08-14 15:54 — проброс SSH WAN :22 на Malinka 5

- **Агент:** cursor
- **Проект:** keenetic
- **Файлы:** \`.cursor/scripts/install-pi5-ssh-wan-portforward.sh\`, \`keenetic-routers.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260814T155442/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260814T155442`


### 2026-08-14 15:53 — только цифры RPM и ОЖ

- **Агент:** cursor
- **Проект:** audi_bc_pico
- **Файлы:** \`Проекты/audi_bc_pico/firmware/bc.py\`, \`Проекты/audi_bc_pico/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260814T155301/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260814T155301`


### 2026-08-14 15:49 — жёлтый RPM, красная ОЖ

- **Агент:** cursor
- **Проект:** audi_bc_pico
- **Файлы:** \`Проекты/audi_bc_pico/firmware/bc.py\`, \`Проекты/audi_bc_pico/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260814T154931/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260814T154931`


### 2026-08-14 15:49 — дашборд: fetch fallback вместо только proxy timeout

- **Агент:** cursor
- **Проект:** ungate
- **Файлы:** \`ungate/apps/web/src/shared/api.ts\`, \`ungate/apps/extension/src/dashboard.ts\`
- **Снимок:** `.cursor/backups/20260814T154905/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260814T154905`


### 2026-08-14 15:47 — крупные RPM сверху и ОЖ снизу

- **Агент:** cursor
- **Проект:** audi_bc_pico
- **Файлы:** \`Проекты/audi_bc_pico/firmware/bc.py\`, \`Проекты/audi_bc_pico/firmware/main.py\`, \`Проекты/audi_bc_pico/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260814T154754/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260814T154754`


### 2026-08-14 15:45 — крупные RPM и ОЖ

- **Агент:** cursor
- **Проект:** audi_bc_pico
- **Файлы:** \`Проекты/audi_bc_pico/firmware/bc.py\`, \`Проекты/audi_bc_pico/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260814T154523/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260814T154523`


### 2026-08-14 15:43 — обёртка cloudflared HTTP/2 — Ungate в памяти ещё без флага

- **Агент:** cursor
- **Проект:** ungate
- **Файлы:** \`ungate/scripts/cloudflared-force-http2.sh\`, \`ungate/apps/extension/src/tunnel-manager.ts\`
- **Снимок:** `.cursor/backups/20260814T154359/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260814T154359`


### 2026-08-14 15:43 — машина x0.5 по центру

- **Агент:** cursor
- **Проект:** audi_bc_pico
- **Файлы:** \`Проекты/audi_bc_pico/scripts/gen_car_rle.py\`, \`Проекты/audi_bc_pico/firmware/car0.bin\`, \`Проекты/audi_bc_pico/firmware/car1.bin\`, \`Проекты/audi_bc_pico/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260814T154304/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260814T154304`


### 2026-08-14 15:41 — машина x0.25 по центру

- **Агент:** cursor
- **Проект:** audi_bc_pico
- **Файлы:** \`Проекты/audi_bc_pico/scripts/gen_car_rle.py\`, \`Проекты/audi_bc_pico/firmware/car0.bin\`, \`Проекты/audi_bc_pico/firmware/car1.bin\`, \`Проекты/audi_bc_pico/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260814T154138/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260814T154138`


### 2026-08-14 15:38 — пусто: не грузить car.bin в RAM

- **Агент:** cursor
- **Проект:** audi_bc_pico
- **Файлы:** \`Проекты/audi_bc_pico/firmware/bc.py\`, \`Проекты/audi_bc_pico/firmware/main.py\`, \`Проекты/audi_bc_pico/firmware/car0.bin\`, \`Проекты/audi_bc_pico/firmware/car1.bin\`
- **Снимок:** `.cursor/backups/20260814T153822/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260814T153822`


### 2026-08-14 15:36 — Ungate tunnel HTTP/2 вместо QUIC

- **Агент:** cursor
- **Проект:** ungate
- **Файлы:** \`ungate/apps/extension/src/tunnel-manager.ts\`, \`ungate/scripts/tunnel/main.ts\`, \`ungate/apps/extension/tests/unit/tunnel-manager-binary-path.test.ts\`, \`ungate/apps/extension/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260814T153624/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260814T153624`


### 2026-08-14 15:33 — вид сверху A4 как 3dMFD

- **Агент:** cursor
- **Проект:** audi_bc_pico
- **Файлы:** \`Проекты/audi_bc_pico/firmware/bc.py\`, \`Проекты/audi_bc_pico/firmware/car0.bin\`, \`Проекты/audi_bc_pico/firmware/car1.bin\`, \`Проекты/audi_bc_pico/scripts/upload.sh\`, \`Проекты/audi_bc_pico/scripts/gen_car_rle.py\`, \`Проекты/audi_bc_pico/README.md\`, \`Проекты/audi_bc_pico/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260814T153351/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260814T153351`


### 2026-08-14 15:28 — UI как 3D Color MFD тахометр+ОЖ

- **Агент:** cursor
- **Проект:** audi_bc_pico
- **Файлы:** \`Проекты/audi_bc_pico/firmware/bc.py\`
- **Снимок:** `.cursor/backups/20260814T152802/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260814T152802`


### 2026-08-14 15:27 — Ungate dashboard API proxy для Remote SSH Failed to fetch

- **Агент:** cursor
- **Проект:** ungate
- **Файлы:** \`ungate/apps/web/src/shared/api.ts\`, \`ungate/apps/web/src/shared/vscode.ts\`, \`ungate/apps/extension/src/dashboard.ts\`, \`ungate/packages/shared/src/frontend.ts\`, \`ungate/apps/extension/CHANGELOG.md\`, \`ungate/apps/extension/tests/unit/dashboard-set-port.test.ts\`
- **Снимок:** `.cursor/backups/20260814T152730/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260814T152730`


### 2026-08-14 15:23 — без полосок, поворот влево 90 в буфере

- **Агент:** cursor
- **Проект:** audi_bc_pico
- **Файлы:** \`Проекты/audi_bc_pico/firmware/bc.py\`, \`Проекты/audi_bc_pico/firmware/lcd.py\`, \`Проекты/audi_bc_pico/firmware/main.py\`
- **Снимок:** `.cursor/backups/20260814T152314/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260814T152314`


### 2026-08-14 15:19 — явный reset после заливки, полоски затем БК

- **Агент:** cursor
- **Проект:** audi_bc_pico
- **Файлы:** \`Проекты/audi_bc_pico/firmware/main.py\`, \`Проекты/audi_bc_pico/firmware/lcd.py\`, \`Проекты/audi_bc_pico/firmware/bc.py\`, \`Проекты/audi_bc_pico/scripts/upload.sh\`
- **Снимок:** `.cursor/backups/20260814T151912/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260814T151912`


### 2026-08-14 15:16 — БК на рабочем LCD RPM+ОЖ

- **Агент:** cursor
- **Проект:** audi_bc_pico
- **Файлы:** \`Проекты/audi_bc_pico/firmware/bc.py\`, \`Проекты/audi_bc_pico/firmware/main.py\`
- **Снимок:** `.cursor/backups/20260814T151616/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260814T151616`


### 2026-08-14 15:14 — тач отключён, только полоски

- **Агент:** cursor
- **Проект:** audi_bc_pico
- **Файлы:** \`Проекты/audi_bc_pico/firmware/lcd.py\`
- **Снимок:** `.cursor/backups/20260814T151449/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260814T151449`


### 2026-08-14 15:11 — тест экрана цветные полоски Waveshare

- **Агент:** cursor
- **Проект:** audi_bc_pico
- **Файлы:** \`Проекты/audi_bc_pico/firmware/main.py\`
- **Снимок:** `.cursor/backups/20260814T151134/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260814T151134`


### 2026-08-14 15:08 — возврат первого рабочего LCD show_up/show_down

- **Агент:** cursor
- **Проект:** audi_bc_pico
- **Файлы:** \`Проекты/audi_bc_pico/firmware/lcd.py\`, \`Проекты/audi_bc_pico/firmware/bc.py\`, \`Проекты/audi_bc_pico/firmware/main.py\`
- **Снимок:** `.cursor/backups/20260814T150858/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260814T150858`


### 2026-08-14 15:06 — LCD 16-bit Waveshare C 0x28

- **Агент:** cursor
- **Проект:** audi_bc_pico
- **Файлы:** \`Проекты/audi_bc_pico/firmware/lcd.py\`, \`Проекты/audi_bc_pico/firmware/bc.py\`
- **Снимок:** `.cursor/backups/20260814T150648/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260814T150648`


### 2026-08-14 15:01 — LCD Waveshare init + UF2 из BOOTSEL, красный тест

- **Агент:** cursor
- **Проект:** audi_bc_pico
- **Файлы:** \`Проекты/audi_bc_pico/firmware/lcd.py\`, \`Проекты/audi_bc_pico/firmware/main.py\`, \`Проекты/audi_bc_pico/firmware/bc.py\`
- **Снимок:** `.cursor/backups/20260814T150118/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260814T150118`


### 2026-08-14 14:57 — починен сброс USB после первого кадра

- **Агент:** cursor
- **Проект:** audi_bc_pico
- **Файлы:** \`Проекты/audi_bc_pico/firmware/bc.py\`, \`Проекты/audi_bc_pico/firmware/lcd.py\`, \`Проекты/audi_bc_pico/firmware/kline.py\`
- **Снимок:** `.cursor/backups/20260814T145712/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260814T145712`


### 2026-08-14 14:51 — убрано демо, только живые RPM/ОЖ

- **Агент:** cursor
- **Проект:** audi_bc_pico
- **Файлы:** \`Проекты/audi_bc_pico/firmware/bc.py\`, \`Проекты/audi_bc_pico/README.md\`, \`Проекты/audi_bc_pico/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260814T145112/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260814T145112`


### 2026-08-14 14:49 — портрет 320x480 обороты и ОЖ группа 1

- **Агент:** cursor
- **Проект:** audi_bc_pico
- **Файлы:** \`Проекты/audi_bc_pico/firmware/lcd.py\`, \`Проекты/audi_bc_pico/firmware/bc.py\`, \`Проекты/audi_bc_pico/firmware/kline.py\`, \`Проекты/audi_bc_pico/README.md\`, \`Проекты/audi_bc_pico/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260814T144950/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260814T144950`


### 2026-08-14 14:43 — демо кириллица K-line UART0 без большого framebuf

- **Агент:** cursor
- **Проект:** audi_bc_pico
- **Файлы:** \`Проекты/audi_bc_pico/firmware/lcd.py\`, \`Проекты/audi_bc_pico/firmware/bc.py\`, \`Проекты/audi_bc_pico/firmware/kline.py\`, \`Проекты/audi_bc_pico/firmware/main.py\`, \`Проекты/audi_bc_pico/firmware/font8.py\`, \`Проекты/audi_bc_pico/scripts/upload.sh\`, \`Проекты/audi_bc_pico/README.md\`, \`Проекты/audi_bc_pico/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260814T144328/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260814T144328`


### 2026-08-14 14:30 — БК Audi A4 B5 на Pico-Eval-Board DEMO+JSON UART

- **Агент:** cursor
- **Проект:** audi_bc_pico
- **Файлы:** \`Проекты/audi_bc_pico/firmware\`, \`Проекты/audi_bc_pico/scripts\`, \`Проекты/audi_bc_pico/README.md\`, \`Проекты/audi_bc_pico/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260814T143016/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260814T143016`


### 2026-08-14 14:16 — Модуль Waveshare Pico-Eval-Board: схема, демо, PINOUT, TECH_SUMMARY

- **Агент:** cursor
- **Проект:** Pico-Eval-Board
- **Файлы:** \`Платы и модули/Pico-Eval-Board\`, \`.cursor/rules/module-docs-priority.mdc\`
- **Снимок:** `.cursor/backups/20260814T141621/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260814T141621`


### 2026-08-13 16:55 — холст: сервисы Pi 5

- **Агент:** cursor
- **Проект:** n8n
- **Файлы:** \`Проекты/n8n/dashboard/build-pi5-dash.py\`
- **Снимок:** `.cursor/backups/20260813T165548/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260813T165548`


### 2026-08-13 16:52 — холст дашборда: все Google-связи

- **Агент:** cursor
- **Проект:** n8n
- **Файлы:** \`Проекты/n8n/CHANGELOG.md\`, \`.cursor/chat.md\`
- **Снимок:** `.cursor/backups/20260813T165211/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260813T165211`


### 2026-08-13 16:48 — архив 11 сценариев, один дашборд

- **Агент:** cursor
- **Проект:** n8n
- **Файлы:** \`Проекты/n8n/dashboard/build-pi5-dash.py\`, \`Проекты/n8n/README.md\`, \`Проекты/n8n/CHANGELOG.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260813T164855/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260813T164855`


### 2026-08-13 16:46 — дашборд Pi 5: webhook + PWA вкладка + таймер снимка

- **Агент:** cursor
- **Проект:** n8n
- **Файлы:** \`Проекты/n8n/dashboard/build-pi5-dash.py\`, \`Проекты/n8n/workflows/pi5-dashboard.js\`, \`Проекты/n8n/README.md\`, \`Проекты/n8n/CHANGELOG.md\`, \`Проекты/Cursor Agent/api/sites_proxy.py\`, \`Проекты/Cursor Agent/pwa/sw.js\`, \`Проекты/Cursor Agent/pwa/app.js\`, \`Проекты/Cursor Agent/pwa/index.html\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260813T164638/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260813T164638`


### 2026-08-13 16:26 — n8n: карта всех Google-связей, просмотр таблиц и папок

- **Агент:** cursor
- **Проект:** n8n
- **Файлы:** \`Проекты/n8n/README.md\`, \`Проекты/n8n/CHANGELOG.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260813T162648/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260813T162648`


### 2026-08-13 16:22 — n8n Google: Sheets/Drive/Gmail сценарии коммуналка и UPS

- **Агент:** cursor
- **Проект:** n8n
- **Файлы:** \`Проекты/n8n/README.md\`, \`Проекты/n8n/CHANGELOG.md\`, \`Проекты/n8n/workflows/ups-production-overview.js\`, \`Проекты/n8n/workflows/komunalka-drive-folders.js\`, \`Проекты/n8n/workflows/komunalka-gmail-pdf.js\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260813T162254/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260813T162254`


### 2026-08-13 16:13 — WAN HTTPS n8n :5679 + Keenetic

- **Агент:** cursor
- **Проект:** n8n
- **Файлы:** \`Проекты/n8n/docker-compose.yml\`, \`Проекты/n8n/nginx/n8n.conf\`, \`Проекты/n8n/README.md\`, \`Проекты/n8n/CHANGELOG.md\`, \`Проекты/n8n/.env.example\`, \`.cursor/scripts/install-n8n-wan-portforward.sh\`, \`.cursor/scripts/restore-pi5-ufw.sh\`, \`Проекты/Cursor Agent/api/sites_proxy.py\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260813T161355/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260813T161355`


### 2026-08-13 16:08 — n8n во вкладке PWA Сайты

- **Агент:** cursor
- **Проект:** Cursor Agent
- **Файлы:** \`Проекты/Cursor Agent/api/sites_proxy.py\`, \`Проекты/Cursor Agent/pwa/app.js\`, \`Проекты/Cursor Agent/pwa/index.html\`, \`Проекты/Cursor Agent/pwa/sw.js\`, \`Проекты/Cursor Agent/CHANGELOG.md\`, \`Проекты/n8n/README.md\`, \`Проекты/n8n/CHANGELOG.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260813T160836/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260813T160836`


### 2026-08-13 16:04 — Cursor MCP подключён к n8n

- **Агент:** cursor
- **Проект:** n8n
- **Файлы:** \`Проекты/n8n/README.md\`, \`Проекты/n8n/CHANGELOG.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`, \`.cursor/GOOGLE_SERVICES.md\`
- **Снимок:** `.cursor/backups/20260813T160425/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260813T160425`


### 2026-08-13 15:57 — Установлен self-hosted n8n Docker на Pi 5, порт 5678

- **Агент:** cursor
- **Проект:** n8n
- **Файлы:** \`Проекты/n8n/docker-compose.yml\`, \`Проекты/n8n/README.md\`, \`Проекты/n8n/CHANGELOG.md\`, \`Проекты/n8n/.env.example\`, \`Проекты/README.md\`, \`.cursor/scripts/restore-pi5-ufw.sh\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260813T155712/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260813T155712`


### 2026-08-09 17:45 — BC ECU minimal docs

- **Агент:** cursor
- **Проект:** Audi_A4_B5_ECU
- **Файлы:** \`.cursor/chat.md\`
- **Снимок:** `.cursor/backups/20260809T174510/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260809T174510`


### 2026-08-09 17:26 — SIMOS real groups map

- **Агент:** cursor
- **Проект:** Audi_A4_B5_ECU
- **Файлы:** \`Платы и модули/Audi_A4_B5_ECU_AHL_3B0_907_557_B/SIMOS_GROUPS_REAL.md\`, \`Платы и модули/Audi_A4_B5_ECU_AHL_3B0_907_557_B/TECH_SUMMARY.md\`
- **Снимок:** `.cursor/backups/20260809T172619/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260809T172619`


### 2026-08-09 17:15 — БК freeze: chat/handoff + docs pointer

- **Агент:** cursor
- **Проект:** cluster_pi
- **Файлы:** \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260809T171513/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260809T171513`


### 2026-08-09 16:40 — БК engine_cl docs

- **Агент:** cursor
- **Проект:** Audi_A4_B5_ECU
- **Файлы:** \`Платы и модули/Audi_A4_B5_ECU_AHL_3B0_907_557_B/TECH_SUMMARY.md\`, \`.cursor/chat.md\`
- **Снимок:** `.cursor/backups/20260809T164000/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260809T164000`


### 2026-08-09 16:10 — ЭБУ 9600 SIMOS статус

- **Агент:** cursor
- **Проект:** Audi_A4_B5_ECU
- **Файлы:** \`Платы и модули/Audi_A4_B5_ECU_AHL_3B0_907_557_B/TECH_SUMMARY.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260809T161055/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260809T161055`


### 2026-08-09 13:22 — FIS MFA 14.1 handoff notes

- **Агент:** cursor
- **Проект:** cluster_pi
- **Файлы:** \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260809T132259/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260809T132259`


### 2026-08-09 12:40 — завод АКПП подтверждено владельцем

- **Агент:** cursor
- **Проект:** audi-ecu-ahl
- **Файлы:** \`Платы и модули/Audi_A4_B5_ECU_AHL_3B0_907_557_B/TECH_SUMMARY.md\`, \`.cursor/data/audi_a4_vehicle_profile.yaml\`
- **Снимок:** `.cursor/backups/20260809T124059/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260809T124059`


### 2026-08-09 01:31 — вода полный обход ЛК

- **Агент:** cursor
- **Проект:** komunalka
- **Файлы:** \`Проекты/komunalka/scripts/voda-full-export.mjs\`, \`Проекты/komunalka/scripts/monthly-drive-sync.sh\`, \`Проекты/komunalka/DRIVE_SYNC.md\`, \`Проекты/komunalka/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260809T013151/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260809T013151`


### 2026-08-09 01:11 — ежемесячные чеки и показания

- **Агент:** cursor
- **Проект:** komunalka
- **Файлы:** \`Проекты/komunalka/DRIVE_SYNC.md\`, \`Проекты/komunalka/scripts/monthly-drive-sync.sh\`, \`Проекты/komunalka/scripts/install-monthly-drive-sync-timer.sh\`, \`Проекты/komunalka/CHANGELOG.md\`, \`.cursor/rules/komunalka-drive-monthly.mdc\`
- **Снимок:** `.cursor/backups/20260809T011141/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260809T011141`


### 2026-08-09 01:07 — корень Drive без файлов

- **Агент:** cursor
- **Проект:** komunalka
- **Файлы:** \`Проекты/komunalka/scripts/drive-lib.mjs\`, \`Проекты/komunalka/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260809T010738/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260809T010738`


### 2026-08-09 01:06 — без счётчика без CSV-сводки

- **Агент:** cursor
- **Проект:** komunalka
- **Файлы:** \`Проекты/komunalka/scripts/drive-lib.mjs\`, \`Проекты/komunalka/scripts/export-all-services-to-drive.mjs\`, \`Проекты/komunalka/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260809T010643/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260809T010643`


### 2026-08-09 01:04 — вода и счётчики: единицы расхода

- **Агент:** cursor
- **Проект:** komunalka
- **Файлы:** \`Проекты/komunalka/scripts/drive-lib.mjs\`, \`Проекты/komunalka/scripts/export-all-services-to-drive.mjs\`, \`Проекты/komunalka/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260809T010459/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260809T010459`


### 2026-08-09 01:02 — газ CSV м³ расход

- **Агент:** cursor
- **Проект:** komunalka
- **Файлы:** \`Проекты/komunalka/scripts/drive-lib.mjs\`, \`Проекты/komunalka/scripts/export-all-services-to-drive.mjs\`, \`Проекты/komunalka/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260809T010248/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260809T010248`


### 2026-08-09 00:23 — export all services to Drive

- **Агент:** cursor
- **Проект:** komunalka
- **Файлы:** \`Проекты/komunalka/scripts/export-all-services-to-drive.mjs\`, \`Проекты/komunalka/scripts/drive-lib.mjs\`, \`Проекты/komunalka/CHANGELOG.md\`, \`Проекты/komunalka/.gitignore\`
- **Снимок:** `.cursor/backups/20260809T002330/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260809T002330`


### 2026-08-07 19:44 — БК 5″ полный функционал UI

- **Агент:** cursor
- **Проект:** cluster_pi
- **Файлы:** \`.cursor/chat.md\`, \`.cursor/data/bc_full_5inch.png\`
- **Снимок:** `.cursor/backups/20260807T194450/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260807T194450`


### 2026-08-07 19:31 — БК: ускорен опрос K-line

- **Агент:** cursor
- **Проект:** cluster_pi
- **Файлы:** \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260807T193106/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260807T193106`


### 2026-08-07 18:22 — режим QR decode script

- **Агент:** cursor
- **Проект:** LiFePO4_Cell_QR_Decoder
- **Файлы:** \`Платы и модули/LiFePO4_Cell_QR_Decoder/scripts/decode_cell_qr.py\`, \`Платы и модули/LiFePO4_Cell_QR_Decoder/README.md\`, \`Платы и модули/LiFePO4_Cell_QR_Decoder/TECH_SUMMARY.md\`
- **Снимок:** `.cursor/backups/20260807T182208/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260807T182208`


### 2026-08-07 18:17 — QR decoders + decode 04QCB72 LF230

- **Агент:** cursor
- **Проект:** LiFePO4_Cell_QR_Decoder
- **Файлы:** \`Платы и модули/LiFePO4_Cell_QR_Decoder\`
- **Снимок:** `.cursor/backups/20260807T181719/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260807T181719`


### 2026-08-06 16:47 — расшифровка ошибок EZGO на русском

- **Агент:** cursor
- **Проект:** EZGO_Club_Car
- **Файлы:** \`Платы и модули/Электрокары/EZGO_Club_Car/notes/FAULT_CODES_EXTRACT.md\`, \`Платы и модули/Электрокары/EZGO_Club_Car/FAULT_CODES.md\`
- **Снимок:** `.cursor/backups/20260806T164721/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260806T164721`


### 2026-08-06 16:45 — доп мануалы и схемы wiring

- **Агент:** cursor
- **Проект:** EZGO_Club_Car
- **Файлы:** \`Платы и модули/Электрокары/EZGO_Club_Car/WIRING_REFERENCE.md\`, \`Платы и модули/Электрокары/EZGO_Club_Car/TECH_SUMMARY.md\`, \`Платы и модули/Электрокары/EZGO_Club_Car/downloads\`, \`Платы и модули/Электрокары/EZGO_Club_Car/pic/wiring\`, \`Платы и модули/Электрокары/EZGO_Club_Car/pic/parts\`
- **Снимок:** `.cursor/backups/20260806T164530/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260806T164530`


### 2026-08-06 16:17 — Снимки настроек i.Solar + скрипт fetch

- **Агент:** cursor
- **Проект:** SILA_VM_II_Premium_Plus_6.2K
- **Файлы:** \`Платы и модули/Солнечные_инверторы/SILA_VM_II_Premium_Plus_6.2K/settings\`, \`Платы и модули/Солнечные_инверторы/SILA_VM_II_Premium_Plus_6.2K/РУКОВОДСТВО_RU.md\`
- **Снимок:** `.cursor/backups/20260806T161728/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260806T161728`


### 2026-08-06 13:49 — Новая папка SILA VM II Premium+ 6.2K, EN мануалы, РУКОВОДСТВО_RU

- **Агент:** cursor
- **Проект:** SILA_VM_II_Premium_Plus_6.2K
- **Файлы:** \`Платы и модули/Солнечные_инверторы/SILA_VM_II_Premium_Plus_6.2K\`, \`Платы и модули/Солнечные_инверторы/README.md\`, \`Платы и модули/Солнечные_инверторы/Инверторы_сводка_токи_заряда/TECH_SUMMARY.md\`
- **Снимок:** `.cursor/backups/20260806T134929/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260806T134929`


### 2026-08-06 12:27 — Переименование папки Deye_Inverter → Deye_SUN-6.6K-OG03LP1-EU-AM2

- **Агент:** cursor
- **Проект:** Deye_SUN-6.6K-OG03LP1-EU-AM2
- **Файлы:** \`Платы и модули/Солнечные_инверторы/README.md\`, \`Платы и модули/Солнечные_инверторы/Deye_SUN-6.6K-OG03LP1-EU-AM2/TECH_SUMMARY.md\`
- **Снимок:** `.cursor/backups/20260806T122710/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260806T122710`


### 2026-08-06 12:26 — Только 6.6K; РУКОВОДСТВО_RU; чужие PDF удалены

- **Агент:** cursor
- **Проект:** Deye_Inverter
- **Файлы:** \`Платы и модули/Солнечные_инверторы/Deye_Inverter/РУКОВОДСТВО_RU.md\`, \`Платы и модули/Солнечные_инверторы/Deye_Inverter/TECH_SUMMARY.md\`, \`Платы и модули/Солнечные_инверторы/Deye_Inverter/PINOUT.md\`, \`Платы и модули/Солнечные_инверторы/Deye_Inverter/download_report.json\`, \`Платы и модули/Солнечные_инверторы/README.md\`
- **Снимок:** `.cursor/backups/20260806T122610/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260806T122610`


### 2026-08-06 12:23 — Модель пользователя SUN-6.6K-OG03LP1-EU-AM2; TECH/PINOUT/сводка токов

- **Агент:** cursor
- **Проект:** Deye_Inverter
- **Файлы:** \`Платы и модули/Солнечные_инверторы/Deye_Inverter/TECH_SUMMARY.md\`, \`Платы и модули/Солнечные_инверторы/Deye_Inverter/PINOUT.md\`, \`Платы и модули/Солнечные_инверторы/Инверторы_сводка_токи_заряда/TECH_SUMMARY.md\`
- **Снимок:** `.cursor/backups/20260806T122355/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260806T122355`


### 2026-08-06 12:21 — FAULT_CODES шпаргалка миганий ST Shuttle

- **Агент:** cursor
- **Проект:** EZGO_Club_Car
- **Файлы:** \`Платы и модули/Электрокары/EZGO_Club_Car/FAULT_CODES.md\`
- **Снимок:** `.cursor/backups/20260806T122120/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260806T122120`


### 2026-08-06 12:11 — шпаргалка ошибок GEM e6

- **Агент:** cursor
- **Проект:** Polaris_GEM_e6_2017
- **Файлы:** \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/FAULT_CODES.md\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/notes/DTC_FULL_TABLE.md\`, \`Платы и модули/Электрокары/Polaris_GEM_e6_2017/notes/CHARGING_STATION_LED.md\`
- **Снимок:** `.cursor/backups/20260806T121131/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260806T121131`


### 2026-08-06 11:58 — объединение инверторов в Солнечные_инверторы

- **Агент:** cursor
- **Проект:** Солнечные_инверторы
- **Файлы:** \`Платы и модули/Deye_Inverter\`, \`Платы и модули/Must_PH1100_12kW\`, \`Платы и модули/Must_PV18-4024_PRO_II\`, \`Платы и модули/Must_PV18-8048_PRO_II\`, \`Платы и модули/Adion_Expert_6kW_Twin\`, \`Платы и модули/Инверторы_сводка_токи_заряда\`
- **Снимок:** `.cursor/backups/20260806T115804/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260806T115804`


### 2026-08-06 11:57 — README индекс электрокаров

- **Агент:** cursor
- **Проект:** Электрокары
- **Файлы:** \`Платы и модули/Электрокары/README.md\`
- **Снимок:** `.cursor/backups/20260806T115710/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260806T115710`


### 2026-08-06 11:55 — объединение GEM+EZGO в Платы и модули/Электрокары

- **Агент:** cursor
- **Проект:** Электрокары
- **Файлы:** \`Платы и модули/Polaris_GEM_e6_2017\`, \`Платы и модули/EZGO_Club_Car\`, \`Платы и модули\`
- **Снимок:** `.cursor/backups/20260806T115540/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260806T115540`


### 2026-08-06 11:53 — новая папка EZGO/Club Car + мануал ST Shuttle из бэкапа GEM

- **Агент:** cursor
- **Проект:** EZGO_Club_Car
- **Файлы:** \`Платы и модули/EZGO_Club_Car\`
- **Снимок:** `.cursor/backups/20260806T115305/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260806T115305`


### 2026-08-06 10:43 — удалить VCM 3стр (есть в SM 9940314)

- **Агент:** cursor
- **Проект:** Polaris_GEM_e6_2017
- **Файлы:** \`Платы и модули/Polaris_GEM_e6_2017/downloads/GEM_VCM_Diagram_2016-2022.pdf\`, \`Платы и модули/Polaris_GEM_e6_2017/pic/vcm_diagram_p1.png\`, \`Платы и модули/Polaris_GEM_e6_2017/TECH_SUMMARY.md\`, \`Платы и модули/Polaris_GEM_e6_2017/PINOUT.md\`, \`Платы и модули/Polaris_GEM_e6_2017/download_report.json\`
- **Снимок:** `.cursor/backups/20260806T104341/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260806T104341`


### 2026-08-06 10:40 — Brandfolder: SM 2016-2023 + схемы

- **Агент:** cursor
- **Проект:** Polaris_GEM_e6_2017
- **Файлы:** \`Платы и модули/Polaris_GEM_e6_2017/TECH_SUMMARY.md\`, \`Платы и модули/Polaris_GEM_e6_2017/download_report.json\`, \`Платы и модули/Polaris_GEM_e6_2017/notes/brandfolder_findings.md\`
- **Снимок:** `.cursor/backups/20260806T104029/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260806T104029`


### 2026-08-06 10:25 — порядок: убрать дубли PDF и чужой E-Z-GO

- **Агент:** cursor
- **Проект:** Polaris_GEM_e6_2017
- **Файлы:** \`Платы и модули/Polaris_GEM_e6_2017/downloads\`, \`Платы и модули/Polaris_GEM_e6_2017/TECH_SUMMARY.md\`, \`Платы и модули/Polaris_GEM_e6_2017/source_url.txt\`, \`Платы и модули/Polaris_GEM_e6_2017/notes\`
- **Снимок:** `.cursor/backups/20260806T102501/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260806T102501`


### 2026-08-06 09:44 — VCM wiring Scribd extract

- **Агент:** cursor
- **Проект:** Polaris_GEM_e6_2017
- **Файлы:** \`Платы и модули/Polaris_GEM_e6_2017/VCM_WIRING_2016-2022.md\`
- **Снимок:** `.cursor/backups/20260806T094423/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260806T094423`


### 2026-08-06 09:44 — VCM wiring 2016-2022 from Scribd

- **Агент:** cursor
- **Проект:** Polaris_GEM_e6_2017
- **Файлы:** \`Платы и модули/Polaris_GEM_e6_2017/ЭЛЕКТРОСХЕМА.md\`, \`Платы и модули/Polaris_GEM_e6_2017/source_url.txt\`
- **Снимок:** `.cursor/backups/20260806T094407/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260806T094407`


### 2026-08-06 09:13 — Deye OG03: структура папки, EN manual, RU SolarCrown, TECH_SUMMARY

- **Агент:** cursor
- **Проект:** Deye_Inverter
- **Файлы:** \`Платы и модули/Deye_Inverter\`
- **Снимок:** `.cursor/backups/20260806T091302/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260806T091302`


### 2026-08-04 16:09 — HA Обзор: убраны битые ESP Camera, график CPU на overview

- **Агент:** cursor
- **Проект:** Apple HomeKit accessory
- **Файлы:** \`Проекты/Apple HomeKit accessory/home_assistant/config/configuration.yaml\`, \`Проекты/Apple HomeKit accessory/home_assistant/CHANGELOG.md\`, \`Проекты/Apple HomeKit accessory/home_assistant/config/.storage/lovelace.lovelace\`
- **Снимок:** `.cursor/backups/20260804T160908/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260804T160908`


### 2026-08-04 15:58 — Pi5 HA CPU temp: timer вместо сломанного cron с пробелами

- **Агент:** cursor
- **Проект:** Apple HomeKit accessory
- **Файлы:** \`Проекты/Apple HomeKit accessory/home_assistant/scripts/publish_cpu_temp.sh\`, \`Проекты/Apple HomeKit accessory/home_assistant/scripts/publish_pi5_host_status.sh\`, \`Проекты/Apple HomeKit accessory/home_assistant/scripts/install-pi5-ha-host-status.sh\`, \`Проекты/Apple HomeKit accessory/home_assistant/scripts/pi5-ha-cpu-temp.service\`, \`Проекты/Apple HomeKit accessory/home_assistant/scripts/pi5-ha-cpu-temp.timer\`, \`Проекты/Apple HomeKit accessory/home_assistant/config/configuration.yaml\`, \`Проекты/Apple HomeKit accessory/home_assistant/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260804T155804/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260804T155804`


### 2026-08-04 15:52 — HA Sites: /auth escape + Location rewrite + shim

- **Агент:** cursor
- **Проект:** Cursor Agent
- **Файлы:** \`Проекты/Cursor Agent/api/sites_proxy.py\`, \`Проекты/Cursor Agent/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260804T155236/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260804T155236`


### 2026-08-04 15:49 — edm-web после reboot: убран Documents.mount, Restart=always

- **Агент:** cursor
- **Проект:** EDM
- **Файлы:** \`Проекты/EDM/scripts/edm-web.service\`, \`Проекты/EDM/CHANGELOG.md\`, \`.cursor/scripts/fix-documents-paths.sh\`
- **Снимок:** `.cursor/backups/20260804T154901/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260804T154901`


### 2026-08-04 15:14 — схемы wiring JPG + WIRING_PINOUT

- **Агент:** cursor
- **Проект:** Polaris_GEM_e6_2017
- **Файлы:** \`Платы и модули/Polaris_GEM_e6_2017/ЭЛЕКТРОСХЕМА.md\`, \`Платы и модули/Polaris_GEM_e6_2017/WIRING_PINOUT.md\`, \`Платы и модули/Polaris_GEM_e6_2017/downloads/wiring\`
- **Снимок:** `.cursor/backups/20260804T151406/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260804T151406`


### 2026-08-04 15:02 — папка GEM + ЭЛЕКТРОСХЕМА + скрипты скачивания

- **Агент:** cursor
- **Проект:** Polaris_GEM_e6_2017
- **Файлы:** \`Платы и модули/Polaris_GEM_e6_2017/ЭЛЕКТРОСХЕМА.md\`, \`Платы и модули/Polaris_GEM_e6_2017/TECH_SUMMARY.md\`, \`Платы и модули/Polaris_GEM_e6_2017/scripts/download-key-pages.py\`, \`Платы и модули/Polaris_GEM_e6_2017/scripts/download-electrical.sh\`, \`Платы и модули/Polaris_GEM_e6_2017/scripts/download-pages.py\`, \`Платы и модули/Polaris_GEM_e6_2017/source_url.txt\`
- **Снимок:** `.cursor/backups/20260804T150258/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260804T150258`


### 2026-08-03 18:29 — google-oauth phone page

- **Агент:** cursor
- **Проект:** Cursor Agent
- **Файлы:** \`Проекты/Cursor Agent/api/google_oauth_phone.py\`, \`Проекты/Cursor Agent/api/mvp_app.py\`
- **Снимок:** `.cursor/backups/20260803T182914/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260803T182914`


### 2026-08-03 18:05 — Переименование Инструкции PTV → Инструкции Эльтавр

- **Агент:** cursor
- **Проект:** instructions-eltavr
- **Файлы:** \`Инструкции Эльтавр/README.md\`, \`Инструкции для сервиса Эльтавр/README.md\`
- **Снимок:** `.cursor/backups/20260803T180559/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260803T180559`


### 2026-08-03 18:05 — Папка Инструкции PTV

- **Агент:** cursor
- **Проект:** instructions-ptv
- **Файлы:** \`Инструкции PTV/README.md\`, \`Инструкции PTV/Диагностика_нет_данных_на_мониторе_Як_Дилижанс.html\`, \`Инструкции PTV/downloads/Диагностика_нет_данных_на_мониторе_Як_Дилижанс.pdf\`, \`Инструкции для сервиса Эльтавр/README.md\`
- **Снимок:** `.cursor/backups/20260803T180532/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260803T180532`


### 2026-08-01 17:35 — клиент appletv в 3x-ui + vpn-guide

- **Агент:** cursor
- **Проект:** vpn
- **Файлы:** \`vpn-guide.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260801T173540/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260801T173540`


### 2026-07-31 10:52 — JIKONG_BMS project scaffold

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/JIKONG_BMS\`, \`Проекты/Arduino/firmware/ANT_BMS/PROTOCOL_JK_BMS.md\`, \`Проекты/Arduino/firmware/ANT_BMS/README.md\`, \`Проекты/Arduino/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260731T105204/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260731T105204`


### 2026-07-29 16:08 — заряд с сети Vbatt

- **Агент:** cursor
- **Проект:** Must_PH1100_12kW
- **Файлы:** \`Платы и модули/Must_PH1100_12kW/notes/GRID_MODE_КРЫМ.md\`
- **Снимок:** `.cursor/backups/20260729T160805/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260729T160805`


### 2026-07-27 20:39 — Kali 5inch HDMI XPT2046 docs

- **Агент:** cursor
- **Проект:** modules
- **Файлы:** \`Платы и модули/HDMI_5inch_800x480_XPT2046/TECH_SUMMARY.md\`, \`Платы и модули/HDMI_5inch_800x480_XPT2046/PINOUT.md\`
- **Снимок:** `.cursor/backups/20260727T203937/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260727T203937`


### 2026-07-25 13:36 — новый модуль MUST PV18-4024 PRO II

- **Агент:** cursor
- **Проект:** Must_PV18-4024
- **Файлы:** \`Платы и модули/Must_PV18-4024_PRO_II\`
- **Снимок:** `.cursor/backups/20260725T133636/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260725T133636`


### 2026-07-23 16:01 — обновлён рабочий дамп после LCD

- **Агент:** cursor
- **Проект:** Adion_Expert_6kW_Twin
- **Файлы:** \`Платы и модули/Adion_Expert_6kW_Twin/applied-settings/inverter_working.txt\`
- **Снимок:** `.cursor/backups/20260723T160151/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260723T160151`


### 2026-07-23 13:34 — Adion_Expert_6kW_Twin module

- **Агент:** cursor
- **Проект:** modules
- **Файлы:** \`Платы и модули/Adion_Expert_6kW_Twin\`
- **Снимок:** `.cursor/backups/20260723T133444/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260723T133444`


### 2026-07-16 16:02 — ANT_LCD hide T1/T2 pages

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/ANT_LCD/lib/OledSsd1306/OledSsd1306Display.cpp\`
- **Снимок:** `.cursor/backups/20260716T160234/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260716T160234`


### 2026-07-16 15:40 — ANT_LCD degree C on temp pages

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/ANT_LCD/lib/OledSsd1306/OledSsd1306Display.cpp\`, \`Проекты/Arduino/firmware/ANT_LCD/lib/OledSsd1306/OledSsd1306Display.h\`
- **Снимок:** `.cursor/backups/20260716T154029/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260716T154029`


### 2026-07-16 15:38 — ANT_LCD page2 vertical center

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/ANT_LCD/lib/OledSsd1306/OledSsd1306Display.cpp\`
- **Снимок:** `.cursor/backups/20260716T153846/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260716T153846`


### 2026-07-16 15:35 — ANT_LCD runtime load current only

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/ANT_LCD/lib/AntBmsCore/AntBmsProtocol.cpp\`, \`Проекты/Arduino/firmware/ANT_LCD/lib/OledSsd1306/OledSsd1306Display.cpp\`
- **Снимок:** `.cursor/backups/20260716T153517/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260716T153517`


### 2026-07-16 15:33 — ANT_LCD runtime Physics_AH/I

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/ANT_LCD/lib/AntBmsCore/AntBmsProtocol.cpp\`
- **Снимок:** `.cursor/backups/20260716T153324/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260716T153324`


### 2026-07-16 15:25 — ANT_LCD vertical bat on page2

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/ANT_LCD/lib/OledSsd1306/OledSsd1306Display.cpp\`, \`Проекты/Arduino/firmware/ANT_LCD/lib/OledSsd1306/OledSsd1306Display.h\`
- **Снимок:** `.cursor/backups/20260716T152530/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260716T152530`


### 2026-07-16 14:44 — ANT_LCD remove SOC page

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/ANT_LCD/lib/OledSsd1306/OledSsd1306Display.cpp\`, \`Проекты/Arduino/firmware/ANT_LCD/lib/OledSsd1306/OledSsd1306Display.h\`
- **Снимок:** `.cursor/backups/20260716T144456/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260716T144456`


### 2026-07-16 14:35 — ANT_LCD SOC on V+I page text

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/ANT_LCD/lib/OledSsd1306/OledSsd1306Display.cpp\`
- **Снимок:** `.cursor/backups/20260716T143551/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260716T143551`


### 2026-07-16 14:32 — ANT_LCD vertical batteries

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/ANT_LCD/lib/OledSsd1306/OledSsd1306Display.cpp\`
- **Снимок:** `.cursor/backups/20260716T143231/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260716T143231`


### 2026-07-16 14:29 — ANT_LCD nicer battery icon

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/ANT_LCD/lib/OledSsd1306/OledSsd1306Display.cpp\`, \`Проекты/Arduino/firmware/ANT_LCD/lib/OledSsd1306/OledSsd1306Display.h\`
- **Снимок:** `.cursor/backups/20260716T142941/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260716T142941`


### 2026-07-16 14:27 — ANT_LCD battery icon on V+I

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/ANT_LCD/lib/OledSsd1306/OledSsd1306Display.cpp\`
- **Снимок:** `.cursor/backups/20260716T142700/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260716T142700`


### 2026-07-16 14:19 — ANT_LCD cell numbers under bars

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/ANT_LCD/lib/OledSsd1306/OledSsd1306Display.cpp\`
- **Снимок:** `.cursor/backups/20260716T141918/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260716T141918`


### 2026-07-16 14:14 — ANT_LCD U+I one page

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/ANT_LCD/lib/OledSsd1306/OledSsd1306Display.cpp\`, \`Проекты/Arduino/firmware/ANT_LCD/lib/OledSsd1306/OledSsd1306Display.h\`, \`Проекты/Arduino/firmware/ANT_LCD/README.md\`
- **Снимок:** `.cursor/backups/20260716T141402/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260716T141402`


### 2026-07-16 14:10 — ANT_LCD bars main page 8s

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/ANT_LCD/lib/OledSsd1306/OledSsd1306Display.cpp\`, \`Проекты/Arduino/firmware/ANT_LCD/README.md\`, \`Проекты/Arduino/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260716T141045/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260716T141045`


### 2026-07-16 14:07 — ANT_LCD H/L из BMS + bars UI

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/ANT_LCD/lib/AntBmsCore/AntBmsProtocol.cpp\`, \`Проекты/Arduino/firmware/ANT_LCD/lib/OledSsd1306/OledSsd1306Display.cpp\`, \`Проекты/Arduino/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260716T140758/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260716T140758`


### 2026-07-16 12:46 — ANT_LCD: fixed GPIO4/5, link badge OK/RX/TMO

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/ANT_LCD/lib/AntBmsCore/AntBmsUartClient.cpp\`, \`Проекты/Arduino/firmware/ANT_LCD/lib/AntBmsCore/AntBmsUartClient.h\`, \`Проекты/Arduino/firmware/ANT_LCD/lib/DisplayApi/BmsViewModel.h\`, \`Проекты/Arduino/firmware/ANT_LCD/lib/OledSsd1306/OledSsd1306Display.cpp\`, \`Проекты/Arduino/firmware/ANT_LCD/README.md\`, \`Проекты/Arduino/firmware/ANT_LCD/PINOUT.md\`, \`Проекты/Arduino/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260716T124603/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260716T124603`


### 2026-07-16 12:35 — ANT_LCD: latin OLED, fix UART0, BMS connect

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/ANT_LCD/lib/OledSsd1306/OledSsd1306Display.cpp\`, \`Проекты/Arduino/firmware/ANT_LCD/lib/AntBmsCore/AntBmsUartClient.cpp\`, \`Проекты/Arduino/firmware/ANT_LCD/lib/AntBmsCore/AntBmsUartClient.h\`, \`Проекты/Arduino/firmware/ANT_LCD/ANT_LCD.ino\`, \`Проекты/Arduino/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260716T123553/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260716T123553`


### 2026-07-16 11:09 — Каркас firmware/ANT_LCD

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/ANT_LCD\`, \`Проекты/Arduino/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260716T110911/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260716T110911`


### 2026-07-13 16:30 — Must PV18: фото с mustups, убраны рендеры PDF

- **Агент:** cursor
- **Проект:** modules
- **Файлы:** \`Платы и модули/Must_PV18-8048_PRO_II/pic/pv18-pro-ii2-1.jpg\`, \`Платы и модули/Must_PV18-8048_PRO_II/pic/pv18-pro-ii2-2.jpg\`, \`Платы и модули/Must_PV18-8048_PRO_II/pic/pv18-pro-ii2-3.jpg\`, \`Платы и модули/Must_PV18-8048_PRO_II/download_report.json\`, \`Платы и модули/Must_PV18-8048_PRO_II/PINOUT.md\`, \`Платы и модули/Must_PV18-8048_PRO_II/TECH_SUMMARY.md\`, \`Платы и модули/Must_PV18-8048_PRO_II/source_url.txt\`
- **Снимок:** `.cursor/backups/20260713T163014/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260713T163014`


### 2026-07-13 14:49 — Must PV18-8048 PRO II карточка модуля

- **Агент:** cursor
- **Проект:** modules
- **Файлы:** \`Платы и модули/Must_PV18-8048_PRO_II/source_url.txt\`, \`Платы и модули/Must_PV18-8048_PRO_II/source_page.html\`, \`Платы и модули/Must_PV18-8048_PRO_II/download_report.json\`, \`Платы и модули/Must_PV18-8048_PRO_II/PINOUT.md\`, \`Платы и модули/Must_PV18-8048_PRO_II/TECH_SUMMARY.md\`, \`Платы и модули/Must_PV18-8048_PRO_II/downloads/4200-010063-0000_PV18_8-12K_PRO_II_T1.0.pdf\`, \`Платы и модули/Must_PV18-8048_PRO_II/pic/manual-01.png\`, \`Платы и модули/Must_PV18-8048_PRO_II/pic/manual-03.png\`
- **Снимок:** `.cursor/backups/20260713T144958/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260713T144958`


### 2026-07-09 15:57 — ANT BMS web v2.8.0 APK parity

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/app.js\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/app.py\`
- **Снимок:** `.cursor/backups/20260709T155716/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260709T155716`


### 2026-07-09 15:39 — ANT BMS web v2.7.13 USB hard reconnect + APK default pwd

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/app.js\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/app.py\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/index.html\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/sw.js\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/CHANGELOG.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260709T153924/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260709T153924`


### 2026-07-09 15:35 — ANT BMS web v2.7.12 backend reconnect on save

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/app.py\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/CHANGELOG.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260709T153513/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260709T153513`


### 2026-07-09 15:33 — ANT BMS web v2.7.11 usb save auto reconnect

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/app.js\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/index.html\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/sw.js\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/CHANGELOG.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260709T153305/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260709T153305`


### 2026-07-09 15:30 — ANT BMS web v2.7.10 save reconnect desktop parity

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/app.js\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/index.html\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/sw.js\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/CHANGELOG.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260709T153024/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260709T153024`


### 2026-07-09 15:26 — ANT BMS web v2.7.9 reconnect after save

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/app.js\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/index.html\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/sw.js\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/CHANGELOG.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260709T152629/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260709T152629`


### 2026-07-09 13:06 — ANT BMS v2.5.4: runtime --297D parser

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/app.py\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/index.html\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/sw.js\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/CHANGELOG.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`, \`.cursor/AGENT_CHANGES.md\`
- **Снимок:** `.cursor/backups/20260709T130650/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260709T130650`


### 2026-07-09 13:06 — ANT BMS v2.5.4: runtime parser for --297D...

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** `Проекты/Arduino/firmware/ANT_BMS/web_configurator/app.py`, `Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/index.html`, `Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/sw.js`, `Проекты/Arduino/firmware/ANT_BMS/web_configurator/CHANGELOG.md`, `.cursor/chat.md`, `.cursor/CHAT_HANDOFF.md`, `.cursor/AGENT_CHANGES.md`
- **Снимок:** (см. запись после backup)
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh --last`


### 2026-07-09 12:52 — ANT BMS v2.5.1: оси графиков, время и min/max

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/app.js\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/app.css\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/index.html\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/sw.js\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/app.py\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/CHANGELOG.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`, \`.cursor/AGENT_CHANGES.md\`
- **Снимок:** `.cursor/backups/20260709T125221/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260709T125221`


### 2026-07-09 12:52 — ANT BMS v2.5.1: chart axes/time labels + min/max

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** `Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/app.js`, `Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/app.css`, `Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/index.html`, `Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/sw.js`, `Проекты/Arduino/firmware/ANT_BMS/web_configurator/app.py`, `Проекты/Arduino/firmware/ANT_BMS/web_configurator/CHANGELOG.md`, `.cursor/chat.md`, `.cursor/CHAT_HANDOFF.md`
- **Снимок:** (см. запись после backup)
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh --last`


### 2026-07-09 12:48 — ANT BMS v2.5.0: загрузка SystemLog и графики в веб-конфигураторе

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/app.py\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/app.js\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/app.css\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/i18n-ru.js\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/index.html\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/sw.js\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/CHANGELOG.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`, \`.cursor/AGENT_CHANGES.md\`
- **Снимок:** `.cursor/backups/20260709T124826/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260709T124826`


### 2026-07-09 12:49 — ANT BMS v2.5.0: SystemLog upload + charts in web UI

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** `Проекты/Arduino/firmware/ANT_BMS/web_configurator/app.py`, `Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/app.js`, `Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/app.css`, `Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/i18n-ru.js`, `Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/index.html`, `Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/sw.js`, `Проекты/Arduino/firmware/ANT_BMS/web_configurator/CHANGELOG.md`, `.cursor/chat.md`, `.cursor/CHAT_HANDOFF.md`
- **Снимок:** (см. запись после backup)
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh --last`


### 2026-07-09 12:44 — визуализация SystemLog ANT BMS

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/ANT_BMS/scripts/visualize_system_log.py\`, \`Проекты/Arduino/firmware/ANT_BMS/analysis/SystemLog_20260709_122623/events.csv\`, \`Проекты/Arduino/firmware/ANT_BMS/analysis/SystemLog_20260709_122623/current_over_time.png\`, \`Проекты/Arduino/firmware/ANT_BMS/analysis/SystemLog_20260709_122623/cells_min_max_over_time.png\`, \`Проекты/Arduino/firmware/ANT_BMS/analysis/SystemLog_20260709_122623/cell_diff_over_time.png\`, \`Проекты/Arduino/firmware/ANT_BMS/analysis/SystemLog_20260709_122623/temperature_over_time.png\`, \`Проекты/Arduino/firmware/ANT_BMS/analysis/SystemLog_20260709_122623/event_type_histogram.png\`, \`Проекты/Arduino/firmware/ANT_BMS/analysis/SystemLog_20260709_122623/cell_positions_uv_histogram.png\`, \`Проекты/Arduino/firmware/ANT_BMS/analysis/SystemLog_20260709_122623/README.md\`, \`Проекты/Arduino/CHANGELOG.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260709T124404/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260709T124404`


### 2026-07-09 12:40 — ANT BMS v2.4.9: имена BLE как в телефоне через bluetoothctl fallback

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/ble_manager.py\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/index.html\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/sw.js\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/app.py\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/CHANGELOG.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`, \`.cursor/AGENT_CHANGES.md\`
- **Снимок:** `.cursor/backups/20260709T124036/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260709T124036`


### 2026-07-09 12:40 — ANT BMS v2.4.9: BLE names fallback via bluetoothctl

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** `Проекты/Arduino/firmware/ANT_BMS/web_configurator/ble_manager.py`, `Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/index.html`, `Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/sw.js`, `Проекты/Arduino/firmware/ANT_BMS/web_configurator/app.py`, `Проекты/Arduino/firmware/ANT_BMS/web_configurator/CHANGELOG.md`, `.cursor/chat.md`, `.cursor/CHAT_HANDOFF.md`
- **Снимок:** (см. запись после backup)
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh --last`


### 2026-07-09 12:32 — ANT BMS v2.4.8: имена BLE в scan, без MAC как имени

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/ble_manager.py\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/app.js\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/index.html\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/sw.js\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/app.py\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/CHANGELOG.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`, \`.cursor/AGENT_CHANGES.md\`
- **Снимок:** `.cursor/backups/20260709T123255/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260709T123255`


### 2026-07-09 12:33 — ANT BMS v2.4.8: fix BLE names (no MAC as title)

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** `Проекты/Arduino/firmware/ANT_BMS/web_configurator/ble_manager.py`, `Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/app.js`, `Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/index.html`, `Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/sw.js`, `Проекты/Arduino/firmware/ANT_BMS/web_configurator/app.py`, `Проекты/Arduino/firmware/ANT_BMS/web_configurator/CHANGELOG.md`, `.cursor/chat.md`, `.cursor/CHAT_HANDOFF.md`
- **Снимок:** (см. запись после backup)
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh --last`


### 2026-07-09 12:31 — анализ лога ANT BMS и обновление контекста

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260709T123125/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260709T123125`


### 2026-07-09 12:30 — ANT BMS v2.4.7: scan без фильтра, видны все BLE устройства

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/ble_manager.py\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/app.js\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/index.html\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/sw.js\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/app.py\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/CHANGELOG.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`, \`.cursor/AGENT_CHANGES.md\`
- **Снимок:** `.cursor/backups/20260709T123001/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260709T123001`


### 2026-07-09 12:30 — ANT BMS v2.4.7: scan all BLE devices (no filters)

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** `Проекты/Arduino/firmware/ANT_BMS/web_configurator/ble_manager.py`, `Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/app.js`, `Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/index.html`, `Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/sw.js`, `Проекты/Arduino/firmware/ANT_BMS/web_configurator/app.py`, `Проекты/Arduino/firmware/ANT_BMS/web_configurator/CHANGELOG.md`, `.cursor/chat.md`, `.cursor/CHAT_HANDOFF.md`
- **Снимок:** (см. запись после backup)
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh --last`


### 2026-07-09 12:24 — ANT BMS v2.4.6: состояние UI, русские ошибки, быстрый вход в параметры

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/app.js\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/app.css\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/index.html\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/sw.js\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/app.py\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/CHANGELOG.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`, \`.cursor/AGENT_CHANGES.md\`
- **Снимок:** `.cursor/backups/20260709T122403/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260709T122403`


### 2026-07-09 12:24 — ANT BMS v2.4.6 state UI + ru alarms + faster params entry

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** `Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/app.js`, `Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/app.css`, `Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/index.html`, `Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/sw.js`, `Проекты/Arduino/firmware/ANT_BMS/web_configurator/app.py`, `Проекты/Arduino/firmware/ANT_BMS/web_configurator/CHANGELOG.md`, `.cursor/chat.md`, `.cursor/CHAT_HANDOFF.md`
- **Снимок:** (см. запись после backup)
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh --last`


### 2026-07-09 12:17 — ANT BMS v2.4.5: maximum BLE connect speed mode

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/ble_manager.py\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/app.py\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/app.js\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/index.html\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/sw.js\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/CHANGELOG.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260709T121709/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260709T121709`


### 2026-07-09 12:14 — ANT BMS control: chemistry buttons in English, others in Russian

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/commands_catalog.py\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260709T121432/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260709T121432`


### 2026-07-09 12:13 — ANT BMS v2.4.3: fix connect hang with subprocess timeouts + fail-fast 45s

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/ble_manager.py\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/app.py\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/app.js\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/index.html\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/sw.js\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/CHANGELOG.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260709T121303/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260709T121303`


### 2026-07-09 12:04 — ANT BMS v2.4.2: SOC labels, CSS busy-overlay, BLE auto-reconnect

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/i18n-ru.js\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/app.css\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/app.js\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/app.py\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/index.html\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/sw.js\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/CHANGELOG.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260709T120432/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260709T120432`


### 2026-07-09 11:56 — fix param translations and duplicates v2.4.1

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/i18n-ru.js\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/param_labels_ru.json\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/index.html\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/sw.js\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/app.py\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/CHANGELOG.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260709T115615/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260709T115615`


### 2026-07-09 11:13 — ANT BMS v2.3.5 fail-fast BLE connect

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/ble_manager.py\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/app.js\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/app.py\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260709T111314/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260709T111314`


### 2026-07-09 11:03 — Safari ws reconnect v66 fix

- **Агент:** cursor
- **Проект:** Cursor Agent
- **Файлы:** \`Проекты/Cursor Agent/pwa/app.js\`, \`Проекты/Cursor Agent/pwa/index.html\`, \`Проекты/Cursor Agent/pwa/sw.js\`, \`Проекты/Cursor Agent/api/ws_chat.py\`, \`Проекты/Cursor Agent/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260709T110316/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260709T110316`


### 2026-07-09 10:56 — PWA v65 iOS Safari WS HTTP 8766

- **Агент:** cursor
- **Проект:** Cursor Agent
- **Файлы:** \`Проекты/Cursor Agent/pwa/app.js\`, \`Проекты/Cursor Agent/pwa/index.html\`, \`Проекты/Cursor Agent/pwa/sw.js\`, \`Проекты/Cursor Agent/api/ws_chat.py\`, \`Проекты/Cursor Agent/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260709T105637/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260709T105637`


### 2026-07-09 10:48 — ANT BMS web v2.3.2 BLE connect fix

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/app.py\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/ble_manager.py\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/app.js\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/sw.js\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260709T104808/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260709T104808`


### 2026-07-09 10:47 — PWA v64 force cache purge WS fix

- **Агент:** cursor
- **Проект:** Cursor Agent
- **Файлы:** \`Проекты/Cursor Agent/pwa/app.js\`, \`Проекты/Cursor Agent/pwa/index.html\`, \`Проекты/Cursor Agent/pwa/sw.js\`, \`Проекты/Cursor Agent/api/mvp_app.py\`, \`Проекты/Cursor Agent/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260709T104712/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260709T104712`


### 2026-07-09 10:42 — PWA WS LAN fix v63 - no LAN to WAN switch

- **Агент:** cursor
- **Проект:** Cursor Agent
- **Файлы:** \`Проекты/Cursor Agent/pwa/app.js\`, \`Проекты/Cursor Agent/pwa/sw.js\`, \`Проекты/Cursor Agent/pwa/index.html\`, \`Проекты/Cursor Agent/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260709T104229/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260709T104229`


### 2026-07-09 09:39 — APK-like UI v2.1

- **Агент:** cursor
- **Проект:** ANT_BMS
- **Файлы:** \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/index.html\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/app.css\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/static/app.js\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/ant_protocol.py\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/ant_dict.py\`, \`Проекты/Arduino/firmware/ANT_BMS/web_configurator/app.py\`, \`Проекты/Arduino/firmware/ANT_BMS/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260709T093914/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260709T093914`


### 2026-07-09 09:27 — BMS tab → ANT configurator 8788

- **Агент:** cursor
- **Проект:** Cursor Agent
- **Файлы:** \`Проекты/Cursor Agent/api/sites_proxy.py\`, \`Проекты/Cursor Agent/pwa/app.js\`, \`Проекты/Cursor Agent/pwa/index.html\`, \`Проекты/Cursor Agent/pwa/sw.js\`, \`Проекты/Cursor Agent/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260709T092746/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260709T092746`


### 2026-07-09 09:22 — PWA WS WAN port fix v61

- **Агент:** cursor
- **Проект:** Cursor Agent
- **Файлы:** \`Проекты/Cursor Agent/pwa/app.js\`, \`Проекты/Cursor Agent/pwa/sw.js\`, \`Проекты/Cursor Agent/pwa/index.html\`, \`Проекты/Cursor Agent/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260709T092230/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260709T092230`


### 2026-07-08 23:05 — fix sites load failed WAN fallback + sw v60

- **Агент:** cursor
- **Проект:** Cursor Agent
- **Файлы:** \`Проекты/Cursor Agent/pwa/app.js\`, \`Проекты/Cursor Agent/pwa/sw.js\`, \`Проекты/Cursor Agent/pwa/index.html\`, \`Проекты/Cursor Agent/CHANGELOG.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260708T230517/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260708T230517`


### 2026-07-07 16:43 — ГдеБЕНЗ мониторинг: gdebenz_client/fuel, команды /gdebenz, таймер

- **Агент:** cursor
- **Проект:** ai_assistant
- **Файлы:** \`Проекты/ai_assistant/gdebenz_client.py\`, \`Проекты/ai_assistant/gdebenz_fuel.py\`, \`Проекты/ai_assistant/telegram_relay.py\`, \`Проекты/ai_assistant/bot_ui.py\`, \`Проекты/ai_assistant/scripts/install-gdebenz-fuel-timer.sh\`, \`Проекты/ai_assistant/data/gdebenz-fuel.json\`, \`Проекты/ai_assistant/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260707T164332/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260707T164332`


### 2026-07-07 15:26 — a20014_v26_ant fork from v7

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/Eltavr_firmware/a20014_v26_ant\`, \`Проекты/Arduino/firmware/Eltavr_firmware/a20014_plata_monitora/README.md\`, \`Проекты/Arduino/firmware/Eltavr_firmware/README.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260707T152606/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260707T152606`


### 2026-07-07 09:51 — Bybit trailing SL profile B

- **Агент:** cursor
- **Проект:** ai_assistant
- **Файлы:** \`.cursor/scripts/bybit-auto-trader.py\`, \`.cursor/data/bybit-auto-confirm.json\`, \`Проекты/ai_assistant/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260707T095128/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260707T095128`


### 2026-07-02 09:02 — подбор домена/хостинга

- **Агент:** cursor
- **Проект:** workspace
- **Файлы:** \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260702T090203/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260702T090203`


### 2026-07-02 08:17 — 3x-ui vpn_panel proxy: Location rewrite + panel paths

- **Агент:** cursor
- **Проект:** Cursor Agent
- **Файлы:** \`Проекты/Cursor Agent/api/sites_proxy.py\`, \`Проекты/Cursor Agent/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260702T081737/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260702T081737`


### 2026-07-01 12:31 — disable pi5-full-when-up and malinki auto on Pi3

- **Агент:** cursor
- **Проект:** ai_assistant
- **Файлы:** \`Проекты/ai_assistant/CHANGELOG.md\`, \`.cursor/chat.md\`
- **Снимок:** `.cursor/backups/20260701T123143/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260701T123143`


### 2026-07-01 10:15 — disable malinki-sync auto timer

- **Агент:** cursor
- **Проект:** ai_assistant
- **Файлы:** \`Проекты/ai_assistant/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260701T101524/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260701T101524`


### 2026-07-01 10:10 — SSH/Wi-Fi stability + malinki-sync less SSH from Pi3

- **Агент:** cursor
- **Проект:** ai_assistant
- **Файлы:** \`Проекты/ai_assistant/scripts/fix-wlan0-pi5.sh\`, \`Проекты/ai_assistant/scripts/install-sshd-keepalive-pi5.sh\`, \`Проекты/ai_assistant/config/systemd/wlan0-watchdog.timer\`, \`Проекты/ai_assistant/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260701T101006/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260701T101006`


### 2026-06-29 12:53 — fix bridge offline badge

- **Агент:** cursor
- **Проект:** Cursor Agent
- **Файлы:** \`Проекты/Cursor Agent/pwa/app.js\`, \`Проекты/Cursor Agent/pwa/index.html\`, \`Проекты/Cursor Agent/pwa/sw.js\`, \`Проекты/Cursor Agent/CHANGELOG.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260629T125305/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260629T125305`


### 2026-06-29 12:37 — VPN_Server SSH + API + agent prompt

- **Агент:** cursor
- **Проект:** Cursor Agent
- **Файлы:** \`Проекты/Cursor Agent/api/vpn_server.py\`, \`Проекты/Cursor Agent/api/voice_fast.py\`, \`Проекты/Cursor Agent/api/cursor_chat.py\`, \`Проекты/Cursor Agent/api/status_api.py\`, \`Проекты/Cursor Agent/api/mvp_app.py\`, \`Проекты/Cursor Agent/config/nodes.json\`, \`.cursor/VPN_SERVER.md\`, \`vpn-guide.md\`
- **Снимок:** `.cursor/backups/20260629T123748/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260629T123748`


### 2026-06-29 12:22 — STT: base, beam3, VAD, ffmpeg, prompt

- **Агент:** cursor
- **Проект:** Cursor Agent
- **Файлы:** \`Проекты/Cursor Agent/api/stt_api.py\`, \`Проекты/Cursor Agent/api/stt_preprocess.py\`, \`Проекты/Cursor Agent/scripts/cursor-agent-mvp.service\`, \`Проекты/Cursor Agent/pwa/voice-mode.js\`, \`Проекты/Cursor Agent/pwa/sw.js\`, \`Проекты/Cursor Agent/pwa/index.html\`, \`Проекты/Cursor Agent/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260629T122208/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260629T122208`


### 2026-06-29 11:57 — убрать clear chat, VAD 480, TTS +20%

- **Агент:** cursor
- **Проект:** Cursor Agent
- **Файлы:** \`Проекты/Cursor Agent/pwa/index.html\`, \`Проекты/Cursor Agent/pwa/app.js\`, \`Проекты/Cursor Agent/pwa/style.css\`, \`Проекты/Cursor Agent/pwa/voice-mode.js\`, \`Проекты/Cursor Agent/pwa/sw.js\`, \`Проекты/Cursor Agent/scripts/edge_tts_worker.py\`, \`Проекты/Cursor Agent/scripts/edge_tts_speak.py\`, \`Проекты/Cursor Agent/api/tts_api.py\`, \`Проекты/Cursor Agent/scripts/cursor-agent-mvp.service\`, \`Проекты/Cursor Agent/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260629T115703/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260629T115703`


### 2026-06-29 11:46 — voice fast-path pi/greeting, TTS warm

- **Агент:** cursor
- **Проект:** Cursor Agent
- **Файлы:** \`Проекты/Cursor Agent/api/voice_fast.py\`, \`Проекты/Cursor Agent/api/ws_chat.py\`, \`Проекты/Cursor Agent/api/siri_api.py\`, \`Проекты/Cursor Agent/api/tts_api.py\`, \`Проекты/Cursor Agent/api/mvp_app.py\`, \`Проекты/Cursor Agent/api/voice_api.py\`, \`Проекты/Cursor Agent/pwa/voice-mode.js\`, \`Проекты/Cursor Agent/pwa/app.js\`, \`Проекты/Cursor Agent/pwa/sw.js\`, \`Проекты/Cursor Agent/pwa/index.html\`, \`Проекты/Cursor Agent/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260629T114616/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260629T114616`


### 2026-06-29 11:38 — голос: voice_mode, ранний TTS, edge_tts worker

- **Агент:** cursor
- **Проект:** Cursor Agent
- **Файлы:** \`Проекты/Cursor Agent/api/cursor_chat.py\`, \`Проекты/Cursor Agent/api/chat_recovery.py\`, \`Проекты/Cursor Agent/api/ws_chat.py\`, \`Проекты/Cursor Agent/api/tts_api.py\`, \`Проекты/Cursor Agent/scripts/edge_tts_worker.py\`, \`Проекты/Cursor Agent/pwa/voice-mode.js\`, \`Проекты/Cursor Agent/pwa/app.js\`, \`Проекты/Cursor Agent/pwa/sw.js\`, \`Проекты/Cursor Agent/pwa/index.html\`, \`Проекты/Cursor Agent/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260629T113832/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260629T113832`


### 2026-06-29 10:30 — rename NexusControl to CursorAgent

- **Агент:** cursor
- **Проект:** Cursor Agent
- **Файлы:** \`Проекты/Cursor Agent/ios/CursorAgent\`, \`Проекты/Cursor Agent/api/cursor_chat.py\`, \`Проекты/Cursor Agent/api/siri_api.py\`, \`Проекты/Cursor Agent/config/settings.py\`, \`Проекты/Cursor Agent/README.md\`, \`Проекты/Cursor Agent/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260629T103044/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260629T103044`


### 2026-06-29 08:39 — HA sites: /config shim

- **Агент:** cursor
- **Проект:** Cursor Agent
- **Файлы:** \`Проекты/Cursor Agent/api/sites_proxy.py\`, \`Проекты/Cursor Agent/pwa/sw.js\`, \`Проекты/Cursor Agent/pwa/index.html\`, \`Проекты/Cursor Agent/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260629T083950/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260629T083950`


### 2026-06-26 15:55 — TLS local CA + Windows trust

- **Агент:** cursor
- **Проект:** web_config_bms
- **Файлы:** \`Проекты/web_config_bms/serve-https.py\`, \`Проекты/web_config_bms/install-pi.sh\`, \`Проекты/web_config_bms/README.md\`, \`Проекты/web_config_bms/CHANGELOG.md\`, \`Проекты/web_config_bms/scripts/generate-tls-certs.sh\`, \`Проекты/web_config_bms/scripts/install-trust-ca-windows.ps1\`
- **Снимок:** `.cursor/backups/20260626T155556/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260626T155556`


### 2026-06-26 15:34 — voice plain b64 underscore for shortcuts spaces

- **Агент:** cursor
- **Проект:** Cursor Agent
- **Файлы:** \`Проекты/Cursor Agent/api/voice_api.py\`, \`Проекты/Cursor Agent/api/health.py\`, \`Проекты/Cursor Agent/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260626T153438/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260626T153438`


### 2026-06-26 14:11 — voice pi_fast fallback bridge relaunch resume fix

- **Агент:** cursor
- **Проект:** Cursor Agent
- **Файлы:** \`Проекты/Cursor Agent/api/voice_api.py\`, \`Проекты/Cursor Agent/llm/cursor_client.py\`, \`Проекты/Cursor Agent/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260626T141114/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260626T141114`


### 2026-06-26 12:19 — siri/voice logs via settings; remove Nexus AI artifact

- **Агент:** cursor
- **Проект:** Cursor Agent
- **Файлы:** \`Проекты/Cursor Agent/api/siri_log.py\`, \`Проекты/Cursor Agent/api/voice_log.py\`, \`Проекты/Cursor Agent/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260626T121913/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260626T121913`


### 2026-06-26 12:05 — venv после переименования + start-mvp venv_ok

- **Агент:** cursor
- **Проект:** Cursor Agent
- **Файлы:** \`Проекты/Cursor Agent/scripts/start-mvp.sh\`, \`Проекты/Cursor Agent/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260626T120548/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260626T120548`


### 2026-06-26 11:42 — Cursor Agent: ws/chat, voice, chat MVP

- **Агент:** cursor
- **Проект:** Nexus AI
- **Файлы:** \`Проекты/Nexus AI/api/cursor_chat.py\`, \`Проекты/Nexus AI/api/ws_chat.py\`, \`Проекты/Nexus AI/api/voice_api.py\`, \`Проекты/Nexus AI/api/chat.py\`, \`Проекты/Nexus AI/api/health.py\`, \`Проекты/Nexus AI/pwa/app.js\`, \`Проекты/Nexus AI/pwa/sw.js\`, \`Проекты/Nexus AI/MVP.md\`, \`Проекты/Nexus AI/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260626T114202/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260626T114202`


### 2026-06-26 10:18 — Pi5 full-stack architecture

- **Агент:** cursor
- **Проект:** Nexus AI
- **Файлы:** \`Проекты/Nexus AI/tools/registry.py\`, \`Проекты/Nexus AI/tools/filesystem_tool.py\`, \`Проекты/Nexus AI/tools/run_tool.py\`, \`Проекты/Nexus AI/agent\`, \`Проекты/Nexus AI/api/mvp_app.py\`, \`Проекты/Nexus AI/api/voice_api.py\`, \`Проекты/Nexus AI/api/agent_api.py\`, \`Проекты/Nexus AI/api/health.py\`, \`Проекты/Nexus AI/config/nodes.json\`, \`Проекты/Nexus AI/MVP.md\`
- **Снимок:** `.cursor/backups/20260626T101815/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260626T101815`


### 2026-06-26 09:57 — Agent Loop: planner, executor, state machine, ws_chat

- **Агент:** cursor
- **Проект:** Nexus AI
- **Файлы:** \`Проекты/Nexus AI/agent\`, \`Проекты/Nexus AI/api/ws_chat.py\`, \`Проекты/Nexus AI/api/mvp_app.py\`, \`Проекты/Nexus AI/api/health.py\`, \`Проекты/Nexus AI/scripts/smoke-agent-loop.sh\`, \`Проекты/Nexus AI/CHANGELOG.md\`, \`Проекты/Nexus AI/MVP.md\`
- **Снимок:** `.cursor/backups/20260626T095727/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260626T095727`


### 2026-06-26 08:44 — Safe Execution Layer task 5

- **Агент:** cursor
- **Проект:** Nexus AI
- **Файлы:** \`Проекты/Nexus AI/execution\`, \`Проекты/Nexus AI/tools/safe_shell_tool.py\`, \`Проекты/Nexus AI/tools/docker_tool.py\`, \`Проекты/Nexus AI/tools/process_tool.py\`, \`Проекты/Nexus AI/tools/registry.py\`, \`Проекты/Nexus AI/tools/schemas.py\`, \`Проекты/Nexus AI/README.md\`, \`Проекты/Nexus AI/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260626T084432/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260626T084432`


### 2026-06-26 08:42 — ProjectContextEngine task 4

- **Агент:** cursor
- **Проект:** Nexus AI
- **Файлы:** \`Проекты/Nexus AI/context\`, \`Проекты/Nexus AI/llm/tool_orchestrator.py\`, \`Проекты/Nexus AI/api/chat.py\`, \`Проекты/Nexus AI/api/app.py\`, \`Проекты/Nexus AI/api/health.py\`, \`Проекты/Nexus AI/README.md\`, \`Проекты/Nexus AI/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260626T084229/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260626T084229`


### 2026-06-26 08:40 — Tool System task 3

- **Агент:** cursor
- **Проект:** Nexus AI
- **Файлы:** \`Проекты/Nexus AI/tools\`, \`Проекты/Nexus AI/llm/tool_orchestrator.py\`, \`Проекты/Nexus AI/api/chat.py\`, \`Проекты/Nexus AI/api/app.py\`, \`Проекты/Nexus AI/config/settings.py\`, \`Проекты/Nexus AI/README.md\`, \`Проекты/Nexus AI/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260626T084013/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260626T084013`


### 2026-06-26 08:37 — Cursor Agent LLM /chat

- **Агент:** cursor
- **Проект:** Nexus AI
- **Файлы:** \`Проекты/Nexus AI/llm\`, \`Проекты/Nexus AI/api/chat.py\`, \`Проекты/Nexus AI/api/app.py\`, \`Проекты/Nexus AI/config/settings.py\`, \`Проекты/Nexus AI/models/messages.py\`, \`Проекты/Nexus AI/README.md\`, \`Проекты/Nexus AI/CHANGELOG.md\`, \`Проекты/Nexus AI/requirements.txt\`, \`Проекты/Nexus AI/.env.example\`
- **Снимок:** `.cursor/backups/20260626T083721/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260626T083721`


### 2026-06-26 08:26 — MVP ядро FastAPI WebSocket

- **Агент:** cursor
- **Проект:** Nexus AI
- **Файлы:** \`Проекты/Nexus AI\`
- **Снимок:** `.cursor/backups/20260626T082652/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260626T082652`


### 2026-06-24 16:31 — Bybit: отключить авто Telegram push

- **Агент:** cursor
- **Проект:** ai_assistant
- **Файлы:** \`.cursor/scripts/bybit-auto-trader.py\`, \`.cursor/scripts/install-bybit-auto-trader-timer.sh\`, \`.cursor/scripts/install-bybit-watch-timer.sh\`, \`.cursor/data/bybit-auto-confirm.json\`, \`Проекты/ai_assistant/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260624T163148/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260624T163148`


### 2026-06-24 16:13 — Крымгазсеть: Долг/Переплата

- **Агент:** cursor
- **Проект:** komunalka
- **Файлы:** \`Проекты/komunalka/server.js\`, \`Проекты/komunalka/app.js\`, \`Проекты/komunalka/index.html\`, \`Проекты/komunalka/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260624T161351/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260624T161351`


### 2026-06-24 16:07 — Крымэнерго: sequential refresh, SPA wait, UI merge

- **Агент:** cursor
- **Проект:** komunalka
- **Файлы:** \`Проекты/komunalka/server.js\`, \`Проекты/komunalka/app.js\`, \`Проекты/komunalka/index.html\`, \`Проекты/komunalka/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260624T160708/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260624T160708`


### 2026-06-24 15:40 — Крымгазсеть: парсинг Задолженность, merge метрик

- **Агент:** cursor
- **Проект:** komunalka
- **Файлы:** \`Проекты/komunalka/server.js\`, \`Проекты/komunalka/app.js\`, \`Проекты/komunalka/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260624T154032/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260624T154032`


### 2026-06-23 18:30 — Bybit hourly Telegram push

- **Агент:** cursor
- **Проект:** workspace
- **Файлы:** \`.cursor/scripts/bybit-watch.py\`, \`.cursor/scripts/install-bybit-watch-timer.sh\`
- **Снимок:** `.cursor/backups/20260623T183048/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260623T183048`


### 2026-06-23 12:55 — Claude Code удалён

- **Агент:** cursor
- **Проект:** ai_assistant
- **Файлы:** \`Проекты/ai_assistant/telegram_relay.py\`, \`Проекты/ai_assistant/bot_ui.py\`, \`Проекты/ai_assistant/attachment_utils.py\`, \`Проекты/ai_assistant/cursor_agent_client.py\`, \`Проекты/ai_assistant/tmux_sync.py\`, \`Проекты/ai_assistant/CHANGELOG.md\`, \`Проекты/ai_assistant/AGENTS.md\`, \`Проекты/ai_assistant/.env.example\`
- **Снимок:** `.cursor/backups/20260623T125542/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260623T125542`


### 2026-06-23 12:21 — tailscaled+openclaw removal

- **Агент:** cursor
- **Проект:** cleanup
- **Файлы:** \`Проекты/Raspberry_Pi_3_HomePortable/README.md\`, \`Проекты/Raspberry_Pi_3_HomePortable/CHANGELOG.md\`, \`Проекты/ai_assistant/README.md\`, \`Проекты/ai_assistant/AGENTS.md\`, \`Проекты/ai_assistant/CHANGELOG.md\`, \`.cursor/CHAT_HANDOFF.md\`, \`.cursor/chat.md\`
- **Снимок:** `.cursor/backups/20260623T122133/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260623T122133`


### 2026-06-23 11:52 — st-flash: удалены логи 38G, без .build логов, timeout

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/Eltavr_firmware/A11034R6/scripts/flash-stlink.sh\`, \`Проекты/Arduino/firmware/Eltavr_firmware/A11034R6/scripts/flash-openocd.sh\`, \`Проекты/Arduino/firmware/Eltavr_firmware/a20014_plata_monitora/scripts/flash-stlink-common.sh\`, \`Проекты/Arduino/firmware/Ruchnik_na_STM32F103C6/scripts/flash-stlink.sh\`, \`Проекты/Arduino/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260623T115220/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260623T115220`


### 2026-06-22 14:01 — File Browser Time Capsule :8092 + пароли на дашборде

- **Агент:** cursor
- **Проект:** Raspberry_Pi_3_HomePortable
- **Файлы:** \`Проекты/Raspberry_Pi_3_HomePortable/docker-compose.yml\`, \`Проекты/Raspberry_Pi_3_HomePortable/scripts/install-timecapsule-filebrowser.sh\`, \`Проекты/Raspberry_Pi_3_HomePortable/scripts/patch_timecapsule_filebrowser_dashboard.py\`, \`Проекты/Raspberry_Pi_3_HomePortable/ha_config/dashboards/timecapsule.yaml\`, \`Проекты/Raspberry_Pi_3_HomePortable/ha_config/dashboards/timecapsule.template.yaml\`, \`Проекты/Raspberry_Pi_3_HomePortable/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260622T140127/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260622T140127`


### 2026-06-22 13:31 — tc tc-hdd ssh mesh aliases

- **Агент:** cursor
- **Проект:** Raspberry_Pi_3_HomePortable
- **Файлы:** \`Проекты/Raspberry_Pi_3_HomePortable/scripts/timecapsule-ssh-keys-sync.sh\`, \`Проекты/Raspberry_Pi_3_HomePortable/scripts/install-timecapsule-ssh-access.sh\`, \`Проекты/Raspberry_Pi_3_HomePortable/scripts/tc-hdd\`, \`Проекты/Raspberry_Pi_3_HomePortable/CHANGELOG.md\`, \`Проекты/Raspberry_Pi_3_HomePortable/README.md\`
- **Снимок:** `.cursor/backups/20260622T133135/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260622T133135`


### 2026-06-22 12:59 — TimeCapsuleSMB deploy + smb.conf.example

- **Агент:** cursor
- **Проект:** Raspberry_Pi_3_HomePortable
- **Файлы:** \`Проекты/Raspberry_Pi_3_HomePortable/CHANGELOG.md\`, \`Проекты/Raspberry_Pi_3_HomePortable/README.md\`, \`Проекты/Raspberry_Pi_3_HomePortable/config/timecapsule/smb.conf.example\`, \`.cursor/chat.md\`
- **Снимок:** `.cursor/backups/20260622T125905/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260622T125905`


### 2026-06-21 19:43 — Bybit notify positive only

- **Агент:** cursor
- **Проект:** ai_assistant
- **Файлы:** \`.cursor/scripts/bybit-auto-trader.py\`, \`.cursor/data/bybit-auto-confirm.json\`, \`Проекты/ai_assistant/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260621T194323/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260621T194323`


### 2026-06-21 19:40 — ETH в оборот, parallel trades, SOL TP fix

- **Агент:** cursor
- **Проект:** ai_assistant
- **Файлы:** \`.cursor/scripts/bybit-auto-trader.py\`, \`.cursor/data/bybit-auto-confirm.json\`, \`Проекты/ai_assistant/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260621T194052/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260621T194052`


### 2026-06-21 19:36 — Bybit: все USDT на авто-сделки

- **Агент:** cursor
- **Проект:** ai_assistant
- **Файлы:** \`.cursor/data/bybit-auto-confirm.json\`, \`.cursor/scripts/bybit-auto-trader.py\`
- **Снимок:** `.cursor/backups/20260621T193614/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260621T193614`


### 2026-06-21 19:23 — bybit spot auto 10 USDT ADA

- **Агент:** cursor
- **Проект:** ai_assistant
- **Файлы:** \`.cursor/scripts/bybit-spot-order.py\`
- **Снимок:** `.cursor/backups/20260621T192322/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260621T192322`


### 2026-06-19 16:54 — Kali boot fix BT autoconnect

- **Агент:** cursor
- **Проект:** ai_assistant
- **Файлы:** \`Проекты/ai_assistant/scripts/fix-kali-boot-network.sh\`, \`Проекты/ai_assistant/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260619T165429/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260619T165429`


### 2026-06-19 16:50 — Pi3 boot fix wlan1-watchdog amneziawg

- **Агент:** cursor
- **Проект:** Raspberry_Pi_3_HomePortable
- **Файлы:** \`Проекты/Raspberry_Pi_3_HomePortable/scripts/fix-wlan1.sh\`, \`Проекты/Raspberry_Pi_3_HomePortable/scripts/wlan1-watchdog.service\`, \`Проекты/Raspberry_Pi_3_HomePortable/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260619T165035/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260619T165035`


### 2026-06-19 16:28 — Remove ZeroTier everywhere

- **Агент:** cursor
- **Проект:** workspace
- **Файлы:** \`.cursor/scripts/purge-zerotier.sh\`, \`.cursor/scripts/purge-legacy-mesh-remote-pi3.sh\`, \`.cursor/scripts/restore-pi5-ufw.sh\`
- **Снимок:** `.cursor/backups/20260619T162819/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260619T162819`


### 2026-06-19 16:24 — UFW restore script + systemd pi5-restore-ufw

- **Агент:** cursor
- **Проект:** workspace
- **Файлы:** \`.cursor/scripts/restore-pi5-ufw.sh\`, \`.cursor/scripts/install-pi5-restore-ufw.sh\`, \`.cursor/scripts/pi5-restore-ufw.service\`, \`.cursor/scripts/fix-pi5-ports-ufw-docker.sh\`
- **Снимок:** `.cursor/backups/20260619T162425/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260619T162425`


### 2026-06-18 15:04 — Экор: 5 счетов с датами на кнопках

- **Агент:** cursor
- **Проект:** komunalka
- **Файлы:** \`Проекты/komunalka/server.js\`, \`Проекты/komunalka/app.js\`, \`Проекты/komunalka/index.html\`, \`Проекты/komunalka/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260618T150423/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260618T150423`


### 2026-06-18 14:23 — Экор: выписка и скачивание счёта

- **Агент:** cursor
- **Проект:** komunalka
- **Файлы:** \`Проекты/komunalka/server.js\`, \`Проекты/komunalka/app.js\`, \`Проекты/komunalka/index.html\`, \`Проекты/komunalka/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260618T142329/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260618T142329`


### 2026-06-18 14:14 — Жилсервис: fetch-логин вместо Playwright

- **Агент:** cursor
- **Проект:** komunalka
- **Файлы:** \`Проекты/komunalka/server.js\`, \`Проекты/komunalka/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260618T141427/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260618T141427`


### 2026-06-18 14:07 — Дата последнего платежа + resolveServiceUrl + energy pays nav

- **Агент:** cursor
- **Проект:** komunalka
- **Файлы:** \`Проекты/komunalka/server.js\`, \`Проекты/komunalka/app.js\`, \`Проекты/komunalka/index.html\`, \`Проекты/komunalka/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260618T140734/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260618T140734`


### 2026-06-18 13:47 — voda meter reading from vodomer tab

- **Агент:** cursor
- **Проект:** komunalka
- **Файлы:** \`Проекты/komunalka/server.js\`, \`Проекты/komunalka/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260618T134751/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260618T134751`


### 2026-06-18 09:26 — always 5 receipt slots all cards

- **Агент:** cursor
- **Проект:** komunalka
- **Файлы:** \`Проекты/komunalka/app.js\`, \`Проекты/komunalka/server.js\`, \`Проекты/komunalka/styles.css\`, \`Проекты/komunalka/index.html\`, \`Проекты/komunalka/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260618T092650/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260618T092650`


### 2026-06-18 09:12 — energy only receipt buttons v4 storage

- **Агент:** cursor
- **Проект:** komunalka
- **Файлы:** \`Проекты/komunalka/app.js\`, \`Проекты/komunalka/index.html\`, \`Проекты/komunalka/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260618T091249/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260618T091249`


### 2026-06-18 09:04 — fix energy Cheki template key

- **Агент:** cursor
- **Проект:** komunalka
- **Файлы:** \`Проекты/komunalka/app.js\`, \`Проекты/komunalka/index.html\`, \`Проекты/komunalka/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260618T090404/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260618T090404`


### 2026-06-18 09:01 — energy receipts check.ofd.ru

- **Агент:** cursor
- **Проект:** komunalka
- **Файлы:** \`Проекты/komunalka/server.js\`, \`Проекты/komunalka/app.js\`, \`Проекты/komunalka/index.html\`, \`Проекты/komunalka/CHANGELOG.md\`, \`.cursor/chat.md\`
- **Снимок:** `.cursor/backups/20260618T090125/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260618T090125`


### 2026-06-18 08:49 — fix playwright chromium for api refresh

- **Агент:** cursor
- **Проект:** komunalka
- **Файлы:** \`Проекты/komunalka/package.json\`, \`Проекты/komunalka/CHANGELOG.md\`, \`.cursor/chat.md\`
- **Снимок:** `.cursor/backups/20260618T084941/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260618T084941`


### 2026-06-18 08:45 — switch active project to komunalka

- **Агент:** cursor
- **Проект:** komunalka
- **Файлы:** \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260618T084528/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260618T084528`


### 2026-06-17 13:08 — Создан базовый каркас проекта EDM

- **Агент:** cursor
- **Проект:** EDM
- **Файлы:** \`Проекты/EDM\`, \`Проекты/README.md\`
- **Снимок:** `.cursor/backups/20260617T130829/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260617T130829`


### 2026-06-11 13:16 — Time Capsule rw+dashboard+secrets

- **Агент:** cursor
- **Проект:** Raspberry_Pi_3_HomePortable
- **Файлы:** \`Проекты/Raspberry_Pi_3_HomePortable/docker-compose.yml\`, \`Проекты/Raspberry_Pi_3_HomePortable/CHANGELOG.md\`, \`Проекты/Raspberry_Pi_3_HomePortable/README.md\`, \`Проекты/Raspberry_Pi_3_HomePortable/ha_config/dashboards/timecapsule.yaml\`, \`Проекты/Raspberry_Pi_3_HomePortable/scripts/sync-timecapsule-auth.sh\`, \`Проекты/Raspberry_Pi_3_HomePortable/scripts/migrate-timecapsule-secrets.sh\`, \`Проекты/Raspberry_Pi_3_HomePortable/scripts/patch_timecapsule_ha_dashboard.py\`, \`Проекты/Raspberry_Pi_3_HomePortable/config/timecapsule/secrets.env.example\`
- **Снимок:** `.cursor/backups/20260611T131607/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260611T131607`


### 2026-06-10 08:35 — zakupki source URLs for clients

- **Агент:** cursor
- **Проект:** www
- **Файлы:** \`.cursor/chat.md\`
- **Снимок:** `.cursor/backups/20260610T083544/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260610T083544`


### 2026-06-08 14:44 — удалён ESPHAPCamera_MY

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/README.md\`, \`Проекты/Arduino/firmware/scripts/cleanup-vendor-libs.sh\`, \`Проекты/Arduino/CHANGELOG.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260608T144457/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260608T144457`


### 2026-06-08 14:39 — HA update 2024.3.3→2026.6.1 + docker-compose

- **Агент:** cursor
- **Проект:** Apple HomeKit accessory
- **Файлы:** \`Проекты/Apple HomeKit accessory/home_assistant/docker-compose.yml\`, \`Проекты/Apple HomeKit accessory/home_assistant/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260608T143903/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260608T143903`


### 2026-06-08 14:27 — удалён EspHapAdvancedDimmableLed_MY

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/README.md\`, \`Проекты/Arduino/firmware/scripts/cleanup-vendor-libs.sh\`, \`Проекты/Arduino/CHANGELOG.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260608T142708/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260608T142708`


### 2026-06-08 10:14 — ESP HomeKit: каркас dimmable+camera, удалён EspHapAdvancedLed_MY_LED

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/EspHapAdvancedDimmableLed_MY\`, \`Проекты/Arduino/firmware/ESPHAPCamera_MY\`, \`Проекты/Arduino/firmware/scripts/fetch-esphap-libs.sh\`, \`Проекты/Arduino/firmware/scripts/cleanup-vendor-libs.sh\`, \`Проекты/Arduino/firmware/README.md\`, \`Проекты/Arduino/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260608T101444/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260608T101444`


### 2026-06-06 13:39 — fix-claude-pi3 script + README 3 RO

- **Агент:** cursor
- **Проект:** ai_assistant
- **Файлы:** \`Проекты/ai_assistant/scripts/fix-claude-pi3.sh\`, \`Проекты/ai_assistant/CHANGELOG.md\`, \`Проекты/Raspberry_Pi_3_HomePortable/scripts/deploy-switch-to-pi3.sh\`, \`Проекты/Raspberry_Pi_3_HomePortable/README.md\`, \`Проекты/Raspberry_Pi_3_HomePortable/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260606T133905/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260606T133905`


### 2026-06-06 04:02 — Pi3 garage: 3 relay outputs (RO) connected

- **Агент:** cursor
- **Проект:** workspace
- **Файлы:** \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`, \`Проекты/Raspberry_Pi_3_HomePortable/README.md\`
- **Снимок:** `.cursor/backups/20260606T040228/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260606T040228`


### 2026-06-05 17:51 — HomeKit: состояние только по концевикам

- **Агент:** cursor
- **Проект:** Raspberry_Pi_3_HomePortable
- **Файлы:** \`Проекты/Raspberry_Pi_3_HomePortable/switch/app/main.py\`, \`Проекты/Raspberry_Pi_3_HomePortable/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260605T175122/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260605T175122`


### 2026-06-05 17:43 — HomeKit между концевиками stopped

- **Агент:** cursor
- **Проект:** Raspberry_Pi_3_HomePortable
- **Файлы:** \`Проекты/Raspberry_Pi_3_HomePortable/switch/app/main.py\`, \`Проекты/Raspberry_Pi_3_HomePortable/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260605T174354/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260605T174354`


### 2026-06-05 17:40 — логика концевиков ворот OPEN/CLOSED

- **Агент:** cursor
- **Проект:** Raspberry_Pi_3_HomePortable
- **Файлы:** \`Проекты/Raspberry_Pi_3_HomePortable/switch/app/main.py\`, \`Проекты/Raspberry_Pi_3_HomePortable/switch/app/config.py\`, \`Проекты/Raspberry_Pi_3_HomePortable/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260605T174031/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260605T174031`


### 2026-06-05 17:03 — ELTAVR_ VLESS working, DNS exclude fix documented

- **Агент:** cursor
- **Проект:** keenetic
- **Файлы:** \`keenetic-routers.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260605T170353/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260605T170353`


### 2026-06-05 16:37 — XKeen VLESS ELTAVR_VPN office router

- **Агент:** cursor
- **Проект:** keenetic
- **Файлы:** \`keenetic-routers.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260605T163719/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260605T163719`


### 2026-06-05 16:02 — keenetic-ssh.sh + SSH config aliases

- **Агент:** cursor
- **Проект:** workspace
- **Файлы:** \`.cursor/scripts/keenetic-ssh.sh\`, \`keenetic-routers.md\`
- **Снимок:** `.cursor/backups/20260605T160212/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260605T160212`


### 2026-06-05 15:59 — SSH включён на обоих Keenetic

- **Агент:** cursor
- **Проект:** workspace
- **Файлы:** \`keenetic-routers.md\`, \`.cursor/chat.md\`
- **Снимок:** `.cursor/backups/20260605T155949/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260605T155949`


### 2026-06-05 15:53 — Офис ELTAVR → сайт ЭЛЬТАВР: маршруты, DNAT, UFW

- **Агент:** cursor
- **Проект:** workspace
- **Файлы:** \`keenetic-routers.md\`, \`.cursor/scripts/docker-ufw-docker-user-apply.sh\`, \`.cursor/scripts/fix-pi5-ports-ufw-docker.sh\`
- **Снимок:** `.cursor/backups/20260605T155311/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260605T155311`


### 2026-06-05 14:43 — Keenetic routers reference + RCI script

- **Агент:** cursor
- **Проект:** workspace
- **Файлы:** \`keenetic-routers.md\`, \`.cursor/scripts/keenetic-rci.py\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260605T144350/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260605T144350`


### 2026-06-05 11:07 — MAR3501 resistive touch driver + demo

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/EmKit_A2001_R2/include/touch_config.h\`, \`Проекты/Arduino/firmware/EmKit_A2001_R2/include/resistive_touch.h\`, \`Проекты/Arduino/firmware/EmKit_A2001_R2/src/resistive_touch.cpp\`, \`Проекты/Arduino/firmware/EmKit_A2001_R2/src/main.cpp\`, \`Проекты/Arduino/firmware/EmKit_A2001_R2/src/ili9486_8080.cpp\`, \`Проекты/Arduino/firmware/EmKit_A2001_R2/include/ili9486_8080.h\`, \`Проекты/Arduino/firmware/EmKit_A2001_R2/PINOUT.md\`, \`Проекты/Arduino/firmware/EmKit_A2001_R2/README.md\`
- **Снимок:** `.cursor/backups/20260605T110729/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260605T110729`


### 2026-06-05 08:49 — EmKit_A2001_R2 TFT firmware scaffold

- **Агент:** cursor
- **Проект:** Arduino
- **Файлы:** \`Проекты/Arduino/firmware/EmKit_A2001_R2\`, \`Проекты/Arduino/CHANGELOG.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260605T084918/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260605T084918`


### 2026-06-03 12:25 — Kali xray VLESS native von voff

- **Агент:** cursor
- **Проект:** ai_assistant
- **Файлы:** \`Проекты/ai_assistant/config/xray-kali/config.json\`, \`Проекты/ai_assistant/config/kali-zshrc.vpn.snippet\`, \`Проекты/ai_assistant/scripts/kali-vpn-toggle.sh\`, \`Проекты/ai_assistant/scripts/install-xray-kali.sh\`, \`Проекты/ai_assistant/scripts/remove-wg-exit-kali.sh\`, \`Проекты/ai_assistant/CHANGELOG.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260603T122558/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260603T122558`


### 2026-06-03 12:14 — Pi3 remove wg-exit, xray-only VPN

- **Агент:** cursor
- **Проект:** ai_assistant
- **Файлы:** \`Проекты/ai_assistant/scripts/remove-wg-exit-pi3.sh\`, \`Проекты/ai_assistant/scripts/pi3-vpn-toggle.sh\`, \`Проекты/ai_assistant/config/pi3-bash_aliases.vpn.snippet\`, \`Проекты/ai_assistant/scripts/remove-amnezia-pi3.sh\`, \`Проекты/ai_assistant/CHANGELOG.md\`, \`.cursor/chat.md\`
- **Снимок:** `.cursor/backups/20260603T121424/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260603T121424`


### 2026-06-03 12:05 — Pi3 xray VLESS Reality pi3 client

- **Агент:** cursor
- **Проект:** ai_assistant
- **Файлы:** \`Проекты/ai_assistant/config/xray-pi3/config.json\`, \`Проекты/ai_assistant/scripts/pi3-vpn-toggle.sh\`, \`Проекты/ai_assistant/scripts/install-xray-pi3.sh\`, \`Проекты/ai_assistant/CHANGELOG.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260603T120518/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260603T120518`


### 2026-06-03 12:02 — Pi3 remove Amnezia, VPS wg scripts

- **Агент:** cursor
- **Проект:** ai_assistant
- **Файлы:** \`Проекты/ai_assistant/scripts/remove-amnezia-pi3.sh\`, \`Проекты/ai_assistant/scripts/pi3-setup-exit-vpn.sh\`, \`Проекты/ai_assistant/scripts/pi3-netbird-vpn-preserve.sh\`, \`Проекты/ai_assistant/CHANGELOG.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260603T120241/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260603T120241`


### 2026-06-02 17:15 — disabled vpn autostart on reboot and enforced single-vpn toggle

- **Агент:** cursor
- **Проект:** ai_assistant
- **Файлы:** \`Проекты/ai_assistant/scripts/argon-vpn-toggle.sh\`, \`Проекты/ai_assistant/CHANGELOG.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260602T171530/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260602T171530`


### 2026-06-02 17:12 — oled blank recovery noted in context files

- **Агент:** cursor
- **Проект:** workspace
- **Файлы:** \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260602T171232/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260602T171232`


### 2026-06-02 17:11 — oled vpn icon switched to xray-pi5 detection with wg fallback

- **Агент:** cursor
- **Проект:** workspace
- **Файлы:** \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260602T171114/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260602T171114`


### 2026-06-02 17:06 — fixed remote VPN toggle false fail by adding proxy readiness retries

- **Агент:** cursor
- **Проект:** ai_assistant
- **Файлы:** \`Проекты/ai_assistant/scripts/argon-vpn-toggle.sh\`, \`Проекты/ai_assistant/CHANGELOG.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260602T170620/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260602T170620`


### 2026-06-02 17:03 — vpn toggle switched from wg-exit to xray-pi5 for panel visibility

- **Агент:** cursor
- **Проект:** ai_assistant
- **Файлы:** \`Проекты/ai_assistant/scripts/argon-vpn-toggle.sh\`, \`Проекты/ai_assistant/scripts/argon-ir-stb-remote-listener.py\`, \`Проекты/ai_assistant/config/argonpowerbutton.py\`, \`Проекты/ai_assistant/CHANGELOG.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260602T170337/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260602T170337`


### 2026-06-02 16:52 — pi5 switched to panel key via docker xray socks proxy

- **Агент:** cursor
- **Проект:** workspace
- **Файлы:** \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260602T165204/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260602T165204`


### 2026-06-02 16:39 — обновил vpn-guide под клиентов по устройствам и текущую безопасность

- **Агент:** cursor
- **Проект:** workspace
- **Файлы:** \`vpn-guide.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260602T163930/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260602T163930`


### 2026-06-02 15:42 — stb remote mute toggles vpn

- **Агент:** cursor
- **Проект:** ai_assistant
- **Файлы:** \`Проекты/ai_assistant/scripts/argon-ir-stb-remote-listener.py\`, \`Проекты/ai_assistant/scripts/install-argon-ir-stb-remote.sh\`, \`Проекты/ai_assistant/docs/ARGON_IR.md\`, \`Проекты/ai_assistant/CHANGELOG.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260602T154253/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260602T154253`


### 2026-06-02 15:23 — argon button vpn toggle and oled wg indicator

- **Агент:** cursor
- **Проект:** ai_assistant
- **Файлы:** \`Проекты/ai_assistant/config/argonpowerbutton.py\`, \`Проекты/ai_assistant/scripts/argon-vpn-toggle.sh\`, \`Проекты/ai_assistant/scripts/install-argon-powerbutton.sh\`, \`Проекты/ai_assistant/CHANGELOG.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260602T152332/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260602T152332`


### 2026-06-02 15:17 — pi5 switched from amnezia to vps wireguard wg-exit

- **Агент:** cursor
- **Проект:** workspace
- **Файлы:** \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260602T151731/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260602T151731`


### 2026-06-02 14:36 — wireguard subnet changed to 10.90.90.0/24 on vps and keenetic docs

- **Агент:** cursor
- **Проект:** workspace
- **Файлы:** \`keenetic-wg.conf\`, \`vpn-guide.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260602T143623/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260602T143623`


### 2026-06-02 10:03 — настроил ssh ключ на новом vps 89.127.199.6

- **Агент:** cursor
- **Проект:** workspace
- **Файлы:** \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260602T100348/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260602T100348`


### 2026-06-02 09:33 — удалил claude code на vps и обновил контекст

- **Агент:** cursor
- **Проект:** workspace
- **Файлы:** \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260602T093307/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260602T093307`


### 2026-05-29 13:00 — pi5 ha cpu temperature sensors

- **Агент:** cursor
- **Проект:** Apple HomeKit accessory
- **Файлы:** \`Проекты/Apple HomeKit accessory/home_assistant/config/configuration.yaml\`, \`Проекты/Apple HomeKit accessory/home_assistant/scripts/publish_pi5_host_status.sh\`, \`Проекты/Apple HomeKit accessory/home_assistant/scripts/install-pi5-ha-host-status.sh\`, \`Проекты/Apple HomeKit accessory/home_assistant/CHANGELOG.md\`, \`Проекты/Apple HomeKit accessory/home_assistant/config/.storage/lovelace\`
- **Снимок:** `.cursor/backups/20260529T130057/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260529T130057`


### 2026-05-29 08:50 — pi5 wlan0 watchdog for stable wifi

- **Агент:** cursor
- **Проект:** ai_assistant
- **Файлы:** \`Проекты/ai_assistant/scripts/fix-wlan0-pi5.sh\`, \`Проекты/ai_assistant/scripts/install-wlan0-watchdog-pi5.sh\`, \`Проекты/ai_assistant/config/systemd/wlan0-watchdog.service\`, \`Проекты/ai_assistant/config/systemd/wlan0-watchdog.timer\`, \`Проекты/ai_assistant/CHANGELOG.md\`, \`.cursor/chat.md\`
- **Снимок:** `.cursor/backups/20260529T085052/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260529T085052`


### 2026-05-29 08:48 — pi5 wifi bssid fix context

- **Агент:** cursor
- **Проект:** workspace
- **Файлы:** \`.cursor/chat.md\`
- **Снимок:** `.cursor/backups/20260529T084819/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260529T084819`


### 2026-05-28 16:11 — disable kali auto root login

- **Агент:** cursor
- **Проект:** workspace
- **Файлы:** \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260528T161117/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260528T161117`


### 2026-05-28 16:01 — fix kali root claude wrapper path

- **Агент:** cursor
- **Проект:** workspace
- **Файлы:** \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260528T160131/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260528T160131`


### 2026-05-28 15:49 — kali ssh keys check and auto root zsh

- **Агент:** cursor
- **Проект:** workspace
- **Файлы:** \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260528T154910/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260528T154910`


### 2026-05-28 14:28 — sync opencode credentials pi5 to kali

- **Агент:** cursor
- **Проект:** workspace
- **Файлы:** \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260528T142817/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260528T142817`


### 2026-05-28 12:49 — bt pan watchdog self-heal enabled

- **Агент:** cursor
- **Проект:** workspace
- **Файлы:** \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260528T124917/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260528T124917`


### 2026-05-28 12:47 — bt pan switched to static bnep0 ip

- **Агент:** cursor
- **Проект:** workspace
- **Файлы:** \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260528T124747/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260528T124747`


### 2026-05-28 12:45 — bluetooth pan autoconnect configured on kali

- **Агент:** cursor
- **Проект:** workspace
- **Файлы:** \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260528T124551/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260528T124551`


### 2026-05-28 12:12 — offline kali card fix wifi autoconnect and usb0 static

- **Агент:** cursor
- **Проект:** workspace
- **Файлы:** \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260528T121211/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260528T121211`


### 2026-05-28 11:29 — kali zero2w gadget mode success context update

- **Агент:** cursor
- **Проект:** workspace
- **Файлы:** \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260528T112953/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260528T112953`


### 2026-05-28 11:24 — kali otg gadget test and rollback context

- **Агент:** cursor
- **Проект:** workspace
- **Файлы:** \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260528T112418/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260528T112418`


### 2026-05-27 18:15 — update pi5 opencode server to 1.15.11 and verify 4096

- **Агент:** cursor
- **Проект:** workspace
- **Файлы:** \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260527T181553/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260527T181553`


### 2026-05-27 18:11 — install opencode on kali pi2 via nvm and symlink to /usr/local/bin

- **Агент:** cursor
- **Проект:** workspace
- **Файлы:** \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260527T181110/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260527T181110`


### 2026-05-27 17:43 — подтвержден LAN/SSH IP kali pi2 10.1.30.97

- **Агент:** cursor
- **Проект:** workspace
- **Файлы:** \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260527T174326/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260527T174326`


### 2026-05-27 17:03 — kali netbird setup-key connected and ssh keepalive tools

- **Агент:** cursor
- **Проект:** workspace
- **Файлы:** \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260527T170319/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260527T170319`


### 2026-05-27 16:56 — install netbird on kali pi2 needslogin

- **Агент:** cursor
- **Проект:** workspace
- **Файлы:** \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260527T165632/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260527T165632`


### 2026-05-27 16:49 — diagnose kali pi2 rpi-connect absence

- **Агент:** cursor
- **Проект:** workspace
- **Файлы:** \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260527T164928/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260527T164928`


### 2026-05-27 16:48 — sync ssh keys among pi5 pi3 pi2 and note network blockers

- **Агент:** cursor
- **Проект:** workspace
- **Файлы:** \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260527T164808/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260527T164808`


### 2026-05-27 16:44 — add kali rpi2 ssh keys context update

- **Агент:** cursor
- **Проект:** workspace
- **Файлы:** \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260527T164458/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260527T164458`


### 2026-05-27 16:23 — add rpi-connect watchdog timer and installer

- **Агент:** cursor
- **Проект:** ai_assistant
- **Файлы:** \`Проекты/ai_assistant/scripts/rpi-connect-watchdog.sh\`, \`Проекты/ai_assistant/scripts/install-rpi-connect-watchdog.sh\`, \`Проекты/ai_assistant/config/systemd/rpi-connect-watchdog.service\`, \`Проекты/ai_assistant/config/systemd/rpi-connect-watchdog.timer\`, \`Проекты/ai_assistant/CHANGELOG.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260527T162308/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260527T162308`


### 2026-05-27 16:19 — rpi-connect dns diagnostic context update

- **Агент:** cursor
- **Проект:** workspace
- **Файлы:** \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260527T161944/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260527T161944`


### 2026-05-27 16:02 — increase OLED flash/result line spacing

- **Агент:** cursor
- **Проект:** ai_assistant
- **Файлы:** \`Проекты/ai_assistant/oled_firmware_draw.py\`, \`Проекты/ai_assistant/CHANGELOG.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260527T160221/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260527T160221`


### 2026-05-27 15:26 — fix A11039R5 probe signature and flash OK grep

- **Агент:** cursor
- **Проект:** ai_assistant
- **Файлы:** \`Проекты/ai_assistant/scripts/argon-eltavr-probe-target.sh\`, \`Проекты/ai_assistant/scripts/argon-eltavr-flash-item.sh\`, \`Проекты/Arduino/firmware/Eltavr_firmware/A11039R5_7cel_V10/scripts/isp-prog-args.sh\`, \`Проекты/Arduino/firmware/Eltavr_firmware/A11039R5_7cel_V10/scripts/config.sh\`, \`Проекты/ai_assistant/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260527T152657/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260527T152657`


### 2026-05-27 15:22 — rename A11039 to A11039R5 in menu paths and firmware dir

- **Агент:** cursor
- **Проект:** ai_assistant
- **Файлы:** \`Проекты/ai_assistant/config/eltavr_oled_firmware.json\`, \`Проекты/ai_assistant/scripts/argon-eltavr-flash-item.sh\`, \`Проекты/ai_assistant/docs/ARGON_IR.md\`, \`Проекты/ai_assistant/CHANGELOG.md\`, \`Проекты/Arduino/firmware/Eltavr_firmware/A11039R5_7cel_V10\`, \`Проекты/Arduino/firmware/Eltavr_firmware/README.md\`, \`Проекты/Arduino/firmware/Eltavr_firmware/CONNECTIVITY.md\`, \`Проекты/Arduino/firmware/Eltavr_firmware/HARDWARE_IMAGES.md\`, \`Проекты/Arduino/firmware/Eltavr_firmware/GERBER_INDEX.md\`, \`Проекты/Arduino/firmware/Eltavr_firmware/scripts/organize-gerber-outputs.sh\`, \`Проекты/Arduino/firmware/Eltavr_firmware/scripts/render-gerber-png.py\`, \`Проекты/Arduino/CHANGELOG.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260527T152215/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260527T152215`


### 2026-05-27 15:09 — a11039 probe false error fixed and context updated

- **Агент:** cursor
- **Проект:** ai_assistant
- **Файлы:** \`Проекты/ai_assistant/scripts/argon-eltavr-probe-target.sh\`, \`Проекты/ai_assistant/CHANGELOG.md\`, \`.cursor/chat.md\`, \`.cursor/CHAT_HANDOFF.md\`
- **Снимок:** `.cursor/backups/20260527T150958/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260527T150958`


### 2026-05-27 15:09 — fix A11039 false probe fail

- **Агент:** cursor
- **Проект:** ai_assistant
- **Файлы:** \`Проекты/ai_assistant/scripts/argon-eltavr-probe-target.sh\`, \`Проекты/ai_assistant/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260527T150905/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260527T150905`


### 2026-05-27 14:01 — increase OLED firmware menu font

- **Агент:** cursor
- **Проект:** ai_assistant
- **Файлы:** \`Проекты/ai_assistant/oled_firmware_draw.py\`
- **Снимок:** `.cursor/backups/20260527T140140/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260527T140140`


### 2026-05-27 14:00 — OLED firmware menu one-line

- **Агент:** cursor
- **Проект:** ai_assistant
- **Файлы:** \`Проекты/ai_assistant/oled_firmware_draw.py\`, \`Проекты/ai_assistant/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260527T140050/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260527T140050`


### 2026-05-27 13:53 — BACK one-step in OLED menu

- **Агент:** cursor
- **Проект:** ai_assistant
- **Файлы:** \`Проекты/ai_assistant/ir_oled_menu.py\`, \`Проекты/ai_assistant/scripts/argon-ir-stb-remote-listener.py\`, \`Проекты/ai_assistant/docs/ARGON_IR.md\`, \`Проекты/ai_assistant/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260527T135308/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260527T135308`


### 2026-05-27 13:50 — fix IR service cycle + Argon poweroff

- **Агент:** cursor
- **Проект:** ai_assistant
- **Файлы:** \`Проекты/ai_assistant/config/systemd/argon-ir-stb-ok.service\`, \`Проекты/ai_assistant/scripts/argon-poweroff.sh\`, \`Проекты/ai_assistant/scripts/argon-ir-stb-remote-listener.py\`, \`Проекты/ai_assistant/scripts/install-argon-ir-stb-remote.sh\`, \`Проекты/ai_assistant/docs/ARGON_IR.md\`, \`Проекты/ai_assistant/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260527T135018/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260527T135018`


### 2026-05-27 13:43 — IR POWER -> systemctl poweroff

- **Агент:** cursor
- **Проект:** ai_assistant
- **Файлы:** \`Проекты/ai_assistant/scripts/argon-ir-stb-remote-listener.py\`, \`Проекты/ai_assistant/docs/ARGON_IR.md\`, \`Проекты/ai_assistant/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260527T134313/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260527T134313`


### 2026-05-27 13:02 — Fix OLED firmware menu and flash launcher for 5 Eltavr items

- **Агент:** cursor
- **Проект:** ai_assistant
- **Файлы:** \`Проекты/ai_assistant/config/eltavr_oled_firmware.json\`, \`Проекты/ai_assistant/ir_oled_menu.py\`, \`Проекты/ai_assistant/oled_firmware_draw.py\`, \`Проекты/ai_assistant/scripts/argon-ir-stb-remote-listener.py\`, \`Проекты/ai_assistant/scripts/argon-eltavr-flash-item.sh\`, \`Проекты/ai_assistant/scripts/install-argon-ir-stb-remote.sh\`, \`Проекты/ai_assistant/scripts/argon-a20014-flash-v7.sh\`, \`Проекты/ai_assistant/docs/ARGON_IR.md\`, \`Проекты/ai_assistant/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260527T130245/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260527T130245`


### 2026-05-27 12:33 — OLED Eltavr menu IR MENU HOME OK

- **Агент:** cursor
- **Проект:** ai_assistant
- **Файлы:** \`Проекты/ai_assistant/ir_oled_menu.py\`, \`Проекты/ai_assistant/ir_remote_codes.py\`, \`Проекты/ai_assistant/oled_firmware_draw.py\`, \`Проекты/ai_assistant/config/eltavr_oled_firmware.json\`, \`Проекты/ai_assistant/config/ir/stb_remote.json\`, \`Проекты/ai_assistant/scripts/argon-ir-stb-remote-listener.py\`, \`Проекты/ai_assistant/scripts/argon-a20014-flash-image.sh\`, \`Проекты/ai_assistant/scripts/install-argon-ir-stb-remote.sh\`, \`Проекты/ai_assistant/config/systemd/argon-ir-stb-ok.service\`, \`Проекты/ai_assistant/docs/ARGON_IR.md\`, \`Проекты/ai_assistant/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260527T123340/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260527T123340`


### 2026-05-27 12:25 — IR MOUSE 0xb8474040

- **Агент:** cursor
- **Проект:** ai_assistant
- **Файлы:** \`Проекты/ai_assistant/config/ir/stb_remote.json\`, \`Проекты/ai_assistant/docs/ARGON_IR.md\`, \`Проекты/ai_assistant/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260527T122543/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260527T122543`


### 2026-05-27 12:24 — IR VOL_DOWN 0xe8174040

- **Агент:** cursor
- **Проект:** ai_assistant
- **Файлы:** \`Проекты/ai_assistant/config/ir/stb_remote.json\`, \`Проекты/ai_assistant/docs/ARGON_IR.md\`, \`Проекты/ai_assistant/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260527T122436/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260527T122436`


### 2026-05-27 12:23 — IR VOL_UP 0xe7184040

- **Агент:** cursor
- **Проект:** ai_assistant
- **Файлы:** \`Проекты/ai_assistant/config/ir/stb_remote.json\`, \`Проекты/ai_assistant/docs/ARGON_IR.md\`, \`Проекты/ai_assistant/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260527T122345/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260527T122345`


### 2026-05-27 12:22 — IR BACK 0xbd424040

- **Агент:** cursor
- **Проект:** ai_assistant
- **Файлы:** \`Проекты/ai_assistant/config/ir/stb_remote.json\`, \`Проекты/ai_assistant/docs/ARGON_IR.md\`, \`Проекты/ai_assistant/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260527T122228/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260527T122228`


### 2026-05-27 12:21 — IR MENU 0xba454040

- **Агент:** cursor
- **Проект:** ai_assistant
- **Файлы:** \`Проекты/ai_assistant/config/ir/stb_remote.json\`, \`Проекты/ai_assistant/docs/ARGON_IR.md\`, \`Проекты/ai_assistant/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260527T122115/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260527T122115`


### 2026-05-27 12:20 — IR HOME 0xe51a4040

- **Агент:** cursor
- **Проект:** ai_assistant
- **Файлы:** \`Проекты/ai_assistant/config/ir/stb_remote.json\`, \`Проекты/ai_assistant/docs/ARGON_IR.md\`, \`Проекты/ai_assistant/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260527T122019/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260527T122019`


### 2026-05-27 12:19 — IR RIGHT 0xee114040

- **Агент:** cursor
- **Проект:** ai_assistant
- **Файлы:** \`Проекты/ai_assistant/config/ir/stb_remote.json\`, \`Проекты/ai_assistant/docs/ARGON_IR.md\`, \`Проекты/ai_assistant/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260527T121922/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260527T121922`


### 2026-05-27 12:18 — IR LEFT 0xef104040

- **Агент:** cursor
- **Проект:** ai_assistant
- **Файлы:** \`Проекты/ai_assistant/config/ir/stb_remote.json\`, \`Проекты/ai_assistant/docs/ARGON_IR.md\`, \`Проекты/ai_assistant/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260527T121829/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260527T121829`


### 2026-05-27 12:17 — IR DOWN 0xf10e4040

- **Агент:** cursor
- **Проект:** ai_assistant
- **Файлы:** \`Проекты/ai_assistant/config/ir/stb_remote.json\`, \`Проекты/ai_assistant/docs/ARGON_IR.md\`, \`Проекты/ai_assistant/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260527T121730/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260527T121730`


### 2026-05-27 12:16 — IR UP stb_remote 0xf40b4040

- **Агент:** cursor
- **Проект:** ai_assistant
- **Файлы:** \`Проекты/ai_assistant/config/ir/stb_remote.json\`, \`Проекты/ai_assistant/docs/ARGON_IR.md\`, \`Проекты/ai_assistant/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260527T121635/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260527T121635`


### 2026-05-27 12:14 — IR MUTE stb_remote 0xbc434040

- **Агент:** cursor
- **Проект:** ai_assistant
- **Файлы:** \`Проекты/ai_assistant/config/ir/stb_remote.json\`, \`Проекты/ai_assistant/docs/ARGON_IR.md\`, \`Проекты/ai_assistant/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260527T121432/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260527T121432`


### 2026-05-27 12:12 — IR POWER stb_remote 0xb24d4040

- **Агент:** cursor
- **Проект:** ai_assistant
- **Файлы:** \`Проекты/ai_assistant/config/ir/stb_remote.json\`, \`Проекты/ai_assistant/docs/ARGON_IR.md\`, \`Проекты/ai_assistant/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260527T121253/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260527T121253`


### 2026-05-27 12:08 — pult detached; argon body only double voice toggle

- **Агент:** cursor
- **Проект:** ai_assistant
- **Файлы:** \`Проекты/ai_assistant/config/argonpowerbutton.py\`, \`Проекты/ai_assistant/scripts/argon-ir-stb-ok-listener.py\`, \`Проекты/ai_assistant/docs/ARGON_IR.md\`, \`Проекты/ai_assistant/CHANGELOG.md\`
- **Снимок:** `.cursor/backups/20260527T120801/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260527T120801`


### 2026-05-27 11:49 — add strict self-check preference before ready replies

- **Агент:** cursor
- **Проект:** ai_assistant
- **Файлы:** \`.cursor/chat.md\`
- **Снимок:** `.cursor/backups/20260527T114940/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260527T114940`


### 2026-05-25 18:30 — журнал AGENT_CHANGES и скрипты отката

- **Агент:** cursor
- **Проект:** workspace
- **Файлы:** \`.cursor/rules/chat-context-continuity.mdc\`, \`.cursor/rules/core-standards-and-workflow.mdc\`
- **Снимок:** `.cursor/backups/20260525T183031/`
- **Откат:** `bash Документы/.cursor/scripts/agent-change-revert.sh 20260525T183031`


### 2026-05-25 — журнал и откат для всех агентов

- **Агент:** cursor (по запросу пользователя в Telegram)
- **Проект:** workspace `.cursor/`
- **Файлы:** `AGENT_CHANGES.md`, `rules/chat-context-continuity.mdc`, `rules/core-standards-and-workflow.mdc`, `scripts/agent-change-backup.sh`, `scripts/agent-change-revert.sh`, `CHANGELOG.md`, `skills/workspace-pi5/SKILL.md`, `RULES_MASTER_PLAN.md`, `AGENTS.md`
- **Снимок:** —
- **Откат:** удалить перечисленные файлы правил/скриптов вручную или из git в подпроектах

### До журнала (источники)

- Сводка сессий: `.cursor/chat.md` (раздел «Что сделано в этой сессии»)
- Техдетали по проекту: `Проекты/<проект>/CHANGELOG.md`
- Handoff: `.cursor/CHAT_HANDOFF.md`
