# VLESS SPACE — коммерческая подписка

Обновлено: 2026-12-24 (ротация локаций в 03:05, ссылка подписки не меняется)

Кабинет: [acvls.net](https://acvls.net/dashboard) / [vlssp.net](https://vlssp.net/) · ID **usr81158** · активна до **2027-03-21**.

## Зачем

Запасной/альтернативный VPN рядом с Fornex Etizer (`spare`) и своим Cloud (`primary`). На ПК уже подключена в **Happ** (29 серверов).

## Режимы Pi 5

| Команда | Конфиг | Выход |
|---------|--------|-------|
| `vpn-switch primary` | `~/vpn/xray-pi5/config.primary.json` | Cursor_Cloud |
| `vpn-switch space` | `config.space.json` | **VLESS SPACE NL** (`89.105.206.154`; Pi5 через туннель Pi3) |
| `vpn-switch test-space` | краткий прогон → обратно primary | |

Переключатель: `Проекты/fornex-vpn-etizer/scripts/vpn-switch.sh` → `~/bin/vpn-switch`.

## Файлы

- `credentials/subscription.env` — URL подписки (chmod 600)
- `downloads/subscription-2026-11-18.json` — снимок JSON (29 профилей xray)
- `~/vpn/xray-pi5/config.space.json` — упрощённый outbound Germany для Pi5 SOCKS/HTTP
- Живой конфиг Pi3: `~/vpn/xray-pi3/config.space.json` на самой Pi3 (узел `89.105.206.154`). В git ключи клиента не класть.
- Watchdog: `scripts/pi3-vpn-watchdog.sh` → на Pi3 `~/bin/pi3-vpn-watchdog.sh`

## ПК

Happ уже импортировал подписку `go.profilegrid.net/sub/...` (лог 18.11.2026 ~13:21, 29 серверов). Клиенты по инструкции кабинета: Happ / v2RayTun / Throne.

## Kali

`vpn-switch space` на самом Kali (`~/bin/vpn-switch`). Конфиг `~/vpn/xray-kali/config.space.json`.

## Ротация локаций (2026-12-24)

Ссылка подписки одна. Каждый день в **03:05 MSK** Pi 5, Pi 3 и офисный Keenetic берут из неё следующую рабочую локацию. Если текущий узел пропал из подписки или SOCKS умер, сторож сразу переключает на другой живой узел.

- Скрипт: `scripts/vless-space-rotate.py` → `~/bin/vless-space-rotate`
- Установка: `bash scripts/install-vless-space-rotate.sh`
- Таймеры Pi 5: `vless-space-rotate.timer` (03:05), `vless-space-office.timer` (каждые 10 мин), `vless-space-office-nightly.timer` (03:05)
- Таймер Pi 3: `vless-space-rotate.timer` (03:05)
- URL подписки: `~/.config/vless-space/subscription.url` (права 600, не в git)
- Лог: `~/.local/share/vless-space/rotate.log`

Проверка 2026-12-24 с Pi 5: из 15 уникальных узлов живые европейские и часть дальних; USA/Canada в одном прогоне не прошли Reality, в следующем прошли. Ротация берёт только узлы, которые прошли проверку в этот момент.

## Проверка

```bash
vpn-switch status
vpn-switch test-space
vless-space-rotate status
vless-space-rotate ensure
```

## Fornex

Снят 2026-11-18. Архив: `Проекты/fornex-vpn-etizer/RETIRED.md`.

Офис Keenetic: `vpn-switch-office.sh space` / `install-office-xkeen-space.sh`.
