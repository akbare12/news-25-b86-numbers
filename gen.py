#!/usr/bin/env python3
"""Render the 25 November 2026 world-news front page, 1024x1024.
Build-time only (PIL). main.py copies the finished entry.png.
All facts are for Wednesday 25 November 2026. All text is English.
Story count: 3 heroes + 10 cards + 37 ALSO = 50.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

INK = (18, 22, 32)
PAPER = (250, 247, 238)
NAVY = (16, 32, 64)
RED = (178, 34, 34)
GOLD = (176, 132, 24)
TEAL = (14, 110, 110)
GREY = (90, 94, 104)
LIGHT = (238, 234, 224)
CARD_BG = (255, 255, 255)
GREEN = (26, 122, 54)
AMBER = (166, 110, 0)
CLRED = (178, 34, 34)

# --- HERO TRIO -----------------------------------------------------------
HEROES = [
    {
        "badge": "20%",
        "scene": "tariffs",
        "kicker": "TRADE WAR • WASHINGTON",
        "headline": "TRUMP HITS 14 PARTNERS WITH NEW TARIFFS — CHINA 20%",
        "deck": "USTR unveils duties after an 8-month probe: EU 15%, Vietnam 20%, India 17%.",
        "why": "WHY IT MATTERS: Rewrites global trade a day before Thanksgiving; hearing 25 Jan.",
    },
    {
        "badge": "-6.16%",
        "scene": "kospi",
        "kicker": "MARKETS • SEOUL",
        "headline": "KOSPI CRASHES 6.16% AS AI-CHIP FEARS SPREAD",
        "deck": "Samsung -9.9%, SK Hynix -11.1%; circuit breaker trips; foreigners sell \u20a91.95tn.",
        "why": "WHY IT MATTERS: Wipes out Monday's 6% rally; Taiex -4.8%, Nikkei -2.8% follow.",
    },
    {
        "badge": "AGE 40",
        "scene": "rocket",
        "kicker": "SPACE • JIUQUAN",
        "headline": "PAKISTAN'S ZEESHAN ALI, 40, JOINS TIANGONG STATION",
        "deck": "Shenzhou-24 docks 3.5 hours after launch — first foreign astronaut aboard China's station.",
        "why": "WHY IT MATTERS: China's 18th crewed flight opens Tiangong to the world.",
    },
]

# --- 10 STORY CARDS -------------------------------------------------------
# letter: C = confirmed, R = reported, CL = claim
CARDS = [
    {"badge": "4 DEAD", "letter": "C", "scene": "gaza",
     "headline": "ISRAEL KILLS HAMAS SECURITY CHIEF IN GAZA STRIKE",
     "deck": "Col. Abuelouf, 47, his wife and two daughters die in a Shati camp flat."},
    {"badge": "31 DEAD", "letter": "R", "scene": "cairo",
     "headline": "FUEL TANKER FIRE KILLS 31 ON CAIRO RING ROAD",
     "deck": "Blaze spreads to 27 vehicles; 39 ambulances sent; toll may still rise."},
    {"badge": "76 FREED", "letter": "C", "scene": "cartagena",
     "headline": "76 HOSTAGES FREED AS TROOPS STORM SUPERMARKET",
     "deck": "18-hour siege ends in Cartagena; 1 captor killed, 4 arrested."},
    {"badge": "$740M", "letter": "C", "scene": "solomon",
     "headline": "AUSTRALIA SIGNS $740M SECURITY PACT WITH SOLOMONS",
     "deck": "Treaty bars foreign military bases; Canberra is now 'partner of choice'."},
    {"badge": "9,500 LBS", "letter": "C", "scene": "iowa",
     "headline": "ARMY BLOWS UP 9,500 LBS OF TOXIC EXPLOSIVE",
     "deck": "Entire US stockpile of lead azide destroyed; EPA finds zero lead."},
    {"badge": "90 DAYS", "letter": "C", "scene": "madrid",
     "headline": "ABREGO GARCIA LANDS IN MADRID A FREE MAN",
     "deck": "'I leave with my freedom,' he says; Spain grants a 90-day tourist stay."},
    {"badge": "-3.9%", "letter": "C", "scene": "nvidia",
     "headline": "S&P PUTS NVIDIA ON DOWNGRADE WATCH; SHARES -3.9%",
     "deck": "AA rating at risk within 90 days; stock down 38% from its Oct peak."},
    {"badge": "100TH", "letter": "C", "scene": "macys",
     "headline": "MACY'S PARADE DELAYED BY STORM — A 100-YEAR FIRST",
     "deck": "Nor'easter gusts to 65 mph push the centenary parade to Saturday."},
    {"badge": "9 DEAD", "letter": "R", "scene": "bogor",
     "headline": "9 DEAD, 17 TRAPPED IN FLOODED BOGOR GOLD MINE",
     "deck": "Miners stuck 100 m down since Monday; a river burst its banks."},
    {"badge": "+4.3%", "letter": "C", "scene": "gdp",
     "headline": "US ECONOMY GREW 4.3% IN Q3, REVISED UP",
     "deck": "Consumer confidence at a near two-year high; core inflation 3.3%."},
]

# --- NUMBER STRIP: 6 cells -------------------------------------------------
STRIP = [
    ("20%", "NEW US TARIFF ON CHINA"),
    ("-6.16%", "KOSPI, WORST DAY SINCE JAN"),
    ("9,500 LBS", "LEAD AZIDE BLOWN UP, IOWA"),
    ("76", "HOSTAGES FREED, CARTAGENA"),
    ("31", "KILLED IN CAIRO TANKER FIRE"),
    ("$740M", "AUSTRALIA–SOLOMONS PACT"),
]

# --- ALSO: 37 more stories (letter + one line each) ------------------------
ALSO = [
    ("C", "S&P 500 slips 0.25% as tariffs land"),
    ("C", "Vietnam faces 20% tariff, India 17%"),
    ("C", "EU tariff capped at 15%; Singapore 10%"),
    ("C", "Mexico and Norway spared — for now"),
    ("C", "Brazil Embraer jets hit with 10% duty"),
    ("C", "Tariff hearing set for 25 January"),
    ("C", "China tariff could hit 40% if truce fails 10 Jan"),
    ("C", "62% of voters say tariffs hurt economy: poll"),
    ("C", "Kospi ends at 4,697.51, lowest since 13 Jan"),
    ("C", "Circuit breaker trips at 09:08 in Seoul"),
    ("C", "Foreigners sell \u20a91.95tn of Korean shares"),
    ("C", "Samsung ends at 170,700 won, -9.9%"),
    ("C", "SK Hynix closes at 1,030,000 won, -11.1%"),
    ("C", "Taiex -4.8% as chip rout spreads"),
    ("C", "Nikkei -2.8% in Tokyo sell-off"),
    ("C", "Shenzhou-24: China's 18th crewed flight"),
    ("C", "Tang Hongbo makes third Tiangong visit"),
    ("C", "Ali to stay 5–10 days, return on Shenzhou-23"),
    ("C", "Solomons treaty bans foreign military bases"),
    ("R", "Wale silent on 2022 China pact's fate"),
    ("C", "Second Gaza strike kills 1 in Karama"),
    ("R", "Cairo toll may rise; cause of crash disputed"),
    ("C", "27 vehicles burned in Cairo fire"),
    ("C", "10 hostages freed on Tuesday before raid"),
    ("C", "Nvidia value falls to $3.6tn from $5tn+"),
    ("C", "Nvidia board review into CEO return goes on"),
    ("C", "Parade balloons grounded above 23 mph winds"),
    ("C", "NYC mayor to miss parade after foot surgery"),
    ("C", "Iowa blast date changed three times"),
    ("C", "Court lifted hold on Iowa blast Monday night"),
    ("C", "EPA reads 0.0 lead after Iowa detonation"),
    ("C", "11 miners escaped Bogor flood alive"),
    ("R", "Bogor shaft 100 m deep; mine unlicensed"),
    ("C", "US confidence hits near two-year high"),
    ("C", "Thanksgiving travel peaks as storm nears"),
    ("C", "Nor'easter brings flood warning to NYC"),
    ("C", "US core inflation stuck at 3.3%"),
]

# --- MAP PINS: 13 locations, numbered --------------------------------------
PINS = [
    ("Washington", 0.235, 0.315, 14, 14),
    ("Seoul", 0.815, 0.300, -46, 10),
    ("Jiuquan", 0.745, 0.275, -8, -16),
    ("Taipei", 0.830, 0.385, 10, -4),
    ("Tokyo", 0.875, 0.315, 10, -14),
    ("Gaza", 0.560, 0.415, 10, -6),
    ("Cairo", 0.540, 0.455, -8, 10),
    ("Cartagena", 0.235, 0.560, -70, -6),
    ("New York", 0.265, 0.280, 10, -16),
    ("Madrid", 0.455, 0.300, -58, 2),
    ("Bogor", 0.775, 0.620, 10, -16),
    ("Iowa", 0.185, 0.360, -52, 2),
    ("Honiara", 0.905, 0.640, -30, 12),
]

DATE_CHECK_1 = "DATE CHECK — WEDNESDAY, NOVEMBER 25, 2026"
DATE_CHECK_2 = ("LEFT OUT (NOT 25 NOV): Huawei verdict 24 Nov  •  "
                "PIF Tower attack 24 Nov  •  Sudan strikes 24 Nov  •  "
                "Nvidia CEO reinstated 23 Nov")
FOOTER_SOURCES = "Sources: Reuters, AP, BBC, CNN, Xinhua, Korea Exchange, pm.gov.au"

# --- FONTS -----------------------------------------------------------------
FD = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FDB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(size, bold=False):
    return ImageFont.truetype(FDB if bold else FD, size)


def text_w(draw, s, f):
    return draw.textlength(s, font=f)


def wrap(draw, s, f, maxw):
    """Greedy wrap; every returned line is guaranteed <= maxw."""
    words, lines, cur = s.split(), [], ""
    for wd in words:
        trial = (cur + " " + wd).strip()
        if draw.textlength(trial, font=f) <= maxw:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    # safety: hard-split any line still too wide
    out = []
    for ln in lines:
        while draw.textlength(ln, font=f) > maxw and len(ln) > 1:
            cut = len(ln) // 2
            while cut > 1 and draw.textlength(ln[:cut], font=f) > maxw:
                cut -= 1
            out.append(ln[:cut])
            ln = ln[cut:].strip()
        out.append(ln)
    return out


def draw_lines(draw, lines, x, y, f, fill, lh):
    for ln in lines:
        draw.text((x, y), ln, font=f, fill=fill)
        y += lh
    return y


# --- MINI SCENES (each drawn on its own layer, exactly the box size) -------
def scene_layer(kind, w, h):
    img = Image.new("RGB", (w, h))
    d = ImageDraw.Draw(img)
    sky = {
        "tariffs": (196, 214, 232), "kospi": (24, 42, 72), "rocket": (12, 24, 52),
        "gaza": (226, 206, 178), "cairo": (232, 150, 92), "cartagena": (168, 208, 224),
        "solomon": (120, 190, 210), "iowa": (214, 178, 120), "madrid": (176, 200, 232),
        "nvidia": (20, 30, 44), "macys": (150, 190, 228), "bogor": (96, 140, 96),
        "gdp": (214, 230, 214),
    }[kind]
    d.rectangle([0, 0, w, h], fill=sky)
    if kind == "tariffs":
        d.rectangle([0, h - 26, w, h], fill=(30, 60, 96))  # sea
        for i, c in enumerate([(178, 34, 34), (24, 90, 160), (220, 160, 40)]):
            x0 = 12 + i * 52
            d.rectangle([x0, h - 62, x0 + 46, h - 28], fill=c)
            d.rectangle([x0, h - 62, x0 + 46, h - 28], outline=(255, 255, 255), width=2)
        d.rectangle([w - 66, 8, w - 14, 40], fill=(240, 240, 240))
        d.text((w - 60, 14), "20%", font=font(20, True), fill=RED)
    elif kind == "kospi":
        pts = [(8, 14), (30, 26), (52, 20), (74, 44), (96, 40), (118, 66), (140, 62), (162, 92)]
        d.line(pts, fill=(255, 90, 80), width=4)
        d.polygon([(8, 14)] + pts[1:] + [(162, h - 8), (8, h - 8)], fill=(120, 30, 30))
        d.text((10, h - 30), "-6.16%", font=font(22, True), fill=(255, 255, 255))
    elif kind == "rocket":
        d.ellipse([w // 2 - 34, 6, w // 2 + 34, 62], fill=(250, 240, 200))
        d.rectangle([w // 2 - 7, 10, w // 2 + 7, 66], fill=(240, 240, 240))
        d.polygon([(w // 2 - 7, 10), (w // 2 + 7, 10), (w // 2, -2)], fill=RED)
        d.polygon([(w // 2 - 7, 56), (w // 2 - 20, 74), (w // 2 - 7, 66)], fill=RED)
        d.polygon([(w // 2 + 7, 56), (w // 2 + 20, 74), (w // 2 + 7, 66)], fill=RED)
        d.polygon([(w // 2 - 5, 74), (w // 2 + 5, 74), (w // 2, 92)], fill=(255, 180, 60))
        d.rectangle([0, h - 12, w, h], fill=(60, 70, 60))
    elif kind == "gaza":
        for i, bh in enumerate([52, 70, 44, 62]):
            x0 = 8 + i * 44
            d.rectangle([x0, h - 14 - bh, x0 + 36, h - 14], fill=(150, 130, 105))
            for wy in range(h - 14 - bh + 8, h - 20, 14):
                d.rectangle([x0 + 6, wy, x0 + 14, wy + 8], fill=(60, 50, 40))
        d.ellipse([w - 52, 6, w - 12, 46], fill=(120, 120, 120))
        d.ellipse([w - 62, 18, w - 26, 54], fill=(140, 140, 140))
    elif kind == "cairo":
        d.polygon([(w // 2, 8), (w // 2 + 26, 44), (w // 2 + 12, 44),
                   (w // 2 + 22, 66), (w // 2 - 22, 66), (w // 2 - 12, 44),
                   (w // 2 - 26, 44)], fill=(255, 120, 20))
        d.polygon([(w // 2, 30), (w // 2 + 12, 52), (w // 2 - 12, 52)], fill=(255, 220, 60))
        d.rectangle([8, h - 30, w - 8, h - 8], fill=(90, 30, 30))
        d.rectangle([8, h - 30, w - 8, h - 8], outline=(255, 255, 255), width=2)
    elif kind == "cartagena":
        d.rectangle([14, 26, w - 14, h - 14], fill=(240, 235, 220))
        d.rectangle([14, 26, w - 14, 48], fill=(24, 90, 160))
        d.text((22, 30), "MARKET", font=font(15, True), fill=(255, 255, 255))
        d.rectangle([w // 2 - 22, h - 52, w // 2 + 22, h - 14], fill=(24, 120, 60))
        d.ellipse([w - 46, 6, w - 10, 42], fill=(255, 220, 60))
        d.text((w - 40, 12), "76", font=font(16, True), fill=INK)
    elif kind == "solomon":
        d.rectangle([0, h - 34, w, h], fill=(20, 90, 140))
        d.ellipse([16, h - 52, 84, h - 20], fill=(40, 140, 70))
        d.ellipse([w - 96, h - 60, w - 20, h - 22], fill=(40, 140, 70))
        d.rectangle([w // 2 - 2, 12, w // 2 + 2, 52], fill=(120, 80, 40))
        d.polygon([(w // 2 + 2, 12), (w // 2 + 34, 22), (w // 2 + 2, 32)], fill=(24, 90, 160))
    elif kind == "iowa":
        d.ellipse([w // 2 - 44, 8, w // 2 + 44, 58], fill=(240, 200, 110))
        d.ellipse([w // 2 - 60, 30, w // 2 - 6, 70], fill=(250, 220, 140))
        d.ellipse([w // 2 + 6, 30, w // 2 + 60, 70], fill=(250, 220, 140))
        d.rectangle([0, h - 14, w, h], fill=(110, 80, 50))
        d.text((w - 66, h - 36), "BOOM", font=font(18, True), fill=(120, 40, 20))
    elif kind == "madrid":
        d.ellipse([14, 10, 62, 44], fill=(250, 240, 200))
        d.polygon([(20, 34), (w - 20, 20), (w - 20, 34), (20, 48)], fill=(240, 240, 240))
        d.polygon([(w - 20, 20), (w - 34, 8), (w - 28, 22)], fill=RED)
        d.rectangle([0, h - 16, w, h], fill=(70, 90, 70))
        for i in range(5):
            d.rectangle([16 + i * 36, h - 44, 40 + i * 36, h - 16], fill=(150, 130, 105))
    elif kind == "nvidia":
        d.rectangle([w // 2 - 30, h // 2 - 26, w // 2 + 30, h // 2 + 26], fill=(40, 140, 60))
        d.rectangle([w // 2 - 16, h // 2 - 12, w // 2 + 16, h // 2 + 12], fill=(20, 30, 44))
        d.text((w // 2 - 10, h // 2 - 10), "AI", font=font(16, True), fill=(120, 255, 140))
        d.line([(14, 14), (50, 40), (86, 30), (w - 14, 62)], fill=(255, 90, 80), width=4)
        d.polygon([(w - 26, 52), (w - 10, 52), (w - 14, 68)], fill=(255, 90, 80))
    elif kind == "macys":
        d.ellipse([w // 2 - 40, 6, w // 2 + 40, 52], fill=(220, 60, 60))
        d.ellipse([w // 2 - 40, 6, w // 2 - 8, 52], fill=(240, 110, 110))
        d.line([(w // 2 - 20, 52), (w // 2 - 20, 78)], fill=(90, 60, 40), width=2)
        d.line([(w // 2 + 20, 52), (w // 2 + 20, 78)], fill=(90, 60, 40), width=2)
        d.rectangle([0, h - 14, w, h], fill=(90, 90, 100))
        d.ellipse([16, 16, 44, 40], fill=(255, 255, 255))
    elif kind == "bogor":
        d.rectangle([0, 0, w, 34], fill=(150, 190, 220))
        d.rectangle([0, 34, w, h], fill=(90, 70, 45))
        d.rectangle([w // 2 - 26, 34, w // 2 + 26, h - 8], fill=(40, 28, 18))
        d.rectangle([w // 2 - 26, 34, w // 2 + 26, 52], fill=(40, 110, 160))
        d.line([(w // 2 - 26, 52), (w // 2 + 26, 52)], fill=(255, 255, 255), width=2)
        d.text((w - 58, 10), "100 m", font=font(15, True), fill=INK)
    elif kind == "gdp":
        maxb = h - 22
        bars = [int(b / 72 * maxb) for b in (26, 40, 34, 56, 72)]
        for i, bh in enumerate(bars):
            x0 = 12 + i * 34
            d.rectangle([x0, h - 12 - bh, x0 + 24, h - 12], fill=(24, 120, 60))
        d.line([(8, h - 12 - maxb - 4), (w - 8, h - 12 - maxb - 4)], fill=RED, width=2)
        d.rectangle([w - 72, 6, w - 6, 26], fill=(255, 255, 255))
        d.text((w - 68, 9), "+4.3%", font=font(15, True), fill=GREEN)
    d.rectangle([0, 0, w - 1, h - 1], outline=(0, 0, 0, 40), width=1)
    return img


def badge(draw, x, y, text, f, fg, bg, pad=7, hgt=24):
    """Badge sized from the measured text width; returns (x0,y0,x1,y1)."""
    tw = draw.textlength(text, font=f)
    bw = int(tw) + 2 * pad
    draw.rounded_rectangle([x, y, x + bw, y + hgt], radius=5, fill=bg)
    draw.text((x + pad, y + (hgt - f.size) // 2 - 1), text, font=f, fill=fg)
    return (x, y, x + bw, y + hgt)


def letter_chip(draw, x, y, letter):
    """Certainty letter chip: C green, R amber, CL red. 20x20."""
    col = {"C": GREEN, "R": AMBER, "CL": CLRED}[letter]
    f = font(11, True)
    wch = 30 if letter == "CL" else 20
    draw.rounded_rectangle([x, y, x + wch, y + 20], radius=4, fill=col)
    tw = draw.textlength(letter, font=f)
    draw.text((x + (wch - tw) / 2, y + 3), letter, font=f, fill=(255, 255, 255))
    return wch

# --- PAGE ------------------------------------------------------------------
def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    MX = 14                      # side margin
    CW = W - 2 * MX              # content width = 996

    # -- header band ---------------------------------------------------------
    d.rectangle([0, 0, W, 58], fill=NAVY)
    d.text((MX, 6), "THE WORLD IN ONE PAGE", font=font(30, True), fill=(255, 255, 255))
    d.text((MX, 40), "50 STORIES  •  ONE DAY  •  ALL IN ENGLISH",
           font=font(11, True), fill=(190, 200, 220))
    right = "WEDNESDAY, NOVEMBER 25, 2026"
    rw = d.textlength(right, font=font(15, True))
    d.text((W - MX - rw, 10), right, font=font(15, True), fill=(255, 220, 90))
    sub2 = "NEWS-IMAGE  •  MAKE.FUN"
    rw2 = d.textlength(sub2, font=font(11, True))
    d.text((W - MX - rw2, 32), sub2, font=font(11, True), fill=(190, 200, 220))

    # -- DATE CHECK box (2 lines, must not clip at the right edge) -----------
    y = 64
    d.rounded_rectangle([MX, y, W - MX, y + 38], radius=4,
                        outline=GOLD, width=2, fill=(255, 248, 220))
    f1, f2 = font(13, True), font(11, False)
    w1 = d.textlength(DATE_CHECK_1, font=f1)
    assert w1 <= CW - 20, "DATE CHECK line 1 too wide: %.0f" % w1
    d.text((MX + 10, y + 3), DATE_CHECK_1, font=f1, fill=INK)
    w2 = d.textlength(DATE_CHECK_2, font=f2)
    assert w2 <= CW - 20, "DATE CHECK line 2 too wide: %.0f" % w2
    d.text((MX + 10, y + 21), DATE_CHECK_2, font=f2, fill=(90, 40, 20))

    # -- hero trio ------------------------------------------------------------
    hy, hh = 108, 232
    hgap = 12
    hw = (CW - 2 * hgap) // 3          # 324
    for i, hero in enumerate(HEROES):
        x0 = MX + i * (hw + hgap)
        d.rounded_rectangle([x0, hy, x0 + hw, hy + hh], radius=4,
                            outline=(120, 120, 120), width=1, fill=CARD_BG)
        sh = 96
        layer = scene_layer(hero["scene"], hw - 2, sh)
        img.paste(layer, (x0 + 1, hy + 1))
        bf = font(15, True)
        bx0, by0, bx1, by1 = badge(d, x0 + 8, hy + 8, hero["badge"], bf,
                                   (255, 255, 255), RED, pad=8, hgt=26)
        assert bx1 <= x0 + hw - 4 and by1 <= hy + sh - 4, "hero badge escapes scene"
        ty = hy + sh + 8
        d.text((x0 + 8, ty), hero["kicker"], font=font(10, True), fill=RED)
        ty += 13
        hl = wrap(d, hero["headline"], font(14, True), hw - 16)
        assert len(hl) <= 3, "hero headline too long: %r" % (hl,)
        ty = draw_lines(d, hl, x0 + 8, ty, font(14, True), INK, 16)
        dk = wrap(d, hero["deck"], font(11, False), hw - 16)
        assert len(dk) <= 2, "hero deck too long: %r" % (dk,)
        ty = draw_lines(d, dk, x0 + 8, ty + 2, font(11, False), (50, 54, 64), 13)
        wy = hy + hh - 30
        assert ty + 4 <= wy, "hero deck collides with WHY line"
        d.line([(x0 + 8, wy - 4), (x0 + hw - 8, wy - 4)], fill=(200, 200, 200), width=1)
        wl = wrap(d, hero["why"], font(10, True), hw - 16)
        assert len(wl) <= 2, "hero WHY too long: %r" % (wl,)
        draw_lines(d, wl, x0 + 8, wy, font(10, True), TEAL, 12)

    # -- number strip: 6 cells -----------------------------------------------
    sy, sh2 = 346, 40
    sgap = 6
    sw = (CW - 5 * sgap) // 6          # 161
    for i, (num, label) in enumerate(STRIP):
        x0 = MX + i * (sw + sgap)
        d.rounded_rectangle([x0, sy, x0 + sw, sy + sh2], radius=4,
                            fill=NAVY, outline=NAVY)
        nf = font(16, True)
        nw = d.textlength(num, font=nf)
        assert nw <= sw - 8, "strip number too wide: %s" % num
        d.text((x0 + (sw - nw) / 2, sy + 2), num, font=nf, fill=(255, 220, 90))
        lf = font(8, True)
        lw = d.textlength(label, font=lf)
        if lw > sw - 6:
            lf = font(7, True)
            lw = d.textlength(label, font=lf)
        assert lw <= sw - 6, "strip label too wide: %s" % label
        d.text((x0 + (sw - lw) / 2, sy + 24), label, font=lf, fill=(255, 255, 255))

    # -- 10 cards: 5 cols x 2 rows -------------------------------------------
    cy, chh, cgap = 392, 146, 9
    rgap = 8
    cw2 = (CW - 4 * cgap) // 5         # 192
    for i, card in enumerate(CARDS):
        row, col = divmod(i, 5)
        x0 = MX + col * (cw2 + cgap)
        y0 = cy + row * (chh + rgap)
        d.rounded_rectangle([x0, y0, x0 + cw2, y0 + chh], radius=4,
                            outline=(120, 120, 120), width=1, fill=CARD_BG)
        sh3 = 52
        layer = scene_layer(card["scene"], cw2 - 2, sh3)
        img.paste(layer, (x0 + 1, y0 + 1))
        bf = font(11, True)
        bx0, by0, bx1, by1 = badge(d, x0 + 6, y0 + 6, card["badge"], bf,
                                   (255, 255, 255), NAVY, pad=6, hgt=20)
        assert bx1 <= x0 + cw2 - 4 and by1 <= y0 + sh3 - 4, \
            "card badge escapes: %s" % card["badge"]
        ty = y0 + sh3 + 6
        hl = wrap(d, card["headline"], font(11, True), cw2 - 12)
        assert len(hl) <= 3, "card headline too long: %r" % (hl,)
        ty = draw_lines(d, hl, x0 + 6, ty, font(11, True), INK, 13)
        dk = wrap(d, card["deck"], font(9, False), cw2 - 12)
        assert len(dk) <= 2, "card deck too long: %r" % (dk,)
        ty = draw_lines(d, dk, x0 + 6, ty + 1, font(9, False), (50, 54, 64), 11)
        assert ty <= y0 + chh - 24, "card text overflows bottom"
        letter_chip(d, x0 + cw2 - 26, y0 + chh - 24, card["letter"])
    return img

# --- BOTTOM BAND: map + ALSO ----------------------------------------------
def bottom_band(img, d):
    MX = 14
    CW = W - 2 * MX
    by, bh = 698, 276
    map_w = 330
    also_x = MX + map_w + 12
    also_w = CW - map_w - 12

    # -- map panel ------------------------------------------------------------
    d.rounded_rectangle([MX, by, MX + map_w, by + bh], radius=4,
                        outline=(120, 120, 120), width=1, fill=CARD_BG)
    d.text((MX + 8, by + 6), "WHERE IT HAPPENED — 13 PINS",
           font=font(11, True), fill=NAVY)
    mx0, my0 = MX + 8, by + 26
    mw, mh = map_w - 16, 196
    d.rectangle([mx0, my0, mx0 + mw, my0 + mh], fill=(168, 204, 228))
    # rough continents (very simplified blobs, land only)
    land = (198, 206, 178)
    d.polygon([(mx0 + 12, my0 + 40), (mx0 + 60, my0 + 18), (mx0 + 86, my0 + 34),
               (mx0 + 78, my0 + 78), (mx0 + 52, my0 + 108), (mx0 + 30, my0 + 96),
               (mx0 + 18, my0 + 66)], fill=land)                       # N. America
    d.polygon([(mx0 + 58, my0 + 112), (mx0 + 82, my0 + 106), (mx0 + 88, my0 + 132),
               (mx0 + 70, my0 + 158), (mx0 + 56, my0 + 136)], fill=land)  # S. America
    d.polygon([(mx0 + 138, my0 + 30), (mx0 + 168, my0 + 22), (mx0 + 176, my0 + 48),
               (mx0 + 158, my0 + 66), (mx0 + 140, my0 + 52)], fill=land)  # Europe
    d.polygon([(mx0 + 152, my0 + 70), (mx0 + 186, my0 + 66), (mx0 + 196, my0 + 96),
               (mx0 + 182, my0 + 132), (mx0 + 160, my0 + 118)], fill=land)  # Africa
    d.polygon([(mx0 + 196, my0 + 26), (mx0 + 260, my0 + 14), (mx0 + 300, my0 + 34),
               (mx0 + 292, my0 + 78), (mx0 + 248, my0 + 92), (mx0 + 214, my0 + 66),
               (mx0 + 200, my0 + 44)], fill=land)                       # Asia
    d.polygon([(mx0 + 262, my0 + 128), (mx0 + 296, my0 + 124), (mx0 + 300, my0 + 148),
               (mx0 + 272, my0 + 156), (mx0 + 258, my0 + 142)], fill=land)  # Australia
    lf = font(9, True)
    for n, (name, fx, fy, dx, dy) in enumerate(PINS, start=1):
        px, py = mx0 + int(fx * mw), my0 + int(fy * mh)
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED, outline=(255, 255, 255), width=1)
        num = str(n)
        tw = d.textlength(num, font=font(9, True))
        d.text((px - tw / 2, py - 6), num, font=font(9, True), fill=(255, 255, 255))
        lx, ly = px + dx, py + dy
        lx = max(mx0 + 1, min(mx0 + mw - int(d.textlength(name, font=lf)) - 1, lx))
        ly = max(my0 + 1, min(my0 + mh - 11, ly))
        d.text((lx, ly), name, font=lf, fill=(20, 30, 50))
    d.text((MX + 8, by + bh - 46), "1 Washington  2 Seoul  3 Jiuquan  4 Taipei",
           font=font(9, False), fill=GREY)
    d.text((MX + 8, by + bh - 32), "5 Tokyo  6 Gaza  7 Cairo  8 Cartagena",
           font=font(9, False), fill=GREY)
    d.text((MX + 8, by + bh - 18), "9 New York  10 Madrid  11 Bogor  12 Iowa  13 Honiara",
           font=font(9, False), fill=GREY)

    # -- ALSO panel -------------------------------------------------------------
    d.rounded_rectangle([also_x, by, also_x + also_w, by + bh], radius=4,
                        outline=(120, 120, 120), width=1, fill=CARD_BG)
    d.text((also_x + 8, by + 6), "ALSO ON WEDNESDAY — 37 MORE STORIES",
           font=font(11, True), fill=NAVY)
    col_w = (also_w - 24) // 2
    af = font(10, False)
    for idx, (letter, text) in enumerate(ALSO):
        col = idx // 19
        row = idx % 19
        ix = also_x + 8 + col * (col_w + 8)
        iy = by + 28 + row * 13
        colr = {"C": GREEN, "R": AMBER, "CL": CLRED}[letter]
        d.rounded_rectangle([ix, iy, ix + 15, iy + 11], radius=2, fill=colr)
        d.text((ix + 4, iy), letter, font=font(8, True), fill=(255, 255, 255))
        tw = d.textlength(text, font=af)
        assert tw <= col_w - 20, "ALSO line too wide: %s" % text
        d.text((ix + 19, iy), text, font=af, fill=INK)


def footer(d):
    fy = 982
    d.line([(14, fy - 4), (W - 14, fy - 4)], fill=(160, 160, 160), width=1)
    d.text((14, fy), FOOTER_SOURCES, font=font(10, False), fill=GREY)
    legend = "C = CONFIRMED   •   R = REPORTED   •   CL = CLAIM"
    lw = d.textlength(legend, font=font(10, True))
    d.text((W - 14 - lw, fy), legend, font=font(10, True), fill=INK)
    d.text((14, fy + 15), "50 STORIES IN THIS IMAGE  •  3 HEROES + 10 CARDS + 37 ALSO",
           font=font(10, True), fill=NAVY)


def main():
    n = len(HEROES) + len(CARDS) + len(ALSO)
    assert n == 50, "story count is %d, must be 50" % n
    assert len(PINS) == 13, "pin count is %d, must be 13" % len(PINS)
    assert len(STRIP) == 6, "strip must have 6 cells"
    img = build()
    d = ImageDraw.Draw(img)
    bottom_band(img, d)
    footer(d)
    img.save(OUT, optimize=True)
    size = os.path.getsize(OUT)
    assert size <= 1024 * 1024, "entry.png %d bytes > 1 MiB" % size
    import hashlib
    sha = hashlib.sha256(open(OUT, "rb").read()).hexdigest()
    print("stories=%d pins=%d strip=%d" % (n, len(PINS), len(STRIP)))
    print("entry.png %dx%d %d bytes sha256=%s" % (W, H, size, sha))


if __name__ == "__main__":
    main()
