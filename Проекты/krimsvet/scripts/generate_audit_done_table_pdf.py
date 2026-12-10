#!/usr/bin/env python3
"""PDF: простая таблица «аудит просил → что сделано».

Обновлено: 2026-12-10
"""

from __future__ import annotations

from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

ROOT = Path(__file__).resolve().parents[1]
OUT_PDF = ROOT / "notes" / "KRIMSVET_аудит_просили_сделано_2026-12-10.pdf"
FONT_REG = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
FONT_BOLD = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
MSK = ZoneInfo("Europe/Moscow")

# Что просили (аудит) | Статус | Что сделано / комментарий
ROWS = [
    ["Простая заявка без калькулятора, обратный звонок", "Сделано", "Форма заявки без обязательного подбора комплекта"],
    ["Кнопки Telegram / MAX / WhatsApp", "Не сделано", "На сайте нет"],
    ["Загрузка фото щита / список приборов", "Частично", "Комментарий в заявке есть; загрузки фото нет"],
    ["Политика обработки ПД + согласие", "Сделано", "/privacy/, чекбокс в форме"],
    ["Реквизиты продавца (ИНН, ОГРН, юрадрес)", "Частично", "ИНН есть; ОГРН/юрадрес на сайте нет"],
    ["Адрес склада / офиса / карта", "Не сделано", "Только формулировка «до склада в Крыму»"],
    ["Режим работы", "Сделано", "пн–пт 9:00–17:00, индикатор в шапке"],
    ["Страница компенсации 50% Севастополь + плашка", "Не сделано", "Сознательно отложено"],
    ["Бюджетный вход до 100 тыс. ₽ / портатив", "Частично", "Карточка от 140 000 ₽; ≤100к нет"],
    ["«Наши работы»: 10–20 объектов с фото", "Не сделано", "Есть видеоотзыв, портфолио нет"],
    ["Гарантия: сроки по инвертору, АКБ, монтажу", "Не сделано", "Блока со сроками нет"],
    ["Монтаж: состав, сроки, ориентир цены", "Частично", "Указано «монтаж отдельно»; тарифа нет"],
    ["Каталог: инверторы, АКБ, панели", "Не сделано", "Только готовые комплекты"],
    ["Карточки Яндекс Бизнес и 2ГИС", "Не сделано", "Нужны аккаунт и данные клиента"],
    ["B2B-страницы + льготные займы 5%", "Частично", "/biznes/ есть; займы и отраслевые страницы нет"],
    ["Гео-страницы: Севастополь, Ялта и др.", "Не сделано", "Есть только /simferopol/"],
    ["База знаний 15–30 статей + FAQ", "Частично", "FAQ на / и /cena/; базы знаний нет"],
    ["Рассрочка / оплата частями", "Не сделано", "Нет"],
    ["Микроразметка Schema.org", "Частично", "LocalBusiness + FAQPage; Product/отзывы нет"],
    ["Доступ ботам ИИ (GPTBot, ClaudeBot)", "Сделано", "HTTP 200; галка Deny AI access снята"],
    ["llms.txt", "Сделано", "https://krimsvet.ru/llms.txt"],
    ["Локальные шрифты (не Google Fonts)", "Сделано", "Manrope на своём хостинге"],
    ["Своя страница 404", "Сделано", "404.html с навигацией сайта"],
    ["Полезный инструмент: карта/сводка отключений", "Сделано", "/karta-otklyucheniy/ + поиск по ГВО"],
    ["Яндекс.Директ (этап 2)", "Не сделано", "В проекте ориентир 30 000 ₽/мес"],
    ["Новая SEO-структура сайта (этап 3)", "Не сделано", "Страниц ИБП/инверторов/городов нет"],
    ["SMM: ВК, Telegram, MAX (этап 4)", "Не сделано", "Соцсетей бренда нет"],
    ["Битрикс24 CRM (этап 5)", "Не сделано", "Не внедряли"],
    ["CMS / Astro вместо чистого HTML", "Не сделано", "Сайт по-прежнему статичный HTML"],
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
        "body": ParagraphStyle(
            "B",
            parent=base["Normal"],
            fontName="Noto",
            fontSize=9,
            leading=12,
            spaceAfter=6,
        ),
        "cell": ParagraphStyle(
            "C",
            parent=base["Normal"],
            fontName="Noto",
            fontSize=7.5,
            leading=10,
            alignment=TA_LEFT,
        ),
        "cell_b": ParagraphStyle(
            "CB",
            parent=base["Normal"],
            fontName="Noto-Bold",
            fontSize=7.5,
            leading=10,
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


def _status_color(status: str):
    if status == "Сделано":
        return colors.HexColor("#1B5E20")
    if status == "Частично":
        return colors.HexColor("#E65100")
    return colors.HexColor("#B71C1C")


def build() -> Path:
    _register()
    styles = _styles()
    OUT_PDF.parent.mkdir(parents=True, exist_ok=True)
    now = datetime.now(MSK).strftime("%Y-%m-%d %H:%M")

    done = sum(1 for r in ROWS if r[1] == "Сделано")
    part = sum(1 for r in ROWS if r[1] == "Частично")
    no = sum(1 for r in ROWS if r[1] == "Не сделано")

    doc = SimpleDocTemplate(
        str(OUT_PDF),
        pagesize=A4,
        leftMargin=12 * mm,
        rightMargin=12 * mm,
        topMargin=12 * mm,
        bottomMargin=12 * mm,
        title="KRIMSVET — аудит просил / сделано",
        author="J.A.R.V.I.S / Pi 5",
    )

    story = []
    story.append(Paragraph("KRIMSVET: что просили в аудите → что сделано", styles["title"]))
    story.append(
        Paragraph(
            f"Источник требований: аудит «Центр Решений» 30.11.2026 (этап 1 + таблица 5 + этапы 2–5)<br/>"
            f"Сайт: https://krimsvet.ru/ · редакция {now} Europe/Moscow",
            styles["sub"],
        )
    )
    story.append(
        Paragraph(
            f"<b>Итого пунктов:</b> {len(ROWS)} · "
            f"<font color='#1B5E20'><b>сделано {done}</b></font> · "
            f"<font color='#E65100'><b>частично {part}</b></font> · "
            f"<font color='#B71C1C'><b>не сделано {no}</b></font>",
            styles["body"],
        )
    )

    head = [
        Paragraph("Что просили (аудит / модернизация)", styles["cell_b"]),
        Paragraph("Статус", styles["cell_b"]),
        Paragraph("Что сделано / комментарий", styles["cell_b"]),
    ]
    data = [head]
    for asked, status, done_txt in ROWS:
        data.append(
            [
                Paragraph(asked, styles["cell"]),
                Paragraph(status, styles["cell_b"]),
                Paragraph(done_txt, styles["cell"]),
            ]
        )

    table = Table(data, colWidths=[78 * mm, 24 * mm, 68 * mm], repeatRows=1)
    cmds = [
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#ECEFF1")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 3),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3),
        ("TOPPADDING", (0, 0), (-1, -1), 2.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5),
        ("GRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#CFD8DC")),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#FAFAFA")]),
    ]
    for i, row in enumerate(ROWS, start=1):
        cmds.append(("TEXTCOLOR", (1, i), (1, i), _status_color(row[1])))
    table.setStyle(TableStyle(cmds))
    story.append(table)

    story.append(Spacer(1, 6 * mm))
    story.append(
        Paragraph(
            "Папка Drive: KRIMSVET — аудит сайта (Центр Решений) · сверка 2026-12. "
            "Локально: Проекты/krimsvet/notes/ · генератор scripts/generate_audit_done_table_pdf.py.",
            styles["foot"],
        )
    )

    def _footer(canvas, _doc):
        canvas.saveState()
        canvas.setFont("Noto", 8)
        canvas.setFillColor(colors.HexColor("#666666"))
        canvas.drawString(12 * mm, 7 * mm, "KRIMSVET · аудит просили / сделано · 2026-12-10")
        canvas.drawRightString(A4[0] - 12 * mm, 7 * mm, f"стр. {canvas.getPageNumber()}")
        canvas.restoreState()

    doc.build(story, onFirstPage=_footer, onLaterPages=_footer)
    return OUT_PDF


if __name__ == "__main__":
    path = build()
    print(path)
    print("bytes", path.stat().st_size)
