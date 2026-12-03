#!/usr/bin/env python3
"""Render the 3 Dec 2026 front page: split masthead, diagonal heroes,
central map, masonry cards. Build-time only; main.py copies entry.png."""
from PIL import Image, ImageDraw, ImageFont
import math, os, textwrap

W = H = 1024
NAVY = (13, 27, 62); CRIM = (176, 28, 46); CREAM = (247, 240, 224)
INK = (24, 24, 30); TEAL = (10, 74, 84); GOLD = (232, 164, 32)
PAPER = (255, 252, 244); GREY = (92, 92, 100); SKY = (150, 196, 226)
FD = "/usr/share/fonts/truetype/dejavu/"
def F(name, size): return ImageFont.truetype(FD + name, size)
def B(s): return F("DejaVuSans-Bold.ttf", s)
def R(s): return F("DejaVuSans.ttf", s)
def S(s): return F("DejaVuSerif-Bold.ttf", s)

img = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(img, "RGBA")

def wrap(text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def block(x, y, text, font, fill, width, lh, maxlines=4):
    for ln in wrap(text, font, width)[:maxlines]:
        d.text((x, y), ln, font=font, fill=fill); y += lh
    return y

def tag(x, y, text, bg, fg=(255, 255, 255)):
    w = d.textlength(text, font=B(9)) + 12
    d.rounded_rectangle([x, y, x + w, y + 16], 3, fill=bg)
    d.text((x + 6, y + 3), text, font=B(9), fill=fg)
    return x + w

def numchip(x, y, n, bg=CRIM):
    d.ellipse([x, y, x + 24, y + 24], fill=bg, outline=(255, 255, 255), width=2)
    t = str(n); d.text((x + 12 - d.textlength(t, font=B(12)) / 2, y + 5), t, font=B(12), fill=(255, 255, 255))

def people(x, y, n, col=(30, 30, 40), s=1.0):
    for i in range(n):
        px = x + i * int(17 * s)
        d.ellipse([px, y, px + 9 * s, y + 9 * s], fill=col)
        d.line([px + 4 * s, y + 9 * s, px + 4 * s, y + 22 * s], fill=col, width=max(2, int(3 * s)))
        d.line([px + 4 * s, y + 22 * s, px - 2 * s, y + 34 * s], fill=col, width=max(2, int(3 * s)))
        d.line([px + 4 * s, y + 22 * s, px + 11 * s, y + 34 * s], fill=col, width=max(2, int(3 * s)))

def scene(x, y, w, h, kind, sky, ground):
    """One illustrated panel; kind selects the motif."""
    d.rectangle([x, y, x + w, y + h], fill=sky)
    d.rectangle([x, y + h * 0.72, x + w, y + h], fill=ground)
    cx, cy = x + w / 2, y + h / 2
    if kind == "mall":  # damaged shopping centre, smoke
        d.rectangle([x + w * .18, y + h * .30, x + w * .82, y + h * .78], fill=(210, 196, 170))
        d.polygon([(x + w * .18, y + h * .30), (cx, y + h * .12), (x + w * .82, y + h * .30)], fill=(120, 70, 60))
        for i in range(5):
            for j in range(2):
                d.rectangle([x + w * (.24 + i * .12), y + h * (.40 + j * .18), x + w * (.31 + i * .12), y + h * (.52 + j * .18)], fill=(70, 90, 110))
        d.polygon([(cx - 8, y + h * .30), (cx + 26, y + h * .30), (cx + 6, y + h * .58)], fill=(40, 36, 36))
        for i in range(4):
            d.ellipse([cx - 6 + i * 13, y + 2 + (i % 2) * 7, cx + 22 + i * 13, y + 26 + (i % 2) * 7], fill=(90, 90, 96, 200))
        d.polygon([(cx + 30, y + h * .72), (cx + 44, y + h * .44), (cx + 58, y + h * .72)], fill=(240, 120, 30))
        people(x + 14, y + h - 38, 3, s=0.9)
    elif kind == "tanker":
        d.rectangle([x, y + h * .62, x + w, y + h], fill=(26, 92, 130))
        for i in range(6):
            d.arc([x + 8 + i * w / 6, y + h * .78, x + 44 + i * w / 6, y + h * .92], 180, 360, fill=(190, 225, 240), width=2)
        d.polygon([(x + w * .14, y + h * .62), (x + w * .86, y + h * .62), (x + w * .76, y + h * .80), (x + w * .24, y + h * .80)], fill=(52, 58, 72))
        d.rectangle([x + w * .24, y + h * .46, x + w * .72, y + h * .62], fill=(176, 60, 44))
        d.rectangle([x + w * .74, y + h * .30, x + w * .84, y + h * .62], fill=(235, 232, 224))
        for i in range(3):
            d.polygon([(cx - 26 + i * 26, y + h * .48), (cx - 13 + i * 26, y + h * .10), (cx + i * 26, y + h * .48)], fill=(245, 140, 26))
        d.ellipse([x + w * .80, y + h * .84, x + w * .80 + 18, y + h * .84 + 18], fill=(25, 25, 30))
        for a in range(0, 360, 45):
            d.line([x + w * .80 + 9, y + h * .84 + 9, x + w * .80 + 9 + 15 * math.cos(math.radians(a)), y + h * .84 + 9 + 15 * math.sin(math.radians(a))], fill=(25, 25, 30), width=3)
    elif kind == "heat":
        d.ellipse([cx - h * .34, y + 4, cx + h * .34, y + 4 + h * .68], fill=(248, 176, 32))
        for a in range(0, 360, 30):
            d.line([cx + h * .40 * math.cos(math.radians(a)), cy - 6 + h * .40 * math.sin(math.radians(a)), cx + h * .50 * math.cos(math.radians(a)), cy - 6 + h * .50 * math.sin(math.radians(a))], fill=(240, 130, 20), width=4)
        d.rounded_rectangle([x + w - 34, y + 8, x + w - 20, y + h - 18], 7, fill=(255, 255, 255), outline=INK, width=2)
        d.rectangle([x + w - 31, y + h * .30, x + w - 23, y + h - 24], fill=CRIM)
        d.ellipse([x + w - 38, y + h - 30, x + w - 16, y + h - 8], fill=CRIM)
        for i in range(4):
            d.line([x + 12 + i * 22, y + h - 12, x + 20 + i * 22, y + h - 30], fill=(150, 96, 40), width=3)
        d.text((x + 10, y + 8), "+2.05C", font=B(15), fill=CRIM)
    elif kind == "parliament":
        d.polygon([(x + 8, y + h * .34), (cx, y + 6), (x + w - 8, y + h * .34)], fill=(96, 84, 120))
        d.rectangle([x + 12, y + h * .34, x + w - 12, y + h * .42], fill=(220, 214, 196))
        for i in range(6):
            px = x + 18 + i * (w - 36) / 5
            d.rectangle([px - 4, y + h * .42, px + 4, y + h * .80], fill=(238, 234, 220))
        d.rectangle([x + 8, y + h * .80, x + w - 8, y + h * .88], fill=(170, 160, 140))
        people(cx - 34, y + h - 34, 4, s=0.8)
    elif kind == "flood":
        d.polygon([(x, y + h * .72), (x + w * .34, y + 8), (x + w * .58, y + h * .72)], fill=(110, 128, 140))
        d.polygon([(x + w * .42, y + h * .72), (x + w * .72, y + 16), (x + w, y + h * .72)], fill=(84, 104, 122))
        d.polygon([(x + w * .27, y + h * .30), (x + w * .34, y + 8), (x + w * .41, y + h * .30)], fill=(255, 255, 255))
        d.rectangle([x, y + h * .68, x + w, y + h], fill=(52, 120, 168))
        for i in range(5):
            d.arc([x + 6 + i * w / 5, y + h * .74, x + 40 + i * w / 5, y + h * .92], 180, 360, fill=(210, 235, 248), width=2)
        d.polygon([(cx - 20, y + h * .68), (cx, y + h * .46), (cx + 20, y + h * .68)], fill=(196, 84, 52))
    elif kind == "chip":
        d.rounded_rectangle([cx - 30, cy - 30, cx + 30, cy + 30], 6, fill=(24, 60, 44), outline=GOLD, width=3)
        d.rounded_rectangle([cx - 16, cy - 16, cx + 16, cy + 16], 4, fill=(52, 140, 92))
        for i in range(-2, 3):
            d.line([cx + i * 13, cy - 30, cx + i * 13, cy - 44], fill=GOLD, width=3)
            d.line([cx + i * 13, cy + 30, cx + i * 13, cy + 44], fill=GOLD, width=3)
            d.line([cx - 30, cy + i * 13, cx - 44, cy + i * 13], fill=GOLD, width=3)
            d.line([cx + 30, cy + i * 13, cx + 44, cy + i * 13], fill=GOLD, width=3)
        d.text((cx - 13, cy - 8), "AI", font=B(16), fill=(255, 255, 255))
    elif kind == "coin":
        d.ellipse([x + 34, y + 8, x + 34 + h - 16, y + h - 8], fill=(244, 178, 44), outline=(180, 120, 16), width=3)
        d.text((x + 34 + (h - 16) / 2 - 9, cy - 15), "B", font=B(30), fill=(120, 76, 8))
        pts = [(x + w * .52, y + 12), (x + w * .66, y + h * .34), (x + w * .76, y + h * .30), (x + w * .92, y + h * .78)]
        d.line(pts, fill=CRIM, width=5)
        d.polygon([(x + w * .92, y + h * .86), (x + w * .84, y + h * .66), (x + w * .98, y + h * .64)], fill=CRIM)
        d.text((x + w * .52, y + h - 22), "-14%", font=B(16), fill=CRIM)
    elif kind == "tents":
        for i in range(14):
            rx = x + 8 + i * (w - 16) / 13
            d.line([rx, y + 4, rx - 7, y + 26], fill=(90, 140, 190), width=2)
        for i, tx in enumerate([x + 14, cx - 26, x + w - 66]):
            d.polygon([(tx, y + h * .84), (tx + 26, y + h * .44), (tx + 52, y + h * .84)], fill=[(214, 200, 170), (170, 190, 204), (222, 178, 150)][i])
            d.polygon([(tx + 18, y + h * .84), (tx + 26, y + h * .62), (tx + 34, y + h * .84)], fill=(70, 64, 58))
        d.rectangle([x, y + h * .84, x + w, y + h], fill=(70, 130, 176))
    elif kind == "flag":
        d.line([x + 30, y + 6, x + 30, y + h - 6], fill=INK, width=4)
        d.rectangle([x + 30, y + 8, x + 96, y + 30], fill=(30, 30, 34))
        d.rectangle([x + 30, y + 30, x + 96, y + 50], fill=CRIM)
        d.rectangle([x + 30, y + 50, x + 96, y + 70], fill=GOLD)
        d.rectangle([x + w - 74, y + h * .42, x + w - 14, y + h * .86], fill=(206, 198, 182))
        d.polygon([(x + w - 74, y + h * .42), (x + w - 44, y + h * .24), (x + w - 14, y + h * .42)], fill=(120, 96, 84))
        d.line([x + w - 62, y + h * .50, x + w - 28, y + h * .78], fill=(60, 54, 50), width=3)
    elif kind == "atom":
        d.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], fill=CRIM)
        for ang in (0, 60, 120):
            pts = []
            for t in range(0, 361, 10):
                ex, ey = 36 * math.cos(math.radians(t)), 14 * math.sin(math.radians(t))
                pts.append((cx + ex * math.cos(math.radians(ang)) - ey * math.sin(math.radians(ang)),
                            cy + ex * math.sin(math.radians(ang)) + ey * math.cos(math.radians(ang))))
            d.line(pts, fill=TEAL, width=3)
        people(x + 12, y + h - 36, 2, s=0.85); people(x + w - 44, y + h - 36, 2, s=0.85)
    elif kind == "plane":
        d.polygon([(x + 10, cy + 10), (x + w * .72, cy - 16), (x + w - 12, cy - 4), (x + w * .72, cy + 14), (x + w * .40, cy + 14)], fill=(240, 240, 244), outline=(120, 130, 150))
        d.polygon([(cx - 6, cy + 4), (cx + 22, cy + 30), (cx + 40, cy + 30), (cx + 22, cy + 2)], fill=(70, 110, 170))
        d.polygon([(x + 18, cy + 6), (x + 34, cy - 24), (x + 52, cy - 22), (x + 44, cy + 8)], fill=CRIM)
        for i in range(6):
            d.ellipse([x + w * .44 + i * 14, cy - 8, x + w * .44 + i * 14 + 7, cy - 1], fill=(90, 140, 190))
        people(x + 16, y + h - 36, 4, s=0.8)
    elif kind == "music":
        d.ellipse([cx - 34, cy - 34, cx + 34, cy + 34], fill=(28, 28, 36))
        d.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], fill=GOLD)
        d.text((x + 42, y + 10), "5x No.1", font=B(16), fill=(255, 255, 255))
        for i, nx in enumerate([x + w - 52, x + w - 30]):
            d.ellipse([nx, y + h - 30 - i * 16, nx + 13, y + h - 19 - i * 16], fill=(255, 255, 255))
            d.line([nx + 12, y + h - 24 - i * 16, nx + 12, y + h - 52 - i * 16], fill=(255, 255, 255), width=3)
    else:
        d.ellipse([cx - 26, cy - 26, cx + 26, cy + 26], fill=GOLD)

