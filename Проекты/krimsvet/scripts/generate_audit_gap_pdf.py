#!/usr/bin/env python3
"""PDF-отчёт: сверка аудита Центр Решений (30.11.2026) с krimsvet.ru.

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
from reportlab.platypus import (
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
    KeepTogether,
)

ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "notes"
OUT_PDF = OUT_DIR / "KRIMSVET_audit_gap_2026-12-10.pdf"

FONT_REG = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
FONT_BOLD = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"

MSK = ZoneInfo("Europe/Moscow")

STAGE1 = [
    ["Простая заявка без калькулятора", "Готово", "На проде: заявка без подбора комплекта"],
    ["Мессенджеры TG / MAX / WhatsApp", "Нет", "Кнопок и ссылок нет"],
    ["Политика ПД", "Готово", "/privacy/"],
    ["Реквизиты", "Частично", "ИНН есть; ОГРН/юрадрес — не на сайте"],
    ["Адрес / склад / карта", "Частично", "«до склада в Крыму», без улицы"],
    ["Режим работы", "Готово", "пн–пт 9:00–17:00, индикатор в шапке"],
    ["Сроки гарантии", "Нет", "Нет блока по инвертору / АКБ / монтажу"],
    ["Страница компенсации Севастополь", "Нет", "В CHANGELOG явно отложена"],
    ["Плашка компенсации на главной", "Нет", "—"],
    ["Микроразметка", "Частично", "LocalBusiness + FAQPage; Product/Review нет"],
    ["Карточки Яндекс Бизнес / 2ГИС", "Нет", "Нужны аккаунт и данные клиента"],
    ["Доступ ботам ИИ", "Готово", "GPTBot / ClaudeBot → HTTP 200"],
    ["llms.txt", "Готово", "Есть на проде"],
    ["Яндекс Вебмастер / Bing", "Не видно", "С HTML сайта не проверить"],
]

TABLE5 = [
    ["Вход ≤100 тыс / портатив", "Частично", "Карточка от 140 000 ₽; ≤100к нет"],
    ["Наши работы (фото объектов)", "Нет", "Только видеоотзыв"],
    ["Гарантия и сервис", "Нет", "—"],
    ["Монтаж: состав / цена / сроки", "Частично", "«монтаж отдельно»"],
    ["Каталог компонентов", "Нет", "DEYE / MUST / АКБ / панели"],
    ["B2B + займы 5%", "Частично", "/biznes/ есть, займы нет"],
    ["Гео-страницы кроме Симферополя", "Нет", "Севастополь, Ялта и др."],
    ["База знаний 15–30 статей", "Нет", "—"],
    ["Рассрочка", "Нет", "—"],
    ["Карта / сводка отключений", "Готово+", "/karta-otklyucheniy/ + ГВО — сверх аудита"],
    ["Своя 404", "Готово", "—"],
    ["Локальные шрифты", "Готово", "Manrope без Google Fonts"],
]

LATER = [
    ["Яндекс.Директ", "Не запущено", "В проекте ориентир 30 000 ₽/мес"],
    ["Новая структура / SEO-страницы", "Этап 3", "ИБП, инверторы, АКБ, города"],
    ["SMM ВК / Telegram / MAX", "Этап 4", "0 соцсетей у бренда"],
    ["Битрикс24 CRM", "Этап 5", "Предложение подрядчика"],
    ["CMS / Astro", "Решение на встрече", "Сайт по-прежнему статичный HTML"],
]


def _register_fonts() -> None:
    pdfmetrics.registerFont(TTFont("Noto", FONT_REG))
    pdfmetrics.registerFont(TTFont("Noto-Bold", FONT_BOLD))


def _styles():
    base = getSampleStyleSheet()
    styles = {
        "title": ParagraphStyle(
            "TitleRU",
            parent=base["Title"],
            fontName="Noto-Bold",
            fontSize=16,
            leading=20,
            alignment=TA_CENTER,
            spaceAfter=6,
        ),
        "sub": ParagraphStyle(
            "SubRU",
            parent=base["Normal"],
            fontName="Noto",
            fontSize=9,
            leading=12,
            alignment=TA_CENTER,
            textColor=colors.HexColor("#444444"),
            spaceAfter=14,
        ),
        "h2": ParagraphStyle(
            "H2RU",
            parent=base["Heading2"],
            fontName="Noto-Bold",
            fontSize=12,
            leading=15,
            spaceBefore=10,
            spaceAfter=6,
        ),
        "body": ParagraphStyle(
            "BodyRU",
            parent=base["Normal"],
            fontName="Noto",
            fontSize=9.5,
            leading=13,
            alignment=TA_JUSTIFY,
            spaceAfter=6,
        ),
        "cell": ParagraphStyle(
            "CellRU",
            parent=base["Normal"],
            fontName="Noto",
            fontSize=8,
            leading=10.5,
            alignment=TA_LEFT,
        ),
        "cell_b": ParagraphStyle(
            "CellBRU",
            parent=base["Normal"],
            fontName="Noto-Bold",
            fontSize=8,
            leading=10.5,
            alignment=TA_LEFT,
        ),
        "footer": ParagraphStyle(
            "FooterRU",
            parent=base["Normal"],
            fontName="Noto",
            fontSize=8,
            leading=10,
            textColor=colors.HexColor("#666666"),
        ),
    }
    return styles


def _status_color(status: str):
    s = status.lower()
    if s.startswith("готово"):
        return colors.HexColor("#1B5E20")
    if s == "частично":
        return colors.HexColor("#E65100")
    if s == "нет":
        return colors.HexColor("#B71C1C")
    return colors.HexColor("#455A64")


def _make_table(headers: list[str], rows: list[list[str]], styles, col_widths) -> Table:
    head = [Paragraph(h, styles["cell_b"]) for h in headers]
    data = [head]
    for row in rows:
        cells = []
        for i, val in enumerate(row):
            st = styles["cell_b"] if i == 1 else styles["cell"]
            cells.append(Paragraph(val.replace("\n", "<br/>"), st))
        data.append(cells)

    t = Table(data, colWidths=col_widths, repeatRows=1)
    cmd = [
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#ECEFF1")),
        ("FONTNAME", (0, 0), (-1, 0), "Noto-Bold"),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#CFD8DC")),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#FAFAFA")]),
    ]
    for i, row in enumerate(rows, start=1):
        cmd.append(("TEXTCOLOR", (1, i), (1, i), _status_color(row[1])))
    t.setStyle(TableStyle(cmd))
    return t


def build() -> Path:
    _register_fonts()
    styles = _styles()
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    now = datetime.now(MSK).strftime("%Y-%m-%d %H:%M")
    done = sum(1 for r in STAGE1 if r[1] == "Готово")
    partial = sum(1 for r in STAGE1 if r[1] == "Частично")
    miss = sum(1 for r in STAGE1 if r[1] == "Нет")

    doc = SimpleDocTemplate(
        str(OUT_PDF),
        pagesize=A4,
        leftMargin=16 * mm,
        rightMargin=16 * mm,
        topMargin=14 * mm,
        bottomMargin=14 * mm,
        title="KRIMSVET — сверка с аудитом 30.11.2026",
        author="J.A.R.V.I.S / Pi 5",
    )

    story = []
    story.append(Paragraph("KRIMSVET: сверка аудита с сайтом", styles["title"]))
    story.append(
        Paragraph(
            f"Источник аудита: krimsvet_analiz_2026-11-30_v5 (Центр Решений)<br/>"
            f"Сайт: https://krimsvet.ru/ · редакция отчёта {now} Europe/Moscow",
            styles["sub"],
        )
    )

    story.append(Paragraph("Вердикт", styles["h2"]))
    story.append(
        Paragraph(
            "Подрядчик предлагал срочный этап «доверие + компенсация» до новогодних праздников. "
            "Самостоятельно закрыта техническая и юридическая часть без компенсации и без каналов "
            "мессенджеров/карт. Главный коммерческий пробел аудита — компенсация 50&nbsp;% в "
            "Севастополе — на сайте по-прежнему отсутствует. Бонус сверх аудита: страница "
            "/karta-otklyucheniy/ с поиском по официальному ГВО Крымэнерго.",
            styles["body"],
        )
    )
    story.append(
        Paragraph(
            f"<b>Этап 1:</b> готово {done}, частично {partial}, нет {miss} "
            f"(оценка закрытия ~35–40&nbsp;%).",
            styles["body"],
        )
    )

    story.append(Paragraph("Этап 1 плана (критично до праздников)", styles["h2"]))
    story.append(
        _make_table(
            ["Требование аудита", "Статус", "Факт на проде"],
            STAGE1,
            styles,
            [72 * mm, 28 * mm, 70 * mm],
        )
    )

    story.append(Paragraph("Таблица 5 аудита и смежное", styles["h2"]))
    story.append(
        _make_table(
            ["Доработка", "Статус", "Комментарий"],
            TABLE5,
            styles,
            [72 * mm, 28 * mm, 70 * mm],
        )
    )

    story.append(Paragraph("Этапы 2–5 (ещё не трогали)", styles["h2"]))
    story.append(
        _make_table(
            ["Блок", "Статус", "Заметка"],
            LATER,
            styles,
            [72 * mm, 40 * mm, 58 * mm],
        )
    )

    story.append(Paragraph("Критичное из раздела «Коротко»", styles["h2"]))
    story.append(
        Paragraph(
            "1) Компенсация Севастополь — <b>не сделано</b>. "
            "2) Заявка без калькулятора — <b>сделано</b>. "
            "3) ПД и реквизиты — <b>частично</b> (ПД + ИНН). "
            "4) Боты ИИ — <b>сделано</b>. "
            "5) Карты Яндекс/2ГИС — <b>не сделано</b>. "
            "6) Мессенджеры — <b>не сделано</b>.",
            styles["body"],
        )
    )
    story.append(
        Paragraph(
            "Календарь аудита: встреча до 11.12.2026, этап 1 с 14.12.2026. "
            "Работы на сайте уже идут раньше их плана; компенсация сознательно отложена.",
            styles["body"],
        )
    )

    story.append(Spacer(1, 8 * mm))
    story.append(
        KeepTogether(
            [
                Paragraph(
                    "Канон сайта: Проекты/krimsvet/site/ · заметки: notes/AI_OPTIMIZATION.md · "
                    "CHANGELOG.md. Отчёт сгенерирован scripts/generate_audit_gap_pdf.py.",
                    styles["footer"],
                )
            ]
        )
    )

    def _footer(canvas, _doc):
        canvas.saveState()
        canvas.setFont("Noto", 8)
        canvas.setFillColor(colors.HexColor("#666666"))
        canvas.drawString(16 * mm, 8 * mm, "KRIMSVET · редакция 2026-12-10")
        canvas.drawRightString(A4[0] - 16 * mm, 8 * mm, f"стр. {canvas.getPageNumber()}")
        canvas.restoreState()

    doc.build(story, onFirstPage=_footer, onLaterPages=_footer)
    return OUT_PDF


if __name__ == "__main__":
    path = build()
    print(path)
    print("bytes", path.stat().st_size)
