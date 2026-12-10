#!/usr/bin/env python3
"""PDF: что нужно, чтобы закрыть остальное по аудиту.

Обновлено: 2026-12-10
"""

from __future__ import annotations

from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

ROOT = Path(__file__).resolve().parents[1]
OUT_PDF = ROOT / "notes" / "KRIMSVET_что_нужно_для_остального_2026-12-10.pdf"
FONT_REG = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
FONT_BOLD = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
MSK = ZoneInfo("Europe/Moscow")

# Что нужно от вас | Для какого пункта аудита | Куда пойдёт
NEED_FROM_YOU = [
    [
        "Решение: делаем страницу компенсации Севастополь или нет",
        "Компенсация 50% + плашка",
        "Да/нет + готовы ли выдавать чек/договор от ООО/ИП РФ",
    ],
    [
        "Официальные условия компенсации (лимиты, сроки, Госуслуги)",
        "Текст страницы компенсации",
        "Ссылки/файлы постановлений или ваша выжимка «как у нас»",
    ],
    [
        "Юридический адрес, ОГРН (или «публикуем только ИНН»)",
        "Реквизиты, доверие, Schema",
        "Точные строки для футера и политики ПД",
    ],
    [
        "Адрес склада/офиса/шоурума + можно ли на карту",
        "Адрес / карта",
        "Улица, город; если адреса нет — явная формулировка",
    ],
    [
        "Сроки гарантии: инвертор / АКБ / монтаж + кто обслуживает",
        "Гарантия и сервис",
        "Цифры в месяцах/годах и контакт сервиса в Крыму",
    ],
    [
        "Ссылки Telegram, MAX, WhatsApp (рабочие)",
        "Мессенджеры",
        "URL или номера; кто отвечает",
    ],
    [
        "Состав монтажа, сроки выезда, ориентир цены",
        "Блок монтажа",
        "Что входит / не входит; выезд по Крыму",
    ],
    [
        "Есть ли товар/комплект ≤100 тыс. ₽ (портатив и т.п.)",
        "Бюджетный вход",
        "Название, цена, фото, наличие",
    ],
    [
        "Фото и описания 10–20 объектов",
        "«Наши работы»",
        "Фото щита/АКБ, город, состав, цена (можно без ФИО)",
    ],
    [
        "Данные для Яндекс Бизнес и 2ГИС",
        "Карточки в картах",
        "Название, телефон, адрес, часы, фото; кто подтверждает",
    ],
    [
        "Работаете ли с льготным займом 5% для МСП Крыма",
        "B2B / займы",
        "Да/нет + краткий порядок для клиента",
    ],
    [
        "Список городов для гео-страниц (приоритет)",
        "Севастополь, Ялта и др.",
        "Минимум: Севастополь; дальше курорты",
    ],
    [
        "Бюджет и ответственный: Директ / SMM / CRM",
        "Этапы 2, 4, 5 аудита",
        "Суммы в месяц + кто ведёт; Битрикс24 — да/нет",
    ],
    [
        "Кто пишет контент сайта",
        "База знаний, SEO-страницы, CMS",
        "Свой человек / подрядчик / пока только правки HTML",
    ],
]

# После данных — что сделаем на сайте
AFTER_DATA = [
    ["Мессенджеры в шапке/футере/форме", "1 день после ссылок"],
    ["Блок гарантии + монтаж (состав/сроки/цена)", "1–2 дня после текстов"],
    ["Полные реквизиты и адрес в футере + Schema", "1 день"],
    ["Страница компенсации + плашка на главной", "2–3 дня после решения и текстов"],
    ["Карточка/лендинг бюджетного входа ≤100к", "1–2 дня при наличии товара"],
    ["Раздел «Наши работы»", "2–5 дней при готовых фото"],
    ["Гео-страницы (хотя бы Севастополь)", "2–4 дня на город"],
    ["Усиление /biznes/ (отрасли, займы — если да)", "2–3 дня"],
    ["Product/отзывы в микроразметке", "вместе с ценами и кейсами"],
]

PROJECTS = [
    ["Каталог инверторов / АКБ / панелей", "Контент + структура; лучше после решения по CMS"],
    ["База знаний 15–30 статей", "Редактор + план тем из аудита (таблица 10)"],
    ["Яндекс.Директ", "Кабинет, бюджет, семантика; после доверия/компенсации"],
    ["SMM (ВК, Telegram, MAX)", "Аккаунты бренда + медиаплан 3 мес."],
    ["Битрикс24", "Лицензия, воронки, телефония 8-800, интеграция lead.php"],
    ["Смена платформы (Astro/CMS)", "Только если нужен частый контент без разработчика"],
]

ORDER = [
    "1. Ответить на блок «нужно от вас» (хотя бы: компенсация, адрес/реквизиты, гарантия, мессенджеры).",
    "2. Быстрые правки на текущем HTML: доверие + мессенджеры + гарантия/монтаж.",
    "3. Компенсация (если «да») + завести карты.",
    "4. Портфолио и бюджетный вход — когда будут материалы/товар.",
    "5. Контент / каталог / Директ / SMM / CRM — отдельным планом и бюджетом.",
]


def _register() -> None:
    pdfmetrics.registerFont(TTFont("Noto", FONT_REG))
    pdfmetrics.registerFont(TTFont("Noto-Bold", FONT_BOLD))


