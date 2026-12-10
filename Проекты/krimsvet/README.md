# krimsvet.ru

Обновлено: 2026-12-10

Лендинг резервного питания ЭЛЬТАВР. Прод: https://krimsvet.ru/  
Хостинг: REG.RU FTP `www/krimsvet.ru/` (u3565608 / server276).
Доступы: `credentials/regru-hosting.env` (секреты, 600) — см. `credentials/README.md`.
Локальное зеркало правок: `site/` (заливать на хостинг по FTP).

## Страницы
- `/` — главная + калькулятор + карточки (вход от 140 000) + отзывы
- `/kvartira/` `/dom/` `/biznes/` `/cena/` `/simferopol/` `/otzyvy/`
- `/karta-otklyucheniy/` — поиск адреса в официальном ГВО Крымэнерго (+ PDF)
- `/privacy/` — политика ПД (2026-12-10)
- `404.html` — своя страница ошибки

## Полировка (2026-12-10b)
- Футер без слабых заглушек; служебные подписи карточек убраны
- `/dom/` без квартирной карточки; `/kvartira/` с 140 000 на витрине
- Privacy: index + отсылка к ЕГРЮЛ по ИНН

## Этап 1 (2026-12-10)
- Заявка **без** обязательного калькулятора (комментарий / список приборов)
- На главной карточка «Квартира Эконом» **140 000 ₽**
- Убраны «Под ключ» vs монтаж, служебный подзаголовок; заголовок панелей поправлен
- Футер: ИНН, заглушки адреса/режима/гарантии/мессенджеров + ссылка на ПД
- JSON-LD LocalBusiness, `llms.txt`, локальные шрифты Manrope (`fonts/`)
- Компенсация Севастополь — **отложена** (по решению)

## Раскрутка
- Бюджет Директ: **30 000 ₽/мес**
- Аккаунт: `vladimirshshulikov@ya.ru`
- Заметки: `notes/YANDEX_SETUP.md`

## Аудит vs сайт
- PDF Джарвиса: `notes/KRIMSVET_audit_gap_2026-12-10.pdf`
- PDF ChatGPT (control №1): `notes/KRIMSVET_control_ChatGPT_2026-12-10.pdf`
- Сравнение: `notes/KRIMSVET_сравнение_ChatGPT_vs_Джарвис_2026-12-10.pdf`
- Таблица просили/сделано: `notes/KRIMSVET_аудит_просили_сделано_2026-12-10.pdf`
- Что нужно для остального: `notes/KRIMSVET_что_нужно_для_остального_2026-12-10.pdf`
- Google Drive: https://drive.google.com/drive/folders/1iOgiCLmerQfdWmAVNbJpgDZaTXavId9z  
  (**KRIMSVET — аудит сайта (Центр Решений) · сверка 2026-12**)
- Пересборка: `python3 scripts/generate_audit_{gap,compare,done_table,needs}_pdf.py`
- ИИ-пункт аудита: `notes/AI_OPTIMIZATION.md`

## Статус
- Метрика `114159186`, цели на сайте
- GPTBot/ClaudeBot: HTTP 200 (блокировки на .htaccess нет)
