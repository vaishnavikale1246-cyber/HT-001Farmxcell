from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    BaseDocTemplate,
    Frame,
    HRFlowable,
    KeepTogether,
    ListFlowable,
    ListItem,
    PageBreak,
    PageTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = Path(__file__).with_name("AgriHelper_Project_Information.pdf")

FOREST = colors.HexColor("#174F2A")
LEAF = colors.HexColor("#2F7D45")
SPROUT = colors.HexColor("#68A95B")
MINT = colors.HexColor("#EAF4E8")
CREAM = colors.HexColor("#FBFAF4")
INK = colors.HexColor("#1F2B24")
MUTED = colors.HexColor("#5F6F64")
LINE = colors.HexColor("#D7E1D5")
AMBER = colors.HexColor("#C77B16")
BLUE = colors.HexColor("#2F6582")
WHITE = colors.white


def register_fonts():
    fonts = Path("C:/Windows/Fonts")
    regular = fonts / "arial.ttf"
    bold = fonts / "arialbd.ttf"
    italic = fonts / "ariali.ttf"
    bold_italic = fonts / "arialbi.ttf"
    if all(path.exists() for path in (regular, bold, italic, bold_italic)):
        pdfmetrics.registerFont(TTFont("Agri", str(regular)))
        pdfmetrics.registerFont(TTFont("Agri-Bold", str(bold)))
        pdfmetrics.registerFont(TTFont("Agri-Italic", str(italic)))
        pdfmetrics.registerFont(TTFont("Agri-BoldItalic", str(bold_italic)))
        pdfmetrics.registerFontFamily(
            "Agri",
            normal="Agri",
            bold="Agri-Bold",
            italic="Agri-Italic",
            boldItalic="Agri-BoldItalic",
        )
        return "Agri", "Agri-Bold"
    return "Helvetica", "Helvetica-Bold"


BODY_FONT, BOLD_FONT = register_fonts()


class ProjectDocTemplate(BaseDocTemplate):
    def __init__(self, filename):
        super().__init__(
            filename,
            pagesize=A4,
            leftMargin=16 * mm,
            rightMargin=16 * mm,
            topMargin=16 * mm,
            bottomMargin=15 * mm,
            title="AgriHelper - Project Information",
            author="HT-001Farmxcell",
            subject="Technical and product summary of the AgriHelper project",
        )
        frame = Frame(
            self.leftMargin,
            self.bottomMargin,
            self.width,
            self.height,
            id="main",
            leftPadding=0,
            rightPadding=0,
            topPadding=0,
            bottomPadding=0,
        )
        self.addPageTemplates(PageTemplate(id="report", frames=[frame], onPage=draw_page))


def draw_leaf(canvas, x, y, scale=1.0, fill=SPROUT):
    canvas.saveState()
    canvas.setFillColor(fill)
    canvas.setStrokeColor(fill)
    canvas.translate(x, y)
    canvas.rotate(18)
    canvas.ellipse(-9 * scale, -3 * scale, 9 * scale, 3 * scale, fill=1, stroke=0)
    canvas.setLineWidth(max(0.5, scale))
    canvas.line(-8 * scale, -2 * scale, 10 * scale, -8 * scale)
    canvas.restoreState()


def draw_page(canvas, doc):
    width, height = A4
    canvas.saveState()
    canvas.setFillColor(CREAM)
    canvas.rect(0, 0, width, height, fill=1, stroke=0)

    if doc.page == 1:
        canvas.setFillColor(FOREST)
        canvas.rect(0, height - 10 * mm, width, 10 * mm, fill=1, stroke=0)
        canvas.setFillColor(colors.HexColor("#E4F0DF"))
        canvas.circle(width - 21 * mm, height - 42 * mm, 30 * mm, fill=1, stroke=0)
        canvas.setFillColor(colors.HexColor("#EEF5EA"))
        canvas.circle(11 * mm, 21 * mm, 35 * mm, fill=1, stroke=0)
        draw_leaf(canvas, width - 27 * mm, height - 40 * mm, 2.1)
        draw_leaf(canvas, width - 17 * mm, height - 48 * mm, 1.5, LEAF)
    else:
        canvas.setFillColor(FOREST)
        canvas.rect(0, height - 5 * mm, width, 5 * mm, fill=1, stroke=0)
        canvas.setStrokeColor(LINE)
        canvas.line(16 * mm, 10 * mm, width - 16 * mm, 10 * mm)
        canvas.setFont(BODY_FONT, 7.2)
        canvas.setFillColor(MUTED)
        canvas.drawString(16 * mm, 6.6 * mm, "AgriHelper - Project Information")
        canvas.drawRightString(width - 16 * mm, 6.6 * mm, str(doc.page))
    canvas.restoreState()


