import os
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import imageio.v2 as imageio

W, H = 1920, 1080
FPS = 24

OUT_DIR = r"c:\Users\alzahraa\Downloads\LINKDIN\olist-ecommerce-analytics-nti-graduation-project\Project_Showcase"
SCR_DIR = r"c:\Users\alzahraa\Downloads\LINKDIN\olist-ecommerce-analytics-nti-graduation-project\Screenshots"
os.makedirs(OUT_DIR, exist_ok=True)
OUT_MP4 = os.path.join(OUT_DIR, "Olist_Project_Showcase.mp4")

NAVY_DARK = (7, 19, 36)
NAVY_MID = (13, 34, 64)
ELECTRIC_BLUE = (0, 168, 255)
TEAL = (20, 184, 166)
WHITE = (248, 250, 252)
SLATE = (148, 163, 184)
CARD_BG = (15, 39, 72)
BORDER = (30, 64, 115)

def load_font(size, bold=False):
    candidates = [
        r"C:\Windows\Fonts\segoeuib.ttf" if bold else r"C:\Windows\Fonts\segoeui.ttf",
        r"C:\Windows\Fonts\arialbd.ttf" if bold else r"C:\Windows\Fonts\arial.ttf",
    ]
    for p in candidates:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

F_H1 = load_font(64, bold=True)
F_H2 = load_font(44, bold=True)
F_H3 = load_font(32, bold=True)
F_BODY = load_font(26, bold=False)
F_SMALL = load_font(22, bold=False)
F_TAG = load_font(22, bold=True)

def base_canvas():
    img = Image.new("RGB", (W, H), NAVY_DARK)
    draw = ImageDraw.Draw(img)
    # Subtle gridlines
    for x in range(0, W, 120):
        draw.line([(x, 0), (x, H)], fill=(12, 30, 56), width=1)
    for y in range(0, H, 120):
        draw.line([(0, y), (W, y)], fill=(12, 30, 56), width=1)
    # Top accent bar
    draw.rectangle([0, 0, W, 6], fill=ELECTRIC_BLUE)
    # Footer bar
    draw.text((60, H - 48), "Olist E-Commerce Data Analysis  |  NTI Graduation Project", font=F_SMALL, fill=SLATE)
    draw.text((W - 360, H - 48), "Abdelhamid Elsaeidi", font=F_SMALL, fill=ELECTRIC_BLUE)
    return img, draw

def draw_wrapped(draw, text, x, y, max_w, font, fill, line_gap=10):
    words = text.split(" ")
    lines = []
    cur = ""
    for w in words:
        test = (cur + " " + w).strip()
        bbox = draw.textbbox((0, 0), test, font=font)
        if bbox[2] - bbox[0] <= max_w:
            cur = test
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    for ln in lines:
        draw.text((x, y), ln, font=font, fill=fill)
        bbox = draw.textbbox((0, 0), ln, font=font)
        y += (bbox[3] - bbox[1]) + line_gap
    return y

def draw_pill(draw, x, y, text, bg=CARD_BG, border=ELECTRIC_BLUE, fg=ELECTRIC_BLUE):
    bbox = draw.textbbox((0, 0), text, font=F_TAG)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    pad_x, pad_y = 22, 10
    draw.rounded_rectangle([x, y, x + tw + 2*pad_x, y + th + 2*pad_y], radius=24, fill=bg, outline=border, width=2)
    draw.text((x + pad_x, y + pad_y - 2), text, font=F_TAG, fill=fg)
    return x + tw + 2*pad_x + 16

def slide_intro():
    img, draw = base_canvas()
    draw_pill(draw, 120, 220, "NTI GRADUATION PROJECT  •  BUSINESS INTELLIGENCE & DATA ANALYTICS")
    draw.text((120, 310), "OLIST E-COMMERCE", font=load_font(82, bold=True), fill=WHITE)
    draw.text((120, 410), "DATA ANALYSIS", font=load_font(82, bold=True), fill=ELECTRIC_BLUE)
    draw.rectangle([120, 525, 340, 532], fill=TEAL)
    draw.text((120, 565), "End-to-End Analytics Pipeline, Star Schema Modeling & Interactive BI", font=F_H3, fill=SLATE)
    draw.text((120, 680), "Presented by: Abdelhamid Elsaeidi", font=F_H2, fill=WHITE)
    draw.text((120, 745), "Team: Abdelhamid Elsaeidi  |  Mahmoud El-Basiony  |  Fares Mohamed", font=F_BODY, fill=SLATE)
    return img