HEROES = [
 (1, "EUROPE · WAR", "Russian strike hits Kyiv shopping centre, at least 4 dead",
  "Mayor Klitschko confirms the Obolon mall roof was hit Thursday morning; 25 died across Ukraine a day earlier.",
  "BBC · Reuters — CONFIRMED", "mall", (196, 214, 230), (120, 116, 104)),
 (2, "MIDDLE EAST · ENERGY", "Tanker explodes on sea mine leaving Hormuz, Iran says",
  "IRGC Navy says the ship burned on the southern route under US air cover; no independent confirmation yet.",
  "Reuters — CLAIM", "tanker", (250, 214, 170), (26, 92, 130)),
 (3, "GLOBAL · CLIMATE", "El Nino now strongest since 1950s; November over +2C",
  "WMO confirms a record month above pre-industrial levels and warns the event runs to at least March 2027.",
  "WMO · BBC — CONFIRMED", "heat", (252, 226, 178), (196, 150, 92)),
]
CARDS = [
 (4, "ISRAEL · POLITICS", "Eisenkot coalition back on track as 6 allies defect",
  "Six Bennett partners break away to negotiate with the PM-elect.", "Reuters", "parliament", (222, 216, 240), (150, 142, 170)),
 (5, "NEPAL · DISASTER", "3,915 flood missing declared dead; toll 5,366",
  "August Rasuwa floods: families can now claim certificates and state support.", "AP · BBC", "flood", (206, 228, 240), (110, 150, 130)),
 (6, "INDIA · POLITICS", "Parliament passes delimitation bills 177-65",
  "Rajya Sabha backs expanding seats and redrawing the electoral map; Modi calls it historic.", "NewKerala", "parliament", (250, 230, 196), (190, 150, 96)),
 (7, "USA · TECH", "Huang testifies to Senate on China chip diversions",
  "Nvidia chief denies knowingly selling restricted chips to China.", "Reuters · AP", "chip", (214, 236, 220), (90, 140, 110)),
 (8, "GLOBAL · MARKETS", "Bitcoin plunges nearly 14%, crypto under $2 trillion",
  "The Dec 3 sell-off drags the whole market below the $2tn line, CoinMarketCap says.", "Reuters", "coin", (252, 238, 204), (200, 170, 110)),
 (9, "GAZA · WEATHER", "Winter floods swamp 67 displacement camps",
  "Heavy rain hits about 5,000 families; 20,000 tents damaged.", "NewKerala · AP", "tents", (200, 220, 236), (120, 150, 170)),
 (10, "GERMANY · DIPLOMACY", "Berlin summons Russian ambassador over embassy",
  "Embassy front in Kyiv damaged Wednesday; Pistorius warns escalation.", "Reuters · BBC", "flag", (236, 226, 206), (160, 150, 130)),
 (11, "EUROPE · DEFENCE", "Denmark and France sign nuclear deterrence pact",
  "Frederiksen and Macron cite sabotage and cyberattacks in Europe.", "Reuters", "atom", (216, 234, 240), (130, 170, 180)),
 (12, "VENEZUELA · POLITICS", "Gonzalez returns from exile to Caracas",
  "The opposition leader flies in from Madrid after more than a year abroad, due 19:00 local.", "NTN24 · AP", "plane", (252, 224, 196), (196, 150, 110)),
 (13, "GLOBAL · MUSIC", "Bad Bunny tops Spotify Wrapped a record 5th time",
  "No new album in 2026, yet DtMF is the year's top global song and album.", "Spotify · BANG", "music", (58, 48, 92), (40, 34, 66)),
]
ALSO = [
 (14, "Russia says 2 cargo ships hit SW of Odesa", "Reuters · CLAIM"),
 (15, "Kharkiv strike injures nine, mayor says", "Reuters"),
 (16, "Zelenskyy pleads for air defence; 60 Patriots pending", "Reuters"),
 (17, "Canada: Ukraine fatigue 'not an option'", "Reuters"),
 (18, "Nobel Peace chair Frydnes ousted, first in 125 years", "BBC"),
 (19, "Vatican review slams Church abuse response", "Reuters"),
 (20, "US cuts UBL UAE branches from dollar access", "Reuters"),
 (21, "Nvidia chips trained Iranian satellite AI, papers show", "CNBC"),
 (22, "Army: radar missed drone that killed 6 in Kuwait", "AP"),
 (23, "Trump clears Syria for US military assistance", "The Hill"),
 (24, "Houthi missile debris wounds 4 in Riyadh", "Al Jazeera"),
 (25, "Four Syrian officers killed in Houthi strike in Saudi", "AP"),
 (26, "UK to ban ransom payments by public services", "BBC"),
 (27, "FAO: farm output +62% since 2000, 645m still hungry", "FAO"),
 (28, "France services PMI 47.7, 10th contraction", "Reuters"),
 (29, "EU agrees tougher visa checks for Russians", "Open Chronicle"),
 (30, "Le Pen vows to reverse Palestine recognition", "Open Chronicle"),
 (31, "Suspected Boko Haram attack on travellers in Nigeria", "Open Chronicle"),
 (32, "Hasina return to Bangladesh delayed past Dec 16", "AP"),
 (33, "PNG rejects Bougainville independence vote", "One Turn"),
 (34, "UAE withdraws from Sudan peace Quad", "One Turn"),
 (35, "Rubio warns Ukraine war could spread", "One Turn"),
 (36, "Kim Jong Un wraps rare China state visit", "AP"),
 (37, "US-backed Lukoil deal may yield billions", "AP"),
 (38, "Tech giants urge quantum-proof encryption", "BBC"),
 (39, "Canada export permits offline after AI attack", "Briefing"),
 (40, "UK probes AI cyberattack on pensions dept", "Briefing"),
 (41, "Google launches Gemini 4 Live, '3x faster'", "Briefing · CLAIM"),
 (42, "US Supreme Court split on assault-weapons bans", "AP"),
 (43, "Epstein estate $35m class settlement approved", "Reuters"),
 (44, "Ohio: 2,500 missed ballots flip a state race", "AP"),
]