styles = getSampleStyleSheet()
styles.add(ParagraphStyle(
    name="Kicker", fontName=BOLD_FONT, fontSize=8.2, leading=10,
    textColor=LEAF, spaceAfter=8, tracking=1.1, uppercase=True,
))
styles.add(ParagraphStyle(
    name="ReportTitle", fontName=BOLD_FONT, fontSize=39, leading=42,
    textColor=FOREST, spaceAfter=9,
))
styles.add(ParagraphStyle(
    name="Subtitle", fontName=BODY_FONT, fontSize=17, leading=20,
    textColor=LEAF, spaceAfter=20,
))
styles.add(ParagraphStyle(
    name="H1Report", fontName=BOLD_FONT, fontSize=19, leading=22,
    textColor=FOREST, spaceAfter=12,
))
styles.add(ParagraphStyle(
    name="H2Report", fontName=BOLD_FONT, fontSize=11.2, leading=14,
    textColor=LEAF, spaceBefore=5, spaceAfter=5,
))
styles.add(ParagraphStyle(
    name="BodyReport", fontName=BODY_FONT, fontSize=9.2, leading=13,
    textColor=INK, spaceAfter=7,
))
styles.add(ParagraphStyle(
    name="SmallReport", fontName=BODY_FONT, fontSize=7.6, leading=10.2,
    textColor=MUTED, spaceAfter=5,
))
styles.add(ParagraphStyle(
    name="Lede", fontName=BODY_FONT, fontSize=11.2, leading=16,
    textColor=colors.HexColor("#34483A"), spaceAfter=12,
))
styles.add(ParagraphStyle(
    name="CardHead", fontName=BOLD_FONT, fontSize=10.2, leading=12,
    textColor=LEAF, spaceAfter=4,
))
styles.add(ParagraphStyle(
    name="CardBody", fontName=BODY_FONT, fontSize=8.2, leading=11,
    textColor=INK, spaceAfter=2,
))
styles.add(ParagraphStyle(
    name="DarkHead", fontName=BOLD_FONT, fontSize=10.2, leading=12,
    textColor=WHITE, spaceAfter=4,
))
styles.add(ParagraphStyle(
    name="DarkBody", fontName=BODY_FONT, fontSize=8.2, leading=11,
    textColor=colors.HexColor("#EAF4E8"), spaceAfter=2,
))
styles.add(ParagraphStyle(
    name="Arrow", fontName=BOLD_FONT, fontSize=18, leading=20,
    textColor=LEAF, alignment=TA_CENTER,
))
styles.add(ParagraphStyle(
    name="TableHead", fontName=BOLD_FONT, fontSize=7.3, leading=9,
    textColor=WHITE, alignment=TA_LEFT,
))
styles.add(ParagraphStyle(
    name="TableBody", fontName=BODY_FONT, fontSize=7.4, leading=9.5,
    textColor=INK,
))
styles.add(ParagraphStyle(
    name="TableStrong", fontName=BOLD_FONT, fontSize=7.4, leading=9.5,
    textColor=FOREST,
))
styles.add(ParagraphStyle(
    name="Metric", fontName=BOLD_FONT, fontSize=18, leading=19,
    textColor=WHITE, alignment=TA_CENTER, spaceAfter=2,
))
styles.add(ParagraphStyle(
    name="MetricLabel", fontName=BODY_FONT, fontSize=6.9, leading=8.5,
    textColor=colors.HexColor("#DDE9DD"), alignment=TA_CENTER,
))
styles.add(ParagraphStyle(
    name="CodeBlock", fontName="Courier", fontSize=7.1, leading=10,
    textColor=colors.HexColor("#EAF4E8"), leftIndent=0,
))