def slide_overview():
    img, draw = base_canvas()
    draw_pill(draw, 90, 80, "01  •  PROJECT OVERVIEW")
    draw.text((90, 155), "Transforming Raw Multi-Table E-Commerce Data Into Insights", font=F_H2, fill=WHITE)
    cards = [
        ("Dataset Scope", "Olist Brazilian E-Commerce public dataset spanning 9 relational tables: 99,441 orders, 112,650 order items, 103,886 payments, and 99,224 reviews."),
        ("Analytical Objectives", "Audit raw data quality, prevent Cartesian fan-out across grains, reconcile payments vs. order value, and deliver executive KPIs."),
        ("Technologies Used", "Microsoft Excel & Power Query  |  SQL (SQLite)  |  Power BI (.pbip & DAX)  |  Python for automated validation."),
        ("Key Safeguard", "Strict grain separation ensures zero double-counting of payments (R$ 16.01M) or review scores (4.09/5.0 avg)."),
    ]
    coords = [(90, 270), (980, 270), (90, 600), (980, 600)]
    for (title, body), (cx, cy) in zip(cards, coords):
        draw.rounded_rectangle([cx, cy, cx + 840, cy + 280], radius=18, fill=CARD_BG, outline=BORDER, width=2)
        draw.rectangle([cx, cy, cx + 8, cy + 280], fill=ELECTRIC_BLUE)
        draw.text((cx + 36, cy + 32), title, font=F_H3, fill=ELECTRIC_BLUE)
        draw_wrapped(draw, body, cx + 36, cy + 92, 760, F_BODY, WHITE, line_gap=12)
    return img

def slide_prep():
    img, draw = base_canvas()
    draw_pill(draw, 90, 80, "02  •  DATA CLEANING & QUALITY VALIDATION")
    draw.text((90, 155), "Audited Pipeline With Full Mathematical Reconciliation", font=F_H2, fill=WHITE)
    items = [
        ("Geolocation Deduplication", "Removed 261,831 exact duplicates (1,000,163 -> 738,332 rows) while keeping raw data untouched."),
        ("ZIP & ID Standardization", "Preserved all 5-digit zip_code_prefix values (99,441 customers, 3,095 sellers) as Text."),
        ("Timestamp Validation", "Flagged all 99,441 orders via Date_Validation_Status without fabricating missing dates."),
        ("Product Categories", "Imputed 610 missing categories as 'Unknown' and retained 100% of order-item joins."),
        ("100% Cross-Tool Match", "Excel Pivot Tables, SQLite queries, and Power BI DAX measures reconcile to the exact cent."),
    ]
    y = 265
    for title, desc in items:
        draw.rounded_rectangle([90, y, 1830, y + 125], radius=14, fill=CARD_BG, outline=BORDER, width=2)
        draw.text((130, y + 22), title, font=F_H3, fill=TEAL)
        draw.text((130, y + 70), desc, font=F_BODY, fill=WHITE)
        y += 145
    return img

def slide_model():
    img, draw = base_canvas()
    draw_pill(draw, 90, 80, "03  •  STAR SCHEMA DATA MODEL")
    draw.text((90, 155), "Grain-Separated Architecture (Zero Fan-Out)", font=F_H2, fill=WHITE)

    # Central Bridge Dim_Orders
    draw.rounded_rectangle([720, 440, 1200, 620], radius=16, fill=(20, 56, 105), outline=ELECTRIC_BLUE, width=3)
    draw.text((760, 470), "Dim_Orders (Bridge)", font=F_H3, fill=ELECTRIC_BLUE)
    draw.text((760, 520), "99,441 Orders  |  SLA & Status", font=F_BODY, fill=WHITE)

    boxes = [
        (110, 270, "Fact_Order_Items", "112,650 rows (Order Item grain)\nPrice, Freight, Order_Value", TEAL),
        (110, 680, "Dim_Products & Dim_Sellers", "32,951 SKUs  |  3,095 Sellers\nSingle-direction (*:1) filters", SLATE),
        (1350, 270, "Fact_Payments_Summary", "99,440 paid orders (R$ 16.01M)\n1:1 Order-level grain", ELECTRIC_BLUE),
        (1350, 680, "Fact_Reviews_Summary", "98,673 reviewed orders (4.09★)\n1:1 Order-level grain", ELECTRIC_BLUE),
        (720, 760, "Dim_Customers & Dim_Date", "99,441 Customers  |  Calendar\nFilters flow cleanly via Dim_Orders", SLATE),
    ]
    for bx, by, title, sub, col in boxes:
        draw.rounded_rectangle([bx, by, bx + 460, by + 180], radius=16, fill=CARD_BG, outline=col, width=2)
        draw.text((bx + 28, by + 26), title, font=F_H3, fill=col)
        draw.text((bx + 28, by + 80), sub, font=F_SMALL, fill=WHITE)

    # Connector lines
    draw.line([(570, 360), (720, 500)], fill=TEAL, width=4)
    draw.line([(340, 680), (340, 450)], fill=SLATE, width=3)
    draw.line([(1350, 360), (1200, 500)], fill=ELECTRIC_BLUE, width=4)
    draw.line([(1350, 770), (1200, 560)], fill=ELECTRIC_BLUE, width=4)
    draw.line([(960, 760), (960, 620)], fill=SLATE, width=4)
    return img

