"""Draw the front page for Thursday 26 November 2026.

Deterministic, no network, stdlib + Pillow only. Writes entry.png next
to this script by default, or to the path given as argv[1].
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024

PAPER = (247, 243, 234)
INK = (26, 26, 26)
NAVY = (30, 58, 95)
NAVY_DARK = (20, 40, 66)
RED = (185, 28, 28)
AMBER = (245, 185, 66)
CARD = (255, 255, 255)
BORDER = (205, 198, 184)
MUTED = (90, 86, 76)
ORANGE = (234, 88, 12)
GOLD = (217, 158, 43)


def find_font(bold=False, serif=False):
    cands = []
    if serif:
        cands = ["DejaVuSerif-Bold.ttf", "DejaVuSerif.ttf"]
    elif bold:
        cands = ["DejaVuSans-Bold.ttf"]
    else:
        cands = ["DejaVuSans.ttf"]
    bases = ["/usr/share/fonts/truetype/dejavu", "/usr/share/fonts/TTF",
             "/usr/local/share/fonts"]
    for base in bases:
        for name in cands:
            p = os.path.join(base, name)
            if os.path.exists(p):
                return p
    return None


def font(size, bold=False, serif=False):
    path = find_font(bold, serif)
    if path:
        return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def wrap(text, fnt, width):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if fnt.getlength(trial) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, text, fnt, fill, width, max_lines, lh):
    lines = wrap(text, fnt, width)[:max_lines]
    for i, line in enumerate(lines):
        draw.text((x, y + i * lh), line, font=fnt, fill=fill)
    return y + len(lines) * lh


# --- small pictograms, drawn with primitives -------------------------------

def icon(draw, kind, x, y, s=36):
    bg = {
        "fire": (234, 88, 12), "mine": (15, 76, 92), "missile": (120, 53, 15),
        "tariff": (30, 58, 95), "bank": (30, 58, 95), "ballot": (101, 67, 33),
        "blast": (185, 28, 28), "radar": (21, 94, 70), "drone": (100, 100, 110),
        "flag": (185, 28, 28), "vote": (88, 28, 135), "pick": (120, 53, 15),
        "parade": (190, 24, 93), "sat": (51, 65, 85), "gdp": (21, 94, 70),
        "crowd": (101, 67, 33),
    }[kind]
    draw.rounded_rectangle([x, y, x + s, y + s], radius=7, fill=bg)
    w = (255, 255, 255)
    c = s / 2
    if kind == "fire":
        draw.polygon([(x + c, y + 7), (x + s - 8, y + s - 9), (x + 8, y + s - 9)],
                     fill=(255, 200, 60))
        draw.polygon([(x + c, y + 15), (x + s - 12, y + s - 9), (x + 12, y + s - 9)],
                     fill=(255, 120, 30))
    elif kind == "mine":
        draw.ellipse([x + 10, y + 10, x + s - 10, y + s - 10], fill=w)
        for dx, dy in [(0, -11), (0, 11), (-11, 0), (11, 0),
                       (-8, -8), (8, -8), (-8, 8), (8, 8)]:
            draw.line([x + c, y + c, x + c + dx, y + c + dy], fill=w, width=2)
    elif kind == "missile":
        draw.polygon([(x + 8, y + s - 8), (x + s - 8, y + 8), (x + s - 14, y + 14),
                      (x + 14, y + s - 14)], fill=w)
        draw.polygon([(x + s - 8, y + 8), (x + s - 4, y + 16), (x + s - 16, y + 4)],
                     fill=(255, 200, 60))
    elif kind == "tariff":
        draw.line([(x + 6, y + s - 8), (x + 13, y + 18), (x + 20, y + 24),
                   (x + 27, y + 12), (x + s - 6, y + 8)], fill=w, width=3)
    elif kind == "bank":
        draw.polygon([(x + 6, y + 14), (x + c, y + 6), (x + s - 6, y + 14)], fill=w)
        for i in range(3):
            bx = x + 9 + i * 9
            draw.rectangle([bx, y + 16, bx + 4, y + s - 8], fill=w)
        draw.rectangle([x + 6, y + s - 8, x + s - 6, y + s - 5], fill=w)
    elif kind in ("ballot", "vote"):
        draw.rectangle([x + 9, y + 12, x + s - 9, y + s - 8], outline=w, width=2)
        draw.line([(x + 11, y + 20), (x + 16, y + 25), (x + 25, y + 13)],
                  fill=(255, 200, 60), width=3)
    elif kind == "blast":
        for k in range(8):
            import math
            a = math.pi * k / 4
            x2 = x + c + 13 * math.cos(a)
            y2 = y + c + 13 * math.sin(a)
            draw.line([x + c, y + c, x2, y2], fill=w, width=3)
        draw.ellipse([x + c - 5, y + c - 5, x + c + 5, y + c + 5],
                     fill=(255, 200, 60))
    elif kind == "radar":
        draw.ellipse([x + 8, y + 8, x + s - 8, y + s - 8], outline=w, width=2)
        draw.ellipse([x + 14, y + 14, x + s - 14, y + s - 14], outline=w, width=1)
        draw.line([x + c, y + c, x + s - 8, y + 10], fill=(255, 200, 60), width=2)
        draw.ellipse([x + c - 2, y + c - 2, x + c + 2, y + c + 2], fill=w)
    elif kind == "drone":
        for dx, dy in [(-9, -9), (9, -9), (-9, 9), (9, 9)]:
            draw.ellipse([x + c + dx - 4, y + c + dy - 4,
                          x + c + dx + 4, y + c + dy + 4], outline=w, width=2)
        draw.rectangle([x + c - 5, y + c - 4, x + c + 5, y + c + 4], fill=w)
    elif kind == "flag":
        draw.line([x + 10, y + 7, x + 10, y + s - 7], fill=w, width=3)
        draw.polygon([(x + 10, y + 7), (x + s - 7, y + 12), (x + 10, y + 18)],
                     fill=(255, 200, 60))
    elif kind == "pick":
        draw.line([(x + 7, y + s - 8), (x + s - 8, y + 9)], fill=w, width=3)
        draw.line([(x + 9, y + 9), (x + s - 9, y + 15)], fill=(255, 200, 60),
                  width=3)
    elif kind == "parade":
        draw.ellipse([x + 9, y + 8, x + 21, y + 22], fill=(255, 200, 60))
        draw.ellipse([x + 17, y + 14, x + 29, y + 28], fill=w)
        draw.line([x + 15, y + 22, x + 15, y + s - 6], fill=w, width=2)
    elif kind == "sat":
        draw.rectangle([x + 13, y + 13, x + s - 13, y + s - 13], fill=w)
        draw.rectangle([x + 5, y + 15, x + 12, y + s - 15], fill=(255, 200, 60))
        draw.rectangle([x + s - 12, y + 15, x + s - 5, y + s - 15],
                       fill=(255, 200, 60))
    elif kind == "gdp":
        for i, hgt in enumerate([8, 14, 20]):
            bx = x + 8 + i * 8
            draw.rectangle([bx, y + s - 7 - hgt, bx + 5, y + s - 7], fill=w)
    elif kind == "crowd":
        for cx in (x + 11, x + 25):
            draw.ellipse([cx - 4, y + 10, cx + 4, y + 18], fill=w)
            draw.pieslice([cx - 6, y + 19, cx + 6, y + 29], 180, 360, fill=w)
        draw.ellipse([x + c - 4, y + 8, x + c + 4, y + 16], fill=(255, 200, 60))
        draw.pieslice([x + c - 6, y + 17, x + c + 6, y + 27], 180, 360,
                      fill=(255, 200, 60))


# --- lead illustration: tanker fire on a night highway --------------------

def lead_art(draw, x0, y0, x1, y1):
    draw.rectangle([x0, y0, x1, y1], fill=(43, 48, 66))
    # glow behind the flames
    draw.ellipse([x0 + 55, y0 + 55, x1 - 55, y0 + 125], fill=(120, 50, 20))
    draw.ellipse([x0 + 75, y0 + 70, x1 - 75, y0 + 120], fill=(170, 70, 25))
    draw.polygon([(x0 + 90, y0 + 95), (x0 + 130, y0 + 25), (x0 + 165, y0 + 95)],
                 fill=(255, 140, 40))
    draw.polygon([(x0 + 150, y0 + 100), (x0 + 190, y0 + 35), (x0 + 225, y0 + 100)],
                 fill=(255, 200, 60))
    draw.polygon([(x0 + 205, y0 + 100), (x0 + 235, y0 + 45), (x0 + 262, y0 + 100)],
                 fill=(255, 140, 40))
    # smoke
    for cx, cy, r in [(x0 + 120, y0 + 22, 11), (x0 + 175, y0 + 14, 13),
                      (x0 + 225, y0 + 22, 10)]:
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(130, 128, 122))
    # road
    ry = y0 + 130
    draw.rectangle([x0, ry, x1, y1], fill=(28, 28, 30))
    for i in range(6):
        dx = x0 + 12 + i * 56
        draw.rectangle([dx, ry + 55, dx + 28, ry + 59], fill=(240, 240, 230))
    # tanker truck
    ty = ry + 8
    draw.rounded_rectangle([x0 + 55, ty, x0 + 235, ty + 34], radius=16,
                           fill=(200, 200, 205))
    draw.rounded_rectangle([x0 + 240, ty + 6, x0 + 285, ty + 34], radius=4,
                           fill=(150, 40, 40))
    draw.rectangle([x0 + 248, ty + 12, x0 + 268, ty + 22], fill=(180, 220, 240))
    for wx in (x0 + 80, x0 + 200, x0 + 258):
        draw.ellipse([wx - 11, ty + 30, wx + 11, ty + 52], fill=(10, 10, 10))
        draw.ellipse([wx - 4, ty + 37, wx + 4, ty + 45], fill=(120, 120, 120))


LEAD_HEAD = "CAIRO TANKER FIRE KILLS 31"
LEAD_BODY = ("A fuel tanker overturned and exploded on the Ring Road in Giza, "
             "killing 31 people and injuring 21. More than two dozen "
             "vehicles were destroyed in the blaze.")

# (icon, headline, body) — all events first reported 26 November 2026.
GRID = [
    ("mine", "MINES HIT TWO TANKERS IN HORMUZ",
     "IRGC says two tankers exploded on sea mines near Khasab, Oman."),
    ("missile", "HOUTHI STRIKE KILLS ONE AT JAZAN",
     "Projectile hits Saudi refinery; a Nepalese worker is killed."),
    ("tariff", "US TARIFFS HIT 14 PARTNERS",
     "Brazil and China denounce the proposals; China capped at 20%."),
    ("gdp", "DOW TOPS 50,000 FIRST TIME",
     "Milestone day for US stocks as tech shares retreat."),
    ("bank", "DE COS PICKED AS ECB CHIEF",
     "Eurozone leaders choose Spain's ex-central bank head."),
    ("ballot", "SPAIN TO VOTE ON SUNDAY",
     "Sanchez calls a snap election for 29 November."),
    ("blast", "RUSSIA STRIKES UKRAINE: 3 DEAD",
     "Missiles and 113 drones hit Kharkiv and a Kyiv mall."),
    ("radar", "NATO AWACS TO POLAND",
     "Radar jets sent after Russian missiles crashed in Poland."),
    ("drone", "TWO ITALIANS KILLED IN KUWAIT",
     "Shrapnel from intercepted Iranian drones kills two."),
    ("flag", "ISRAEL: DISPLACE 1M IN GAZA",
     "Minister threatens mass displacement if Hamas won't disarm."),
    ("vote", "GUINEA-BISSAU VOTE PUT OFF TO 2028",
     "Military rulers delay elections by about two years."),
    ("pick", "GOLD MINE FLOOD KILLS 13",
     "Illegal mine floods in Bogor, Indonesia; 13 still missing."),
    ("parade", "MACY'S PARADE MOVED TO SATURDAY",
     "Storm postpones the 100th parade, a first in its history."),
    ("sat", "SPACEX CLEARED FOR 1M SATELLITES",
     "FCC approves orbital data centres in space."),
    ("gdp", "US GDP REVISED UP TO 4.3%",
     "Third-quarter growth revised up 0.9 points, BEA says."),
    ("crowd", "KURDISH PROTESTS ERUPT IN IRAQ",
     "Baghdad seizes oil and borders; crowds march in Irbil."),
]

TICKER = ("CHAMPIONS LEAGUE: LIVERPOOL WIN, BAYERN BEATEN BY LILLE"
         "  \u2022  DEPARDIEU TO FACE TRIAL OVER ALLEGED 2018 RAPE"
         "  \u2022  KIM: WIDEN TACTICAL NUKE DEPLOYMENT")


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # --- masthead ---------------------------------------------------------
    d.rectangle([0, 0, W, 104], fill=NAVY)
    title_f = font(58, bold=True, serif=True)
    date_f = font(26, bold=True)
    t = "THE WORLD TODAY"
    d.text(((W - title_f.getlength(t)) / 2, 12), t, font=title_f, fill=(255, 255, 255))
    dt = "THURSDAY 26 NOVEMBER 2026"
    d.text(((W - date_f.getlength(dt)) / 2, 70), dt, font=date_f, fill=AMBER)
    d.rectangle([0, 104, W, 108], fill=RED)

    # --- lead -------------------------------------------------------------
    d.rounded_rectangle([16, 120, 1008, 352], radius=6, fill=CARD,
                        outline=BORDER, width=1)
    kick_f = font(15, bold=True)
    d.text((32, 132), "LEAD  \u2014  EGYPT", font=kick_f, fill=RED)
    head_f = font(46, bold=True)
    text_block(d, 32, 158, LEAD_HEAD, head_f, INK, 600, 2, 52)
    body_f = font(19)
    text_block(d, 32, 268, LEAD_BODY, body_f, (60, 58, 52), 600, 3, 25)
    lead_art(d, 660, 132, 992, 340)

    # --- grid 4 x 4 -------------------------------------------------------
    cw, ch, gx, gy = 244, 130, 8, 8
    head16 = font(16, bold=True)
    body13 = font(13)
    for i, (kind, head, body) in enumerate(GRID):
        row, col = divmod(i, 4)
        x = 16 + col * (cw + gx)
        y = 364 + row * (ch + gy)
        d.rounded_rectangle([x, y, x + cw, y + ch], radius=6, fill=CARD,
                            outline=BORDER, width=1)
        icon(d, kind, x + 10, y + 10)
        text_block(d, x + 56, y + 9, head, head16, INK, cw - 66, 3, 19)
        text_block(d, x + 10, y + 68, body, body13, MUTED, cw - 20, 3, 16)

    # --- ticker -----------------------------------------------------------
    d.rectangle([0, 920, W, 968], fill=NAVY_DARK)
    tick_size = 15
    tick_f = font(tick_size, bold=True)
    while tick_f.getlength(TICKER) > W - 24 and tick_size > 10:
        tick_size -= 1
        tick_f = font(tick_size, bold=True)
    tw = tick_f.getlength(TICKER)
    d.text(((W - tw) / 2, 934), TICKER, font=tick_f, fill=(255, 255, 255))

    # --- footer -----------------------------------------------------------
    foot_f = font(12)
    foot = ("17 stories + 3 ticker  \u2022  7 regions  \u2022  All events first "
            "reported 26 November 2026  \u2022  Sources: Daily Summary Of, "
            "Dow Jones Newswires, BEA")
    fw = foot_f.getlength(foot)
    d.text(((W - fw) / 2, 980), foot, font=foot_f, fill=MUTED)

    return img


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img = build()
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    img.save(out, format="PNG", optimize=True)


if __name__ == "__main__":
    main()