def p(text, style="BodyReport"):
    return Paragraph(text, styles[style])


def bullets(items, level=0, font_size=8.4):
    style = ParagraphStyle(
        f"Bullet{level}-{font_size}",
        parent=styles["CardBody"],
        fontSize=font_size,
        leading=font_size * 1.34,
        leftIndent=0,
        spaceAfter=1,
    )
    return ListFlowable(
        [ListItem(Paragraph(item, style), leftIndent=8) for item in items],
        bulletType="bullet",
        start="circle",
        bulletFontName=BODY_FONT,
        bulletFontSize=5.5,
        leftIndent=11,
        bulletOffsetY=1,
        spaceAfter=3,
    )


def box(content, background=WHITE, border=LINE, padding=8):
    table = Table([[content]], colWidths=[None])
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), background),
        ("BOX", (0, 0), (-1, -1), 0.8, border),
        ("LEFTPADDING", (0, 0), (-1, -1), padding),
        ("RIGHTPADDING", (0, 0), (-1, -1), padding),
        ("TOPPADDING", (0, 0), (-1, -1), padding),
        ("BOTTOMPADDING", (0, 0), (-1, -1), padding),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ]))
    return table


def two_cards(left, right, widths=None):
    widths = widths or [87 * mm, 87 * mm]
    table = Table([[left, right]], colWidths=widths, hAlign="LEFT")
    table.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 0),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (0, 0), 5),
        ("LEFTPADDING", (1, 0), (1, 0), 5),
    ]))
    return table


def section(kicker, title):
    return [p(kicker.upper(), "Kicker"), p(title, "H1Report")]


def feature_table():
    rows = [
        [p("Module", "TableHead"), p("User value", "TableHead"), p("Current implementation", "TableHead")],
        ["Crop information", "Choose and understand crops, seasons, soil, water, duration, yield, diseases, and practices.", "PostgreSQL catalog with search, filters, details, translations, and admin maintenance."],
        ["Fertilizer guidance", "Understand nutrients, dosage, timing, methods, benefits, and precautions.", "Localized, searchable catalog with product imagery, detail views, and administrator-managed records."],
        ["Weather intelligence", "Plan irrigation, spraying, and crop protection around current conditions.", "Open-Meteo forecasts, geocoding, GPS lookup, five-day view, saved location, and rule-based farm alerts."],
        ["Government loans", "Compare support schemes, rates, benefits, and application information.", "Database-backed loan catalog with filtering, translations, and admin maintenance."],
        ["Market prices", "Review arrivals and minimum, maximum, and average prices by crop, market, and date.", "Live MSAMB ingestion, cache, PostgreSQL history, Agmarknet backfill, monthly chart, filters, and PDF export."],
        ["Smart calendar", "Follow preplanned crop activities and see planting options for the period.", "Localized database profiles, crop/year selection, monthly activities, history, and weather context."],
        ["Disease detection", "Upload a leaf image for a probable condition and conservative guidance.", "10 MB limit; preloaded TensorFlow model; 38 classes; localized guidance; history and analytics."],
    ]
    formatted = [rows[0]]
    for name, value, implementation in rows[1:]:
        formatted.append([
            p(f"<b>{name}</b>", "TableStrong"),
            p(value, "TableBody"),
            p(implementation, "TableBody"),
        ])
    table = Table(formatted, colWidths=[30 * mm, 62 * mm, 86 * mm], repeatRows=1)
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), FOREST),
        ("GRID", (0, 0), (-1, -1), 0.4, LINE),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [WHITE, colors.HexColor("#F4F7F2")]),
    ]))
    return table


