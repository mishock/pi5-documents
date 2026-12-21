# VLESS SPACE — коммерческая подписка

Обновлено: 2026-12-21 (Pi3/Pi5 NL `89.105.206.154`, SNI `192.0.2.1`)

Кабинет: [acvls.net](https://acvls.net/dashboard) / [vlssp.net](https://vlssp.net/) · ID **usr81158** · активна до **2026-12-19**.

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

## Проверка

```bash
vpn-switch status
vpn-switch test-space
```

## Fornex

Снят 2026-11-18. Архив: `Проекты/fornex-vpn-etizer/RETIRED.md`.

Офис Keenetic: `vpn-switch-office.sh space` / `install-office-xkeen-space.sh`.