# ---- masthead: split two colours on a diagonal ----
d.polygon([(0, 0), (690, 0), (628, 80), (0, 80)], fill=NAVY)
d.polygon([(690, 0), (1024, 0), (1024, 80), (628, 80)], fill=CRIM)
d.polygon([(690, 0), (706, 0), (644, 80), (628, 80)], fill=GOLD)
d.text((18, 6), "THE WORLD IN ONE DAY", font=B(14), fill=GOLD)
d.text((16, 24), "THURSDAY 3 DECEMBER 2026", font=S(35), fill=(255, 255, 255))
d.text((18, 64), "44 stories · 13 illustrated scenes · map pins 1-13 · every story sourced", font=B(11), fill=(206, 216, 240))
d.text((716, 8), "44", font=S(38), fill=(255, 255, 255))
d.text((780, 13), "STORIES\n13 SCENES", font=B(13), fill=(255, 255, 255))
d.text((716, 56), "18 countries · 6 regions", font=B(11), fill=(255, 220, 220))
d.text((902, 12), "3 DEC\n2026", font=B(16), fill=(255, 255, 255))

# ---- heroes on diagonal panels ----
hy, hh = 80, 140
widths = [352, 336, 336]; x = 0
for i, (n, kicker, head, deck, src, kind, sky, gnd) in enumerate(HEROES):
    w = widths[i]; slant = 42
    bg = [PAPER, (38, 42, 66), (252, 244, 224)][i]
    fg = INK if i != 1 else (255, 255, 255)
    d.polygon([(x, hy), (x + w, hy), (x + w - slant, hy + hh), (x - slant if i else x, hy + hh)], fill=bg)
    scene(x + 10, hy + 6, w - 34, 88, kind, sky, gnd)
    d.polygon([(x + w - 60, hy + 6), (x + w - 24, hy + 6), (x + w - 44, hy + 94), (x + w - 80, hy + 94)], fill=(255, 255, 255, 70))
    numchip(x + 14, hy + 10, n)
    tag(x + 46, hy + 13, kicker, CRIM if i != 1 else GOLD, (255, 255, 255) if i != 1 else INK)
    block(x + 12, hy + 97, head, B(13), fg, w - 44, 15, 2)
    # deck + source share the last line band
    d.text((x + 12, hy + hh - 15), src, font=B(9), fill=GOLD if i == 1 else CRIM)
    x += w