def slide_dashboard(scr_file, page_tag, title, purpose, kpis, insights):
    img, draw = base_canvas()
    draw_pill(draw, 60, 48, page_tag)
    draw.text((60, 118), title, font=F_H2, fill=WHITE)

    # Left: Dashboard screenshot
    scr = Image.open(os.path.join(SCR_DIR, scr_file)).convert("RGB")
    target_w = 1140
    target_h = int(scr.height * (target_w / scr.width))
    scr_resized = scr.resize((target_w, target_h), Image.Resampling.LANCZOS)
    sx, sy = 60, 210
    draw.rounded_rectangle([sx - 4, sy - 4, sx + target_w + 4, sy + target_h + 4], radius=10, outline=ELECTRIC_BLUE, width=3)
    img.paste(scr_resized, (sx, sy))

    # Right: Purpose, KPIs, Insights
    rx = 1245
    rw = 615
    ry = 210

    draw.rounded_rectangle([rx, ry, rx + rw, ry + 150], radius=14, fill=CARD_BG, outline=BORDER, width=2)
    draw.text((rx + 24, ry + 18), "Dashboard Purpose", font=F_TAG, fill=ELECTRIC_BLUE)
    draw_wrapped(draw, purpose, rx + 24, ry + 56, rw - 48, F_SMALL, WHITE, line_gap=8)

    ry += 170
    draw.rounded_rectangle([rx, ry, rx + rw, ry + 260], radius=14, fill=CARD_BG, outline=BORDER, width=2)
    draw.text((rx + 24, ry + 18), "Key Verified KPIs", font=F_TAG, fill=TEAL)
    ky = ry + 58
    for k in kpis:
        draw.text((rx + 24, ky), "• " + k, font=F_SMALL, fill=WHITE)
        ky += 44

    ry += 280
    draw.rounded_rectangle([rx, ry, rx + rw, ry + 250], radius=14, fill=CARD_BG, outline=BORDER, width=2)
    draw.text((rx + 24, ry + 18), "Business Insights", font=F_TAG, fill=ELECTRIC_BLUE)
    iy = ry + 58
    for ins in insights:
        iy = draw_wrapped(draw, "• " + ins, rx + 24, iy, rw - 48, F_SMALL, WHITE, line_gap=6)
        iy += 8
    return img

def slide_tech_team():
    img, draw = base_canvas()
    draw_pill(draw, 90, 80, "08  •  TECHNOLOGIES & PROJECT TEAM")
    draw.text((90, 155), "Built With Industry-Standard Analytics Tools", font=F_H2, fill=WHITE)

    techs = [
        ("Microsoft Excel", "Data Quality Audit, Master Dataset & 6 Native Pivot Tables"),
        ("SQL (SQLite)", "Relational Querying, JOINs, Aggregations & Reconciliation"),
        ("Power BI (.pbip)", "Star Schema Model, Power Query M, DAX & 4-Page Dashboard"),
        ("Python", "Automated Data Cleaning, Validation & Audit Checks"),
    ]
    tx = 90
    for name, desc in techs:
        draw.rounded_rectangle([tx, 260, tx + 410, 500], radius=16, fill=CARD_BG, outline=ELECTRIC_BLUE, width=2)
        draw.text((tx + 28, 295), name, font=F_H3, fill=ELECTRIC_BLUE)
        draw_wrapped(draw, desc, tx + 28, 360, 354, F_SMALL, WHITE, line_gap=10)
        tx += 440

    draw.rounded_rectangle([90, 560, 1830, 910], radius=18, fill=CARD_BG, outline=TEAL, width=2)
    draw.text((130, 595), "NTI GRADUATION PROJECT — TEAM MEMBERS", font=F_TAG, fill=TEAL)
    draw.text((130, 660), "Abdelhamid Elsaeidi", font=F_H2, fill=WHITE)
    draw.text((130, 735), "Mahmoud El-Basiony", font=F_H2, fill=WHITE)
    draw.text((130, 810), "Fares Mohamed", font=F_H2, fill=WHITE)
    return img

