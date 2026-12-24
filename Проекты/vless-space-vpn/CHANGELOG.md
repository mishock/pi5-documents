## 2026-12-24

- Ротация локаций VLESS SPACE: ссылка подписки не меняется, в 03:05 MSK меняется рабочий узел.
- Pi 5 и Pi 3: `vless-space-rotate nightly` / `ensure`, таймер `vless-space-rotate.timer`.
- Watchdog при падении SOCKS вызывает `ensure` и берёт другую живую локацию.
- Офис Keenetic снят с мёртвого `89.105.206.158` на Netherlands `89.105.206.157`, SOCKS снова отвечает. Дальше офис проверяется каждые 10 минут и меняет локацию в 03:05.
- Проверка: nightly на Pi 5 переключил France → Turkey, SOCKS живой, затем France возвращён до ближайших 03:05.

## 2026-12-21

- Pi3: `space` снова на рабочий NL `89.105.206.154:443` (тот же узел, через который Pi5 ходит туннелем). Старый конфиг смотрел на недоступный `188.239.191.243`.
- Watchdog Pi3 больше не ждёт устаревший exit `89.127.199.6` и не перезапускает xray каждые 2 мин при живом SPACE.
- Канон на устройстве: `~/vpn/xray-pi3/config.space.json`. Watchdog: `scripts/pi3-vpn-watchdog.sh`. Ключи клиента в git не хранить.

## 2026-12-07 (15:08)

- Офис Keenetic: `space` → Netherlands `89.105.206.158:443` (SNI `192.0.2.1`, Reality Vision).
- Проверено: TCP OK, SOCKS exit **NL / Enschede**.
- Routing direct: `89.105.206.158/32`.
- Канон `downloads/config.space.json` + `credentials/netherlands-office.uri`.

## 2026-12-07 (утро)

- Офис: Germany `45.145.40.13:443` — утром работал, к 15:00 с WAN офиса TCP timeout.
- В routing был `45.145.40.13/32`.

## 2026-11-19 (утро)

- ПК: по запросу сняты все прокси/обходы Happ (`VlessSpaceXray`, `NetbirdHappCoexist`, WinHTTP/WinINET, env).

## 2026-11-19

- ПК: Happ TUN не поднимался; поднят автономный xray VLESS SPACE (`C:\ProgramData\VlessSpaceXray`) + прокси 10809 + задача `VlessSpaceXray`.

## 2026-11-18 (15:45)

- Kali на `mode=space` (VLESS SPACE); `scripts/vpn-switch-kali.sh` → `~/bin/vpn-switch` на Kali.
- Конфиг: `downloads/config.space.kali.json` (только SOCKS :10808).

## 2026-11-18 (15:38)

- Pi3 и Pi5 переведены на `mode=space` (VLESS SPACE).
- Pi3: отдельный `config.space.pi3.json` (inbounds как primary: :10808 + NetBird :10809), без geoip.dat / без конфликта с cursor_http_socks_proxy на 127.0.0.1:10809.

## 2026-11-18 (вечер)

- Отказ от Fornex: `vpn-switch` только primary|space; канон перенесён сюда.
- Офис Keenetic переведён на VLESS SPACE (exit DE).
- Watchdog/vpn-status без spare.

# Changelog

## 2026-11-18

- Создан проект: credentials, снимок подписки, `config.space.json` (Germany).
- `vpn-switch space` / `test-space`; watchdog учитывает `space`.
- Проверка: exit ≈ `89.19.222.7`, primary восстановлен (`130.17.8.47`).