# hero decks as a thin strip under panels (keeps headlines big)
d.rectangle([0, hy + hh, 1024, hy + hh + 26], fill=NAVY)
x = 0
for i, (n, kicker, head, deck, src, kind, sky, gnd) in enumerate(HEROES):
    block(x + 12, hy + hh + 2, deck, R(10), (232, 236, 248), widths[i] - 30, 12, 2)
    x += widths[i]

# ---- central map band ----
my = hy + hh + 26; mh = 124
d.rectangle([0, my, 1024, my + mh], fill=TEAL)
d.text((14, my + 6), "WHERE IT HAPPENED — PINS 1-13 MATCH THE NUMBERED STORIES", font=B(12), fill=(255, 255, 255))
# stylised continents inside map box
mx, mw, mtop, mbot = 14, 640, my + 28, my + mh - 8
d.rounded_rectangle([mx, mtop, mx + mw, mbot], 8, fill=(16, 96, 112), outline=(120, 200, 210), width=2)
def land(pts, col=(238, 214, 160)):
    d.polygon([(mx + px * mw, mtop + py * (mbot - mtop)) for px, py in pts], fill=col)
land([(0.03,0.34),(0.08,0.14),(0.20,0.06),(0.29,0.16),(0.27,0.34),(0.20,0.50),(0.13,0.54),(0.07,0.46)])          # N America
land([(0.19,0.58),(0.27,0.56),(0.30,0.74),(0.25,0.97),(0.20,0.82),(0.18,0.68)])                                   # S America
land([(0.43,0.28),(0.47,0.12),(0.55,0.10),(0.58,0.24),(0.55,0.38),(0.47,0.40),(0.43,0.36)])                       # Europe
land([(0.44,0.44),(0.56,0.42),(0.59,0.60),(0.53,0.92),(0.47,0.74),(0.43,0.58)])                                   # Africa
land([(0.58,0.22),(0.70,0.08),(0.86,0.08),(0.93,0.24),(0.88,0.44),(0.78,0.54),(0.68,0.46),(0.60,0.36)])           # Asia
land([(0.72,0.56),(0.78,0.54),(0.77,0.72),(0.73,0.70)])                                                           # SE Asia
land([(0.84,0.68),(0.94,0.66),(0.95,0.86),(0.86,0.88)])                                                           # Oceania
PINS = {1:(0.555,0.24),2:(0.64,0.40),3:(0.50,0.90),4:(0.595,0.50),5:(0.725,0.38),6:(0.70,0.52),
        7:(0.13,0.32),8:(0.385,0.76),9:(0.565,0.50),10:(0.50,0.30),11:(0.455,0.18),12:(0.245,0.62),13:(0.285,0.46)}