def slide_closing():
    img, draw = base_canvas()
    draw_pill(draw, 140, 250, "EXPLORE THE COMPLETE PROJECT")
    draw.text((140, 340), "Turning Data Into", font=load_font(76, bold=True), fill=WHITE)
    draw.text((140, 435), "Business Insights", font=load_font(76, bold=True), fill=ELECTRIC_BLUE)
    draw.rectangle([140, 550, 400, 558], fill=TEAL)
    draw.text((140, 600), "Full Source Files, SQL Queries, Excel Pivots & Power BI Project on GitHub:", font=F_H3, fill=SLATE)
    draw.rounded_rectangle([140, 670, 1740, 770], radius=14, fill=CARD_BG, outline=ELECTRIC_BLUE, width=2)
    draw.text((180, 700), "https://github.com/aboodhossam09-ui/olist-ecommerce-analytics-nti-graduation-project", font=F_H3, fill=WHITE)
    return img

slides = [
    (slide_intro(), 5.0),
    (slide_overview(), 7.0),
    (slide_prep(), 7.0),
    (slide_model(), 7.0),
    (slide_dashboard(
        "01_Executive_Performance.png",
        "04  •  DASHBOARD PAGE 01",
        "Executive Performance",
        "High-level commercial tracking of product sales, freight, gross order value, monthly trajectory, and order lifecycle status.",
        [
            "Product Sales: R$ 13.59M",
            "Freight Value: R$ 2.25M (14.2%)",
            "Total Order Value: R$ 15.84M",
            "Unique Orders: 98,666  |  AOV: R$ 160.58",
        ],
        [
            "Peak month reached R$ 1.18M in 2017-11.",
            "Sao Paulo (SP) leads all states with R$ 5.92M (37.4% share).",
        ],
    ), 10.0),
    (slide_dashboard(
        "02_Sales_Customer_Intel.png",
        "05  •  DASHBOARD PAGE 02",
        "Sales & Customer Intelligence",
        "Analyzes annual growth (2016–2018), state-level geographic demand, monthly unique orders, and order-level payment mix.",
        [
            "2016: R$ 57.2K -> 2017: R$ 7.14M -> 2018: R$ 8.64M",
            "Total Payments (Order Level): R$ 16.01M",
            "Credit Card: R$ 12.54M (78.3%)",
            "Boleto: R$ 2.87M  |  Voucher: R$ 379.4K",
        ],
        [
            "SP, RJ, and MG drive over 62% of total Order Value.",
            "Payments modeled at order grain prevent multi-item inflation.",
        ],
    ), 10.0),
    (slide_dashboard(
        "03_Product_Seller_Perf.png",
        "06  •  DASHBOARD PAGE 03",
        "Product & Seller Performance",
        "Evaluates top product categories, item pricing, category sales share, and leading marketplace sellers.",
        [
            "Product Categories: 74  |  Unique SKUs: 32,951",
            "Active Sellers: 3,095",
            "Avg Item Price: R$ 120.65",
            "Top Category: health_beauty (R$ 1.26M, 9.26%)",
        ],
        [
            "Top 3 categories (health_beauty, watches_gifts, bed_bath_table) generate 25.8% of product sales.",
        ],
    ), 10.0),
    (slide_dashboard(
        "04_Delivery_Experience.png",
        "07  •  DASHBOARD PAGE 04",
        "Delivery & Customer Experience",
        "Monitors delivery SLA, late delivery rates by state, review score distribution, and delay-vs-rating correlation.",
        [
            "Avg Delivery Duration: 12.56 days",
            "Late Delivery Rate: 8.11% (7,827 late)",
            "Avg Review Score: 4.09 / 5.0",
            "Reviewed Orders: 98,673 (99.2%)",
        ],
        [
            "On-time orders average 4.29★, while orders delayed 15+ days drop to 1.71★.",
        ],
    ), 10.0),
    (slide_tech_team(), 6.0),
    (slide_closing(), 6.0),
]

# Total duration: 5+7+7+7+10+10+10+10+6+6 = 78 seconds!
writer = imageio.get_writer(OUT_MP4, fps=FPS, codec="libx264", quality=8, macro_block_size=16)

trans_frames = int(FPS * 0.6)
arrays = [np.asarray(img) for img, _ in slides]
durations = [d for _, d in slides]

for i, (arr, dur) in enumerate(zip(arrays, durations)):
    hold_frames = int(round(dur * FPS)) - (trans_frames if i < len(arrays) - 1 else 0)
    for _ in range(max(1, hold_frames)):
        writer.append_data(arr)
    if i < len(arrays) - 1:
        nxt = arrays[i + 1]
        for t in range(1, trans_frames + 1):
            alpha = t / (trans_frames + 1)
            blended = ((1.0 - alpha) * arr + alpha * nxt).astype(np.uint8)
            writer.append_data(blended)

writer.close()
print(f"Video generated: {OUT_MP4} | Total slides: {len(slides)} | Target duration: {sum(durations)}s")