def _styles():
    base = getSampleStyleSheet()
    return {
        "title": ParagraphStyle(
            "T",
            parent=base["Title"],
            fontName="Noto-Bold",
            fontSize=14,
            leading=18,
            alignment=TA_CENTER,
            spaceAfter=4,
        ),
        "sub": ParagraphStyle(
            "S",
            parent=base["Normal"],
            fontName="Noto",
            fontSize=8.5,
            leading=11,
            alignment=TA_CENTER,
            textColor=colors.HexColor("#444444"),
            spaceAfter=8,
        ),
        "h2": ParagraphStyle(
            "H",
            parent=base["Heading2"],
            fontName="Noto-Bold",
            fontSize=11,
            leading=14,
            spaceBefore=8,
            spaceAfter=5,
        ),
        "body": ParagraphStyle(
            "B",
            parent=base["Normal"],
            fontName="Noto",
            fontSize=9,
            leading=12,
            alignment=TA_JUSTIFY,
            spaceAfter=5,
        ),
        "bullet": ParagraphStyle(
            "Bu",
            parent=base["Normal"],
            fontName="Noto",
            fontSize=8.5,
            leading=11.5,
            leftIndent=4,
            spaceAfter=2,
        ),
        "cell": ParagraphStyle(
            "C",
            parent=base["Normal"],
            fontName="Noto",
            fontSize=7,
            leading=9.5,
            alignment=TA_LEFT,
        ),
        "cell_b": ParagraphStyle(
            "CB",
            parent=base["Normal"],
            fontName="Noto-Bold",
            fontSize=7,
            leading=9.5,
            alignment=TA_LEFT,
        ),
        "foot": ParagraphStyle(
            "F",
            parent=base["Normal"],
            fontName="Noto",
            fontSize=7.5,
            leading=9.5,
            textColor=colors.HexColor("#666666"),
        ),
    }


def _table(headers, rows, styles, widths):
    data = [[Paragraph(h, styles["cell_b"]) for h in headers]]
    for row in rows:
        data.append([Paragraph(c, styles["cell"]) for c in row])
    t = Table(data, colWidths=widths, repeatRows=1)
    t.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#ECEFF1")),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 3),
                ("RIGHTPADDING", (0, 0), (-1, -1), 3),
                ("TOPPADDING", (0, 0), (-1, -1), 2.5),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5),
                ("GRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#CFD8DC")),
                (
                    "ROWBACKGROUNDS",
                    (0, 1),
                    (-1, -1),
                    [colors.white, colors.HexColor("#FAFAFA")],
                ),
            ]
        )
    )
    return t


def build() -> Path:
    _register()
    styles = _styles()
    OUT_PDF.parent.mkdir(parents=True, exist_ok=True)
    now = datetime.now(MSK).strftime("%Y-%m-%d %H:%M")

    doc = SimpleDocTemplate(
        str(OUT_PDF),
        pagesize=A4,
        leftMargin=12 * mm,
        rightMargin=12 * mm,
        topMargin=12 * mm,
        bottomMargin=12 * mm,
        title="KRIMSVET — что нужно для остального",
        author="J.A.R.V.I.S / Pi 5",
    )

    story = []
    story.append(Paragraph("KRIMSVET: что нужно, чтобы закрыть остальное", styles["title"]))
    story.append(
        Paragraph(
            f"По аудиту «Центр Решений» 30.11.2026 и таблице «просили → сделано» на 10.12.2026<br/>"
            f"(сделано 8 · частично 7 · не сделано 14) · редакция {now} Europe/Moscow",
            styles["sub"],
        )
    )

    story.append(Paragraph("Суть", styles["h2"]))
    story.append(
        Paragraph(
            "Остаток аудита закрывается не одним кодом: сначала нужны решения и материалы "
            "от KRIMSVET/ЭЛЬТАВР. Без них нельзя честно выложить компенсацию, адрес, гарантию, "
            "мессенджеры, карты и портфолио. Ниже — чеклист «нужно от вас», затем что сделаем "
            "на сайте после ответов, и что остаётся отдельными проектами.",
            styles["body"],
        )
    )

    story.append(Paragraph("1. Нужно от вас (решения и данные)", styles["h2"]))
    story.append(
        _table(
            ["Что нужно", "Пункт аудита", "В каком виде"],
            NEED_FROM_YOU,
            styles,
            [62 * mm, 42 * mm, 66 * mm],
        )
    )

    story.append(Paragraph("2. После данных — сделаем на текущем сайте", styles["h2"]))
    story.append(
        _table(
            ["Работа на сайте", "Ориентир"],
            AFTER_DATA,
            styles,
            [110 * mm, 60 * mm],
        )
    )

    story.append(Paragraph("3. Отдельные проекты (не «правка лендинга»)", styles["h2"]))
    story.append(
        _table(
            ["Проект", "Комментарий"],
            PROJECTS,
            styles,
            [70 * mm, 100 * mm],
        )
    )

    story.append(Paragraph("4. Практичный порядок", styles["h2"]))
    for line in ORDER:
        story.append(Paragraph(line, styles["bullet"]))

    story.append(Spacer(1, 5 * mm))
    story.append(
        Paragraph(
            "Связанные файлы в этой папке Drive: сверка Джарвиса, control ChatGPT, сравнение, "
            "таблица «просили → сделано». Локально: Проекты/krimsvet/notes/ · "
            "генератор scripts/generate_audit_needs_pdf.py.",
            styles["foot"],
        )
    )

    def _footer(canvas, _doc):
        canvas.saveState()
        canvas.setFont("Noto", 8)
        canvas.setFillColor(colors.HexColor("#666666"))
        canvas.drawString(12 * mm, 7 * mm, "KRIMSVET · что нужно для остального · 2026-12-10")
        canvas.drawRightString(A4[0] - 12 * mm, 7 * mm, f"стр. {canvas.getPageNumber()}")
        canvas.restoreState()

    doc.build(story, onFirstPage=_footer, onLaterPages=_footer)
    return OUT_PDF


if __name__ == "__main__":
    path = build()
    print(path)
    print("bytes", path.stat().st_size)