for n, (px, py) in PINS.items():
    cxp, cyp = mx + px * mw, mtop + py * (mbot - mtop)
    d.ellipse([cxp - 9, cyp - 9, cxp + 9, cyp + 9], fill=CRIM, outline=(255, 255, 255), width=2)
    t = str(n); d.text((cxp - d.textlength(t, font=B(9)) / 2, cyp - 6), t, font=B(9), fill=(255, 255, 255))
for label, lx, ly in [("AMERICAS", 0.06, 0.86), ("EUROPE", 0.435, 0.06), ("AFRICA", 0.465, 0.62), ("ASIA", 0.80, 0.30), ("OCEANIA", 0.845, 0.90)]:
    d.text((mx + lx * mw, mtop + ly * (mbot - mtop)), label, font=B(8), fill=(190, 230, 236))
# date-check + key numbers panel, right of map
px0 = 672
d.rounded_rectangle([px0, my + 24, 1010, my + mh - 6], 8, fill=(255, 248, 228))
d.text((px0 + 12, my + 28), "DATE CHECK — 3 DEC ONLY", font=B(12), fill=CRIM)
block(px0 + 12, my + 45, "Excluded as 2 Dec: Buffett dies at 96 · MLB lockout · Pentagon on China space weapon · Quebec oath row.",
      R(10), INK, 314, 12, 3)