def build_story():
    story = []

    # Cover
    story += [Spacer(1, 28 * mm)]
    story += [p("HT-001FARMXCELL", "Kicker"), p("AgriHelper", "ReportTitle")]
    story += [p("Smart Crop &amp; Farming Assistant", "Subtitle")]
    cover_text = p(
        "A web platform that brings crop knowledge, fertilizer guidance, live weather, "
        "Maharashtra market prices, crop calendars, government loan information, and "
        "AI-assisted plant-disease screening into one farmer-focused experience.",
        "Lede",
    )
    story += [box(cover_text, colors.HexColor("#FFFFFF"), colors.HexColor("#C9DBC6"), 13)]
    story += [Spacer(1, 46 * mm)]
    meta = [
        [p("<b>Document</b>", "SmallReport"), p("Project Information Report", "SmallReport")],
        [p("<b>Prepared</b>", "SmallReport"), p("17 December 2026", "SmallReport")],
        [p("<b>Repository</b>", "SmallReport"), p("vaishnavikale1246-cyber/HT-001Farmxcell", "SmallReport")],
        [p("<b>Basis</b>", "SmallReport"), p("Current repository code and documentation", "SmallReport")],
    ]
    meta_table = Table(meta, colWidths=[28 * mm, 110 * mm], hAlign="LEFT")
    meta_table.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 2),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2),
    ]))
    story += [meta_table, PageBreak()]

    # Executive summary
    story += section("01 - Executive summary", "One platform for practical farm decisions")
    story += [p(
        "AgriHelper is a responsive, multilingual farming-information application aimed at reducing "
        "the friction farmers face when moving between crop advice, local conditions, market "
        "information, finance, and disease guidance. The current implementation is a Flask-backed "
        "single-page web application with PostgreSQL persistence and a bundled TensorFlow image classifier.",
        "Lede",
    )]
    metric_cells = []
    for value, label in [
        ("7", "farmer-facing decision modules"),
        ("3", "interface languages"),
        ("38", "PlantVillage model classes"),
        ("20/20", "tests passing on 17 Dec 2026"),
    ]:
        metric_cells.append([p(value, "Metric"), p(label, "MetricLabel")])
    metrics = Table([metric_cells], colWidths=[43.5 * mm] * 4, rowHeights=[27 * mm])
    metrics.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), FOREST),
        ("BOX", (0, 0), (-1, -1), 1, CREAM),
        ("INNERGRID", (0, 0), (-1, -1), 2, CREAM),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]))
    story += [metrics, Spacer(1, 4 * mm)]
    problems = box([
        p("Problem addressed", "CardHead"),
        bullets([
            "Agricultural information is scattered across different sources.",
            "Weather, prices, and crop schedules are time-sensitive.",
            "Fertilizer misuse can raise cost and harm crops.",
            "Loan schemes and technical guidance can be difficult to navigate.",
            "Early disease symptoms are hard to interpret without local expertise.",
        ]),
    ], MINT)
    value = box([
        p("Proposed value", "CardHead"),
        bullets([
            "A single dashboard designed around farmer tasks.",
            "Searchable, translated reference information.",
            "Live and historical Maharashtra market-price context.",
            "Weather-aware alerts and calendar planning.",
            "Photo screening with conservative treatment guidance.",
        ]),
    ])
    story += [two_cards(problems, value), Spacer(1, 4 * mm)]
    story += [box(p(
        "<b>Current status.</b> The repository is a substantial development prototype, not a finished "
        "production deployment. Core features exist and automated tests pass, but deployment hardening, "
        "baseline database provisioning, security controls, field validation, and operational monitoring "
        "remain important before public use.",
        "BodyReport",
    ), MINT, LEAF, 9)]
    story += [p("Primary audiences", "H2Report"), p(
        "Farmers and farm advisors are the main users. Administrators maintain crop, fertilizer, loan, "
        "calendar, and translation data and can review aggregated activity. The responsive interface is "
        "designed for desktop and mobile browsers.",
    ), PageBreak()]

    # Capabilities
    story += section("02 - Product capabilities", "What the application currently provides")
    story += [feature_table(), Spacer(1, 4 * mm)]
    access = box([
        p("Access and personalization", "CardHead"),
        p("Guests can view the feature catalogue. Registration and login use PostgreSQL accounts, "
          "hashed passwords, role checks, a language preference, and persistent Flask sessions. Roles "
          "are <b>user</b> and <b>admin</b>.", "CardBody"),
    ], colors.HexColor("#F7FAF6"), BLUE)
    admin = box([
        p("Administration and analytics", "CardHead"),
        p("Administrators can manage crops, fertilizers, loans, and translations; initialize supporting "
          "schemas; and review activity and disease-detection analytics. Public registration cannot grant "
          "administrator access.", "CardBody"),
    ], colors.HexColor("#FFF9EF"), AMBER)
    story += [two_cards(access, admin), PageBreak()]

    # Architecture
    story += section("03 - System architecture", "How the major parts work together")
    arch_data = [[
        box([p("Farmer browser", "CardHead"), p("HTML5, CSS3, vanilla JavaScript, client-side routing, responsive UI, and three interface languages.", "CardBody")], WHITE),
        p("&#8594;", "Arrow"),
        box([p("Flask application", "DarkHead"), p("Authentication, sessions, JSON endpoints, form actions, localization, validation, CLI commands, and static assets.", "DarkBody")], FOREST, FOREST),
        p("&#8596;", "Arrow"),
        box([p("PostgreSQL", "CardHead"), p("Users, catalogs, translations, calendars, market history, farm activity, and detection history.", "CardBody")], WHITE),
    ], [
        box([p("Administrator browser", "CardHead"), p("Server-rendered management pages plus analytics and translation tools.", "CardBody")], WHITE),
        "",
        box([p("Application services", "DarkHead"), p("Calendar generation, market normalization, caching, translations, analytics, disease guidance, and model runtime.", "DarkBody")], FOREST, FOREST),
        "",
        box([p("TensorFlow model", "CardHead"), p("Bundled Keras classifier and class map, preloaded in a background thread.", "CardBody")], WHITE),
    ]]
    # Make text inside dark boxes readable.
    for row in arch_data:
        for cell in row:
            if isinstance(cell, Table):
                pass
    arch = Table(arch_data, colWidths=[39 * mm, 9 * mm, 58 * mm, 9 * mm, 59 * mm], rowHeights=[34 * mm, 31 * mm])
    arch.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("ALIGN", (1, 0), (1, -1), "CENTER"),
        ("ALIGN", (3, 0), (3, -1), "CENTER"),
        ("TEXTCOLOR", (1, 0), (1, -1), LEAF),
        ("TEXTCOLOR", (3, 0), (3, -1), LEAF),
        ("LEFTPADDING", (0, 0), (-1, -1), 1),
        ("RIGHTPADDING", (0, 0), (-1, -1), 1),
        ("TOPPADDING", (0, 0), (-1, -1), 2),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2),
    ]))
    story += [arch, Spacer(1, 5 * mm), p("External data paths", "H2Report")]
    external = []
    for title, text in [
        ("Open-Meteo", "Browser-side geocoding and forecasts; BigDataCloud supplies GPS-derived place labels."),
        ("MSAMB", "Flask fetches and normalizes the Maharashtra daily report, caches it, and stores history."),
        ("Agmarknet", "A CLI backfills missing Maharashtra dates without replacing richer MSAMB records."),
    ]:
        external.append(box([p(title, "CardHead"), p(text, "CardBody")]))
    ext_table = Table([external], colWidths=[58 * mm] * 3)
    ext_table.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 3),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3),
    ]))
    story += [ext_table, Spacer(1, 4 * mm), p("Example: live market-price flow", "H2Report")]
    flow_labels = [
        "1. Farmer opens Market Price.",
        "2. Flask checks cache and freshness.",
        "3. MSAMB rows are normalized and stored.",
        "4. History is merged and localized.",
        "5. Browser filters, charts, or exports.",
    ]
    flow = Table([[box(p(label, "SmallReport"), WHITE, LINE, 5) for label in flow_labels]], colWidths=[34.8 * mm] * 5)
    flow.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 2),
        ("RIGHTPADDING", (0, 0), (-1, -1), 2),
    ]))
    story += [flow, Spacer(1, 4 * mm), box(p(
        "<b>Background work.</b> Market snapshots synchronize hourly by default under a PostgreSQL "
        "advisory lock. The disease model warms when Flask starts so the first upload avoids full model-loading latency.",
        "SmallReport",
    ), MINT, LEAF, 7), PageBreak()]

    # Technology and data
    story += section("04 - Technology and data", "Implementation stack")
    stack_rows = []
    stack_data = [
        ("Frontend", "HTML5, CSS3, and vanilla JavaScript; client-side routing and modular feature scripts."),
        ("Backend", "Python and Flask, with Werkzeug password hashing and upload helpers."),
        ("Database", "PostgreSQL through psycopg2; lazy request connections plus independent worker connections."),
        ("Machine learning", "TensorFlow/Keras model; NumPy and Pillow for image processing."),
        ("Integrations", "Open-Meteo, BigDataCloud reverse geocoding, MSAMB, and Agmarknet."),
        ("HTTP/data", "Flask JSON, gzip support, requests for Agmarknet, and Python URL libraries for MSAMB."),
        ("Operations", "Flask CLI commands for database checks, roles, translations, calendar, analytics, and market history."),
    ]
    for label, text in stack_data:
        stack_rows.append([p(f"<b>{label}</b>", "TableStrong"), p(text, "TableBody")])
    stack = Table(stack_rows, colWidths=[35 * mm, 139 * mm])
    stack.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.35, LINE),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ("ROWBACKGROUNDS", (0, 0), (-1, -1), [WHITE, colors.HexColor("#F4F7F2")]),
    ]))
    story += [stack, Spacer(1, 5 * mm)]
    model_rows = [
        ["Training source", "PlantVillage raw/color"], ["Input size", "160 x 160 pixels"],
        ["Classes", "38 crop/condition labels"], ["Training recorded", "1 head epoch; no fine-tuning epoch"],
        ["Validation accuracy", "87.49%"], ["Validation top-3", "98.09%"],
        ["Runtime artifact", "10.2 MB Keras model"],
    ]
    model_table = Table([[p(f"<b>{a}</b>", "SmallReport"), p(b, "SmallReport")] for a, b in model_rows], colWidths=[31 * mm, 49 * mm])
    model_table.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.35, LINE),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]))
    model_card = box([
        p("Disease-model snapshot", "CardHead"), model_table,
        p("Figures are from the bundled training report, not independent field validation.", "SmallReport"),
    ], MINT)
    locale_card = box([
        p("Localization model", "CardHead"),
        p("The interface supports <b>English, Hindi, and Marathi</b>. Static interface text lives in the "
          "frontend i18n module, while catalog and calendar fields can be translated through database "
          "tables and administrator tools.", "CardBody"),
        p("Market crop, committee, unit, and grade names are normalized before localization so filters "
          "and charts can combine records written in different source languages.", "CardBody"),
    ])
    story += [two_cards(model_card, locale_card), Spacer(1, 4 * mm)]
    story += [box(p(
        "<b>Agronomic safety.</b> Disease guidance avoids presenting fertilizer as a cure for fungal, "
        "bacterial, viral, or mite damage. Serious or uncertain field problems should be confirmed with "
        "a qualified local agricultural expert.", "SmallReport"), MINT, LEAF, 7), PageBreak()]

    # Setup
    story += section("05 - Setup and operation", "Local development workflow")
    prereq = box([p("Prerequisites", "CardHead"), bullets([
        "Python environment compatible with the listed dependencies",
        "PostgreSQL server and an application database",
        "Network access for live weather and market information",
    ])], MINT)
    deps = box([p("Python dependencies", "CardHead"), p(
        "Flask, psycopg2-binary, TensorFlow, NumPy, Pillow, and requests.", "CardBody")])
    story += [two_cards(prereq, deps), Spacer(1, 3 * mm)]
    setup_blocks = [
        ("1. Create the environment and install packages", "python -m venv .venv<br/>.\\.venv\\Scripts\\Activate.ps1<br/>python -m pip install -r requirements.txt"),
        ("2. Configure secrets and PostgreSQL", "$env:SECRET_KEY = \"replace-with-a-long-random-secret\"<br/>$env:DB_NAME = \"AgriHelper\"<br/>$env:DB_USER = \"postgres\"<br/>$env:DB_PASSWORD = \"your-postgresql-password\"<br/>python -m flask --app app check-db"),
        ("3. Initialize additive feature tables", "python -m flask --app app init-translations<br/>python -m flask --app app seed-crop-translations<br/>python -m flask --app app seed-fertilizer-translations<br/>python -m flask --app app seed-loan-translations<br/>python -m flask --app app init-calendar<br/>python -m flask --app app init-market-history<br/>python -m flask --app app init-analytics"),
        ("4. Run and verify", "python -m flask --app app run --debug<br/>python -m unittest discover -v -p \"test_*.py\""),
    ]
    for heading, code in setup_blocks:
        story += [p(heading, "H2Report"), box(p(code, "CodeBlock"), colors.HexColor("#183526"), colors.HexColor("#183526"), 7)]
    story += [Spacer(1, 3 * mm), box(p(
        "<b>Database provisioning gap.</b> The repository includes schemas for translations, calendar, market "
        "history, and analytics, but not one complete baseline migration for the core users, crops, fertilizers, "
        "and loans tables. A reproducible deployment should add a versioned baseline migration and seed process.",
        "SmallReport",
    ), colors.HexColor("#FFF9EF"), AMBER, 8), PageBreak()]

    # Quality and security
    story += section("06 - Quality, security and limitations", "What is verified - and what should improve")
    verified = box([
        p("Verified on 17 December 2026", "CardHead"),
        p("<b>20 of 20 automated tests passed</b> in the repository virtual environment.", "CardBody"),
        bullets([
            "Disease guidance completeness and safe fertilizer wording",
            "Fertilizer-image mapping and fallback assets",
            "Guest and authenticated session behavior",
            "MSAMB/Agmarknet normalization, history merging, and chart aliases",
        ], font_size=7.8),
        p("This focused unit suite is not full end-to-end, accessibility, load, security, or browser certification.", "SmallReport"),
    ], MINT)
    controls = box([
        p("Positive controls already present", "CardHead"),
        bullets([
            "Werkzeug password hashing",
            "HTTP-only, SameSite=Lax session cookies",
            "Role checks; no admin through public registration",
            "10 MB upload limit and image extensions",
            "Parameterized SQL in reviewed routes",
            "Stale market-data fallback",
            "Conservative disease guidance",
        ], font_size=7.8),
    ])
    story += [two_cards(verified, controls), Spacer(1, 4 * mm), p("Priority risks and recommendations", "H2Report")]
    risks = [
        ("HIGH", colors.HexColor("#A34437"), "Remove unsafe defaults.", "Flask currently falls back to secret123 and database password root. Production startup should fail when secrets are missing."),
        ("HIGH", colors.HexColor("#A34437"), "Add CSRF protection.", "State-changing forms and authenticated POST endpoints need CSRF tokens and consistent authorization."),
        ("HIGH", colors.HexColor("#A34437"), "Validate outside PlantVillage.", "Collect representative field images, measure per-class precision/recall, and define an abstention threshold."),
        ("MEDIUM", AMBER, "Shorten and secure sessions.", "Replace the 3,650-day default with secure HTTPS cookies, rotation, and admin re-authentication."),
        ("MEDIUM", AMBER, "Create production assets.", "Add WSGI/reverse-proxy config, logs, health checks, backups, migrations, and dependency pinning."),
        ("MEDIUM", AMBER, "Harden uploads.", "Validate decoded content; consider scanning, rate limiting, retention rules, and abuse protections."),
        ("LOWER", BLUE, "Keep documentation aligned.", "Older documents describe a frontend-only app and conflicting weather providers; current code is the source of truth."),
    ]
    risk_rows = []
    for level, color, title, detail in risks:
        badge = Table([[p(level, "TableHead")]], colWidths=[20 * mm])
        badge.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, -1), color),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("ALIGN", (0, 0), (-1, -1), "CENTER"),
            ("TOPPADDING", (0, 0), (-1, -1), 4),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ]))
        risk_rows.append([badge, p(f"<b>{title}</b> {detail}", "SmallReport")])
    risk_table = Table(risk_rows, colWidths=[24 * mm, 150 * mm])
    risk_table.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 2),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
        ("LINEBELOW", (0, 0), (-1, -2), 0.35, LINE),
    ]))
    story += [risk_table, Spacer(1, 3 * mm), box(p(
        "<b>External availability.</b> Weather, reverse geocoding, MSAMB, and Agmarknet are third-party "
        "dependencies. The production UX should identify stale or unavailable data and avoid presenting "
        "advisory information as a guarantee.", "SmallReport"), MINT, LEAF, 7), PageBreak()]

    # Roadmap and sources
    story += section("07 - Roadmap and source notes", "Recommended path toward release")
    phases = []
    for title, items in [
        ("1 - Reproducible foundation", ["Baseline database migration", "Locked dependencies", "Environment validation", "CI test execution", "Updated README and runbook"]),
        ("2 - Secure pilot", ["CSRF and rate limiting", "HTTPS-only secure cookies", "Audit logs and backups", "Accessibility review", "Supervised user pilot"]),
        ("3 - Evidence-led scale", ["Field model evaluation", "Regional content governance", "Monitoring and alerting", "Offline/low-bandwidth design", "Measured farmer outcomes"]),
    ]:
        phases.append(box([p(title, "CardHead"), bullets(items, font_size=7.7)]))
    phase_table = Table([phases], colWidths=[58 * mm] * 3)
    phase_table.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 3),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3),
    ]))
    story += [phase_table, Spacer(1, 5 * mm), p("Repository sources reviewed", "H2Report")]
    sources = [
        "README.md - overview and operational notes",
        "PROJECT_DETAILS.md - earlier project narrative",
        "app.py - Flask routes, authentication, APIs, CLI, and admin behavior",
        "js/app.js and js/pages.js - SPA routing and page composition",
        "js/weather.js - Open-Meteo and location integrations",
        "js/calendar.js - calendar user experience",
        "js/market-prices.js - price filters, chart, rendering, and PDF action",
        "market_price_service.py - MSAMB/Agmarknet ingestion and caching",
        "calendar_service.py - calendar construction",
        "translation_service.py - languages and localized fields",
        "disease_model_runtime.py and predict.py - model lifecycle and inference",
        "disease_guidance.py - localized, conservative recommendations",
        "models/disease_training_report.json - recorded model metrics",
        "requirements.txt - Python runtime dependencies",
        "test_*.py - focused automated verification",
        "*.sql - additive feature schemas and seed data",
    ]
    source_rows = []
    half = (len(sources) + 1) // 2
    for i in range(half):
        left = p(f"- {sources[i]}", "SmallReport")
        right = p(f"- {sources[i + half]}", "SmallReport") if i + half < len(sources) else ""
        source_rows.append([left, right])
    source_table = Table(source_rows, colWidths=[87 * mm, 87 * mm])
    source_table.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 1),
        ("RIGHTPADDING", (0, 0), (-1, -1), 7),
        ("TOPPADDING", (0, 0), (-1, -1), 1),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 1),
    ]))
    story += [source_table, Spacer(1, 5 * mm)]
    identity = box([
        p("Project identity", "CardHead"),
        p("<b>Name:</b> AgriHelper - Smart Crop &amp; Farming Assistant<br/>"
          "<b>Hackathon:</b> HT-001Farmxcell<br/>"
          "<b>Repository:</b> github.com/vaishnavikale1246-cyber/HT-001Farmxcell<br/>"
          "<b>Positioning:</b> farmer-focused decision-support and information platform", "CardBody"),
    ], MINT)
    story += [identity, Spacer(1, 4 * mm), p(
        "This document is a technical and product summary, not agronomic, medical, legal, financial, "
        "or investment advice. Live prices and weather remain subject to their source systems.", "SmallReport")]
    return story


def main():
    doc = ProjectDocTemplate(str(OUTPUT))
    doc.build(build_story())
    print("Created AgriHelper_Project_Information.pdf")


if __name__ == "__main__":
    main()
