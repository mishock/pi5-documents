#!/usr/bin/env python3
"""PDF: сравнение контрольного отчёта ChatGPT и сверки Джарвиса.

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
OUT_PDF = ROOT / "notes" / "KRIMSVET_сравнение_ChatGPT_vs_Джарвис_2026-12-10.pdf"

FONT_REG = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
FONT_BOLD = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
MSK = ZoneInfo("Europe/Moscow")

# Тема | ChatGPT | Джарвис | Смысл
COMPARE = [
    [
        "Метод",
        "Публичный просмотр страниц; формы/HTML/боты/CRM не тестировал",
        "Локальный канон site/ + живые HTTP-проверки прода",
        "Разный доступ к доказательствам",
    ],
    [
        "Компенсация Севастополь",
        "Не обнаружено",
        "Нет (в CHANGELOG сознательно отложена)",
        "Совпадают: нет на сайте",
    ],
    [
        "Заявка без калькулятора",
        "Частично (форма видна; фото щита/мессенджеры нет)",
        "Готово отдельно; мессенджеры — Нет",
        "Совпадают по сути; Джарвис дробит пункты",
    ],
    [
        "Политика ПД / реквизиты / адрес / часы",
        "Частично (ПД, чекбокс, ИНН, часы; нет адреса/ОГРН)",
        "ПД и часы — Готово; реквизиты/адрес — Частично",
        "Совпадают",
    ],
    [
        "Вход ≤100 тыс. ₽",
        "Частично (есть 140 тыс.)",
        "Частично (140 тыс.; ≤100к нет)",
        "Совпадают",
    ],
    [
        "Наши работы / портфолио",
        "Частично (один кейс фитнес-студии)",
        "Нет (только видеоотзыв)",
        "Расходятся по строгости",
    ],
    [
        "Гарантия / сервис",
        "Не обнаружено",
        "Нет",
        "Совпадают",
    ],
    [
        "Монтаж (состав/цена)",
        "Частично",
        "Частично",
        "Совпадают",
    ],
    [
        "Каталог компонентов",
        "Не обнаружено",
        "Нет",
        "Совпадают",
    ],
    [
        "Яндекс Бизнес / 2ГИС",
        "Не проверено",
        "Нет (карточек нет; нужен аккаунт клиента)",
        "Джарвис жёстче: факт отсутствия на сайте",
    ],
    [
        "Schema / FAQ / llms.txt / боты ИИ",
        "Не проверено / частично FAQ; robots/sitemap «недоступны инструменту»",
        "Проверено: LocalBusiness+FAQPage, llms.txt, GPTBot/ClaudeBot HTTP 200, sitemap 200",
        "Главный разрыв: ChatGPT не видел то, что Джарвис проверил на проде",
    ],
    [
        "ГВО / карта отключений",
        "Частично (страница есть; поиск не тестировал)",
        "Готово+ (страница + поиск по JSON ГВО)",
        "Совпадают о наличии; Джарвис увереннее по поиску",
    ],
    [
        "Оценка этапа 1",
        "0 полностью принятых; 9 частично / 4 нет / 2 не проверено (табл. 5)",
        "~35–40% этапа 1: готово 5 / частично 3 / нет 5",
        "Разные шкалы; вердикт близкий — срочное не закрыто",
    ],
    [
        "Этапы 2–7 подрядчика",
        "Пересказ плана; статус «не проверено»",
        "Директ/SMM/CRM/CMS — не трогали; бюджет Директ 30 тыс. в проекте",
        "Совпадают: внешние этапы не сделаны",
    ],
]

GAPS_CHATGPT = [
    "Не проверил robots.txt, sitemap.xml, HTML Schema, llms.txt, ботов ИИ — пометил «недоступно / не проверено».",
    "Не знал, что компенсация отложена намеренно (есть в локальном CHANGELOG).",
    "Не тестировал отправку заявки и поиск ГВО.",
    "Прайс /cena/ мог быть из старой копии инструмента.",
    "Сильнее оформлен как протокол приёмки: критерии следующей проверки, вопросы подрядчику (Wordstat, KPI, смета).",
]

GAPS_JARVIS = [
    "Меньше акцента на протокол повторного замера и приёмку «как у заказчика».",
    "Портфолио оценено жёстче («Нет»), тогда как ChatGPT дал «Частично» за один кейс.",
    "Не повторял построчно все 15 пунктов таблицы 5 одним списком (сгруппировал этап 1 + таблица 5).",
    "Опирался на доступ к хостингу/коду — это плюс для фактов, но это не «независимый внешний аудит».",
]


def _register_fonts() -> None:
    pdfmetrics.registerFont(TTFont("Noto", FONT_REG))
    pdfmetrics.registerFont(TTFont("Noto-Bold", FONT_BOLD))


def _styles():
    base = getSampleStyleSheet()
    return {
        "title": ParagraphStyle(
            "TitleRU",
            parent=base["Title"],
            fontName="Noto-Bold",
            fontSize=14,
            leading=18,
            alignment=TA_CENTER,
            spaceAfter=4,
        ),
        "sub": ParagraphStyle(
            "SubRU",
            parent=base["Normal"],
            fontName="Noto",
            fontSize=8.5,
            leading=11,
            alignment=TA_CENTER,
            textColor=colors.HexColor("#444444"),
            spaceAfter=10,
        ),
        "h2": ParagraphStyle(
            "H2RU",
            parent=base["Heading2"],
            fontName="Noto-Bold",
            fontSize=11,
            leading=14,
            spaceBefore=8,
            spaceAfter=5,
        ),
        "body": ParagraphStyle(
            "BodyRU",
            parent=base["Normal"],
            fontName="Noto",
            fontSize=9,
            leading=12,
            alignment=TA_JUSTIFY,
            spaceAfter=5,
        ),
        "bullet": ParagraphStyle(
            "BulletRU",
            parent=base["Normal"],
            fontName="Noto",
            fontSize=8.5,
            leading=11.5,
            leftIndent=8,
            spaceAfter=3,
        ),
        "cell": ParagraphStyle(
            "CellRU",
            parent=base["Normal"],
            fontName="Noto",
            fontSize=7,
            leading=9.5,
            alignment=TA_LEFT,
        ),
        "cell_b": ParagraphStyle(
            "CellBRU",
            parent=base["Normal"],
            fontName="Noto-Bold",
            fontSize=7,
            leading=9.5,
            alignment=TA_LEFT,
        ),
        "footer": ParagraphStyle(
            "FooterRU",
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
        data.append([Paragraph(c.replace("\n", "<br/>"), styles["cell"]) for c in row])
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
    _register_fonts()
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
        title="KRIMSVET — сравнение ChatGPT и Джарвиса",
        author="J.A.R.V.I.S / Pi 5",
    )

    story = []
    story.append(Paragraph("KRIMSVET: сравнение двух разборов", styles["title"]))
    story.append(
        Paragraph(
            f"ChatGPT «Контрольный отчёт № 1» vs Джарвис «сверка аудита с сайтом» · "
            f"оба к 10.12.2026 · редакция сравнения {now} Europe/Moscow",
            styles["sub"],
        )
    )

    story.append(Paragraph("Короткий вердикт", styles["h2"]))
    story.append(
        Paragraph(
            "По коммерческим дырам оба сходятся: нет компенсации Севастополя, нет мессенджеров, "
            "нет гарантии/каталога/полного юрадреса, вход 140 тыс. вместо ≤100 тыс., ГВО-страница "
            "появилась, свободная заявка и политика ПД есть. Различие в глубине проверки техники "
            "и SEO/ИИ: ChatGPT многое пометил «не проверено», Джарвис на проде подтвердил ботов, "
            "Schema, llms.txt, sitemap и локальные шрифты/404.",
            styles["body"],
        )
    )

    story.append(Paragraph("Сводная таблица", styles["h2"]))
    story.append(
        _table(
            ["Тема", "ChatGPT", "Джарвис", "Итог сравнения"],
            COMPARE,
            styles,
            [28 * mm, 48 * mm, 52 * mm, 42 * mm],
        )
    )

    story.append(Paragraph("Что сильнее сделал ChatGPT", styles["h2"]))
    for item in GAPS_JARVIS:
        # "сильнее у ChatGPT" = слабые места Джарвиса относительно ChatGPT framing
        pass
    chatgpt_strong = [
        "Формат контрольного/приёмочного отчёта: матрица по № таблицы 5, критерии следующей проверки.",
        "Явные ограничения методики (что не тестировал) — честнее для внешнего заказчика.",
        "Протокол следующего замера и запрос к подрядчику: Wordstat, KPI, смета, исключить повторную оплату уже сделанного.",
        "Пересказ календарного плана этапов 1–7 подрядчика в одном месте.",
    ]
    for item in chatgpt_strong:
        story.append(Paragraph(f"• {item}", styles["bullet"]))

    story.append(Paragraph("Что сильнее сделал Джарвис", styles["h2"]))
    for item in [
        "Проверил прод фактами: GPTBot/ClaudeBot → 200, robots/sitemap, llms.txt, JSON-LD, локальные шрифты, своя 404.",
        "Знает внутренние решения (компенсация отложена) и канон `Проекты/krimsvet/site/`.",
        "Дробит этап 1 на отдельные статусы (заявка ≠ мессенджеры; часы отдельно).",
        "Даёт численную оценку закрытия этапа 1 (~35–40%).",
        "Фиксирует бонус сверх аудита: поиск по официальному ГВО, а не только факт страницы.",
    ]:
        story.append(Paragraph(f"• {item}", styles["bullet"]))

    story.append(Paragraph("Ограничения ChatGPT (из его же отчёта)", styles["h2"]))
    for item in GAPS_CHATGPT:
        story.append(Paragraph(f"• {item}", styles["bullet"]))

    story.append(Paragraph("Практический вывод", styles["h2"]))
    story.append(
        Paragraph(
            "Документы дополняют друг друга: ChatGPT — внешний контрольный взгляд и протокол "
            "повторной проверки; Джарвис — техническое подтверждение того, что уже на проде, "
            "и что сознательно не делали. Для переговоров с подрядчиком держать оба файла; "
            "не оплачивать повторно уже закрытые пункты (свободная заявка, ПД, FAQ/ГВО, боты ИИ, "
            "llms/Schema базово).",
            styles["body"],
        )
    )

    story.append(Spacer(1, 4 * mm))
    story.append(
        Paragraph(
            "Файлы в папке Drive: "
            "1) KRIMSVET_сверка_с_аудитом_2026-12-10.pdf (Джарвис); "
            "2) KRIMSVET_control_ChatGPT_2026-12-10.pdf (ChatGPT); "
            "3) этот файл сравнения. "
            "Локально: Проекты/krimsvet/notes/ · генератор scripts/generate_audit_compare_pdf.py.",
            styles["footer"],
        )
    )

    def _footer(canvas, _doc):
        canvas.saveState()
        canvas.setFont("Noto", 8)
        canvas.setFillColor(colors.HexColor("#666666"))
        canvas.drawString(12 * mm, 7 * mm, "KRIMSVET · сравнение ChatGPT vs Джарвис · 2026-12-10")
        canvas.drawRightString(A4[0] - 12 * mm, 7 * mm, f"стр. {canvas.getPageNumber()}")
        canvas.restoreState()

    doc.build(story, onFirstPage=_footer, onLaterPages=_footer)
    return OUT_PDF


if __name__ == "__main__":
    path = build()
    print(path)
    print("bytes", path.stat().st_size)