d.line([px0 + 12, my + 88, 998, my + 88], fill=(210, 190, 150), width=2)
d.text((px0 + 12, my + 93), "KEY  5,366 Nepal · 177-65 · -14% BTC · +2.05C", font=B(10), fill=NAVY)

# ---- masonry cards: staggered heights, mixed themes ----
cy0 = my + mh + 8
colw = [202, 206, 202, 206, 202]; xs = [6]
for w in colw[:-1]: xs.append(xs[-1] + w + 4)
heights = [146, 138, 152, 140, 148, 142, 150, 138, 148, 144]
tops = [cy0, cy0 + 9, cy0, cy0 + 6, cy0 + 3, cy0 + 154, cy0 + 158, cy0 + 162, cy0 + 156, cy0 + 160]
cardbg = [PAPER, (30, 34, 58), (252, 240, 216), PAPER, (24, 70, 78),
          (252, 240, 216), PAPER, (70, 30, 44), PAPER, (30, 34, 58)]
for i, (n, kicker, head, deck, src, kind, sky, gnd) in enumerate(CARDS):
    cxp = xs[i % 5]; cyp = tops[i]; w = colw[i % 5]; h = heights[i]
    bg = cardbg[i]; dark = bg[0] < 90
    fg = (255, 255, 255) if dark else INK
    d.rounded_rectangle([cxp, cyp, cxp + w, cyp + h], 7, fill=bg, outline=(190, 178, 156), width=1)
    scene(cxp + 6, cyp + 6, w - 12, 48, kind, sky, gnd)
    numchip(cxp + 9, cyp + 9, n, GOLD if dark else CRIM)
    d.text((cxp + 8, cyp + 57), kicker, font=B(9), fill=GOLD if dark else CRIM)
    yy = block(cxp + 8, cyp + 69, head, B(11), fg, w - 16, 13, 3)
    yy = block(cxp + 8, yy + 1, deck, R(9), (220, 224, 238) if dark else (58, 58, 66), w - 16, 11, 2)
    d.text((cxp + 8, cyp + h - 15), src + " · 3 Dec", font=B(9), fill=GOLD if dark else TEAL)

# ---- also today: stories 14-44 ----
ay = cy0 + 318
d.rectangle([0, ay, 1024, ay + 21], fill=CRIM)
d.text((14, ay + 4), "ALSO TODAY — STORIES 14-44, ALL FIRST REPORTED 3 DECEMBER 2026", font=B(12), fill=(255, 255, 255))
cols = [ALSO[0:11], ALSO[11:21], ALSO[21:31]]
colx = [10, 348, 686]; colwid = [330, 330, 328]
for ci, col in enumerate(cols):
    yy = ay + 25
    for n, head, src in col:
        d.ellipse([colx[ci], yy, colx[ci] + 18, yy + 18], fill=NAVY)
        t = str(n); d.text((colx[ci] + 9 - d.textlength(t, font=B(8)) / 2, yy + 4), t, font=B(8), fill=(255, 255, 255))
        lines = wrap(head, B(10), colwid[ci] - 26)[:2]
        for li, ln in enumerate(lines):
            d.text((colx[ci] + 23, yy + li * 11), ln, font=B(10), fill=INK)
        d.text((colx[ci] + 23, yy + len(lines) * 11), src, font=R(8), fill=GREY)
        yy += 29 if len(lines) > 1 else 21

# ---- footer ----
fy = 976
d.polygon([(0, fy), (1024, fy - 14), (1024, 1024), (0, 1024)], fill=NAVY)
d.text((14, fy + 8), "Sources: Reuters · AP · BBC · CNBC · WMO · FAO · Al Jazeera · The Hill · NTN24 · Spotify", font=B(11), fill=(255, 255, 255))
block(14, fy + 26, "CLAIM = single-source or official claim not yet independently confirmed. All 44 stories happened or were first reported on Thursday 3 December 2026.",
      R(10), (206, 216, 240), 990, 12, 2)

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out, optimize=True)
print("wrote", out, os.path.getsize(out), "bytes; stories", len(HEROES) + len(CARDS) + len(ALSO),
      "scenes", len(HEROES) + len(CARDS))
