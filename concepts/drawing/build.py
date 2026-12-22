"""Build the "Drawing sheet" README variant. Standard library only.

Reads ../../../studio/data/rows.json, writes SVGs next to this file,
../../README.drawing.md and ../../_preview_drawing.html.
"""
import json
import math
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROFILE = HERE.parent.parent
DATA = PROFILE.parent / "studio" / "data" / "rows.json"
REL = "concepts/drawing"
SITE = "https://abdelrahmanshaaban.com"

SHEET, INK, AMBER = "#0F2D5C", "#EAF2FF", "#F2A22C"
FACE, SIDE_L, SIDE_R = "#163A70", "#0B2349", "#10305F"
FONT = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"
W = 838
COLS = (10, 62, 236, 600, 828)  # parts list vertical rules
HERO_H, HEAD_H, ROW_H, FOOT_H = 520, 34, 46, 60
C30 = math.cos(math.radians(30))


def f(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def text(x, y, s, size=10, anchor="start", extra="", fill=INK):
    a = "" if anchor == "start" else f' text-anchor="{anchor}"'
    return f'<text x="{f(x)}" y="{f(y)}" font-size="{size}" fill="{fill}"{a}{extra}>{escape(s, quote=False)}</text>'


def line(x1, y1, x2, y2, width=1, extra=""):
    return f'<path d="M{f(x1)} {f(y1)}L{f(x2)} {f(y2)}" stroke-width="{width}"{extra}/>'


def svg(height, title, body, offset=0, style=""):
    """Sheet background plus a 20px grid kept in phase across stacked images."""
    gy = -(offset % 20)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{height}" viewBox="0 0 {W} {height}">'
        f"<title>{escape(title)}</title>"
        f"<style>text{{font-family:{FONT};stroke:none;text-rendering:geometricPrecision}}path,rect,circle,ellipse,polygon{{stroke:{INK};fill:none}}{style}</style>"
        f'<defs><pattern id="g" x="0" y="{gy}" width="20" height="20" patternUnits="userSpaceOnUse">'
        f'<path d="M.5 0V20M0 .5H20" style="stroke-opacity:.08" stroke-width="1"/></pattern></defs>'
        f'<rect width="{W}" height="{height}" style="fill:{SHEET};stroke:none"/>'
        f'<rect width="{W}" height="{height}" style="fill:url(#g);stroke:none"/>'
        f"{body}</svg>"
    )


# ---------------------------------------------------------------- hero

def dl(t):
    return f' style="animation-delay:{t:.2f}s"'


def draw(d, delay, width=1, extra="", fill=None):
    """A line the plotter draws."""
    css = f"animation-delay:{delay:.2f}s" + (f";fill:{fill}" if fill else "")
    return f'<path class="d" pathLength="1" d="{d}" stroke-width="{width}"{extra} style="{css}"/>'


def fade(inner, delay, cls="f"):
    return f'<g class="{cls}"{dl(delay)}>{inner}</g>'


def arrow(x, y, dx, dy, size=6):
    """Filled drafting arrowhead with its tip at (x, y), pointing along (dx, dy)."""
    px, py = -dy, dx
    bx, by = x - dx * size, y - dy * size
    return (f'<path d="M{f(x)} {f(y)}L{f(bx + px * 2)} {f(by + py * 2)}L{f(bx - px * 2)} {f(by - py * 2)}Z" '
            f'style="fill:{INK};stroke:none"/>')


def hero(items):
    style = (
        ".d{stroke-dasharray:1;stroke-dashoffset:0;animation:d .7s ease-out backwards}"
        "@keyframes d{from{stroke-dashoffset:1}}"
        ".f{animation:f .4s ease-out backwards}@keyframes f{from{opacity:0}}"
        ".p{animation:f .25s ease-out backwards}"
        ".p .d{animation-duration:.55s}"
        ".b{transform-box:fill-box;transform-origin:center;animation:b .3s cubic-bezier(.3,1.6,.5,1) backwards}"
        "@keyframes b{from{opacity:0;transform:scale(.3)}}"
        "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"
    )
    out = []

    # sheet border and zones (bottom stays open: the parts list continues the frame)
    out.append(draw(f"M10 {HERO_H}V10H828V{HERO_H}", 0, 1.5))
    zones = []
    for i in range(8):
        x0 = 10 + i * 818 / 8
        if i:
            zones.append(line(x0, 2, x0, 10))
        zones.append(text(x0 + 818 / 16, 8.2, str(i + 1), 8, "middle"))
    for i, letter in enumerate("ABCD"):
        y0 = 10 + i * 510 / 4
        if i:
            zones.append(line(2, y0, 10, y0))
        zones.append(text(5.2, y0 + 510 / 8 + 3, letter, 8, "middle"))
    out.append(fade("".join(zones), 0.3))

    # notes
    notes = ["NOTES:", "1. ALL PARTS BUILT BY HAND", "   WITH AI TOOLS.",
             "2. EVERY ROW IN THE PARTS", "   LIST IS A LINK."]
    out.append(fade("".join(
        text(26, 34 + i * 15, s, 10.5, extra=' xml:space="preserve"' + (' font-weight="bold"' if i == 0 else ""))
        for i, s in enumerate(notes)), 0.4))

    # exploded stack
    L, B, T = 72, 36, 5          # plate length, breadth, thickness
    CX, TOP, PITCH, GAP = 400, 32, 27, 39
    LX, RX = 290, 510            # balloon columns
    ys, y = [], TOP
    for i in range(15):
        if i:
            y += PITCH
        if i in (3, 9):
            y += GAP - PITCH + 12
        ys.append(y)
    height = (L + B) / 2 + T
    # squeeze to fit the sheet
    k = (500 - height - TOP) / (ys[-1] - TOP)
    ys = [TOP + (v - TOP) * k for v in ys]

    plates, balloons = [], []
    for i in range(15):
        yt = ys[i]
        ox = CX - (L - B) * C30 / 2

        def iso(u, v, dz=0, ox=ox, yt=yt):
            return (ox + (u - v) * C30, yt + (u + v) * 0.5 + dz)

        def poly(*pts):
            return "M" + "L".join(f"{f(a)} {f(b)}" for a, b in pts) + "Z"

        p0, p1, p2, p3 = iso(0, 0), iso(L, 0), iso(L, B), iso(0, B)
        q1, q2, q3 = iso(L, 0, T), iso(L, B, T), iso(0, B, T)
        delay = 0.55 + i * 0.105
        g = [draw(poly(p3, p2, q2, q3), delay, 1.2, fill=SIDE_L),
             draw(poly(p2, p1, q1, q2), delay, 1.2, fill=SIDE_R),
             draw(poly(p0, p1, p2, p3), delay, 1.2, fill=FACE)]

        def hole(u, v, r):
            cx, cy = iso(u, v)
            return (f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(r * 1.2247)}" ry="{f(r * 0.7071)}" '
                    f'stroke-width=".8"/>')

        if i < 3:                 # hackathons: one large bore
            g.append(hole(L / 2, B / 2, 11) + hole(L / 2, B / 2, 6))
        elif i < 9:               # tools: four fixing holes
            g.append("".join(hole(u, v, 3.2) for u in (8, L - 8) for v in (8, B - 8)))
        else:                     # worlds: bore and two fixing holes
            g.append(hole(L / 2, B / 2, 13) + hole(8, B - 8, 3.2) + hole(L - 8, B - 8, 3.2))
        plates.append(f'<g class="p"{dl(delay)}>{"".join(g)}</g>')

        # leader and balloon: odd items right, even items left
        right = i % 2 == 0
        ax, ay = iso(L - 7, 6) if right else iso(6, B - 7)
        bx, by = (RX if right else LX), ay - 6
        s = -1 if right else 1
        ang = math.atan2(ay - by, ax - bx)
        ex, ey = bx + 11 * math.cos(ang), by + 11 * math.sin(ang)
        pop = 2.3 + i * 0.05
        balloons.append(
            draw(f"M{f(ax)} {f(ay)}L{f(ex)} {f(ey)}", pop - 0.25, 0.9)
            + fade(f'<circle cx="{f(ax)}" cy="{f(ay)}" r="2" style="fill:{INK};stroke:none"/>', pop - 0.2)
            + fade(f'<circle cx="{bx}" cy="{f(by)}" r="11" stroke-width="1.3" style="fill:{SHEET}"/>'
                   + text(bx, by + 4, str(i + 1), 11.5, "middle", ' font-weight="bold"', AMBER), pop, "b")
        )

    # lower plates sit behind the ones above them
    out.extend(reversed(plates))
    # dash-dot centre line, over the parts as on a real drawing
    out.append(fade(
        line(CX, 16, CX, 512, 0.8, ' stroke-dasharray="14 3 2 3" style="stroke-opacity:.75"'), 2.0))
    out.extend(balloons)

    # group brackets
    BX = 254
    for gi, (label, a, b) in enumerate((("HACKATHONS", 0, 2), ("TOOLS", 3, 8), ("WORLDS", 9, 14))):
        y0 = ys[a] + 6
        y1 = ys[b] + height - 6
        mid = (y0 + y1) / 2
        d = 2.0 + gi * 0.15
        out.append(draw(f"M{BX + 24} {f(y0)}H{BX - 6}M{BX + 24} {f(y1)}H{BX - 6}", d, 0.7))
        out.append(draw(f"M{BX} {f(y0)}V{f(y1)}", d, 1))
        out.append(fade(
            arrow(BX, y0, 0, -1) + arrow(BX, y1, 0, 1)
            + text(BX - 7, mid, label, 11.5, "middle",
                   f' font-weight="bold" letter-spacing="1.5" transform="rotate(-90 {BX - 7} {f(mid)})"'),
            d + 0.3))

    # revision table, top right
    out.append(draw("M598 10V48H828M598 28H828M638 10V48M760 10V48", 0.5, 1))
    out.append(fade(
        text(618, 22, "REV", 8.5, "middle") + text(699, 22, "DESCRIPTION", 8.5, "middle")
        + text(794, 22, "DATE", 8.5, "middle")
        + f'<path d="M618 31L626 45H610Z" stroke-width="1.3" style="stroke:{AMBER}"/>'
        + text(618, 43, "A", 8.5, "middle", ' font-weight="bold"', AMBER)
        + text(699, 42, "FIRST ISSUE", 9.5, "middle") + text(794, 42, "DEC 2026", 9.5, "middle"), 0.9))

    # plan view of a typical plate
    x0, y0, pw, ph = 590, 134, 172, 88
    out.append(draw(f"M{x0} {y0}h{pw}v{ph}h{-pw}Z", 1.2, 1.3))
    holes = "".join(f'<circle cx="{x}" cy="{y}" r="6"/>'
                    for x in (x0 + 18, x0 + pw - 18) for y in (y0 + 18, y0 + ph - 18))
    mx, my = x0 + pw / 2, y0 + ph / 2
    centre = (line(mx - 36, my, mx + 36, my, 0.7, ' stroke-dasharray="10 3 2 3"')
              + line(mx, my - 36, mx, my + 36, 0.7, ' stroke-dasharray="10 3 2 3"'))
    out.append(fade(holes + f'<circle cx="{f(mx)}" cy="{f(my)}" r="24"/><circle cx="{f(mx)}" cy="{f(my)}" r="13"/>'
                    + centre, 1.8))
    out.append(draw(f"M{x0} {y0 + ph + 4}v24M{x0 + pw} {y0 + ph + 4}v24M{x0} {y0 + ph + 22}h{pw}"
                    f"M{x0 + pw + 4} {y0}h24M{x0 + pw + 4} {y0 + ph}h24M{x0 + pw + 22} {y0}v{ph}", 1.6, 0.7))
    dy, dx = y0 + ph + 22, x0 + pw + 22
    out.append(fade(
        arrow(x0, dy, -1, 0) + arrow(x0 + pw, dy, 1, 0) + arrow(dx, y0, 0, -1) + arrow(dx, y0 + ph, 0, 1)
        + text(mx, dy - 5, str(L), 10, "middle")
        + text(dx - 5, my, str(B), 10, "middle", f' transform="rotate(-90 {dx - 5} {f(my)})"')
        + text(mx, 284, "PLAN VIEW, TYPICAL PLATE", 10.5, "middle", ' font-weight="bold"')
        + text(mx, 299, "15 OFF", 9.5, "middle"), 1.9))

    # title block
    tx, ty = 530, 352
    out.append(draw(f"M{tx} {HERO_H}V{ty}H828", 0.35, 1.5))
    out.append(draw(f"M{tx} 390H828M{tx} 422H828M{tx} 466H828M{tx} 494H828"
                    f"M650 390V422M624 494V{HERO_H}M741 494V{HERO_H}", 0.6, 0.9))

    def label(x, y, s):
        return text(x, y, s, 7, extra=' fill-opacity=".72"')

    l = tx + 7
    out.append(fade(
        label(l, ty + 11, "TITLE")
        + text(l, ty + 29, "THINGS I HAVE BUILT, GENERAL ASSEMBLY", 11.5, extra=' font-weight="bold" textLength="284" lengthAdjust="spacingAndGlyphs"')
        + label(l, 400, "DRAWN BY") + text(l, 415, "A. SHAABAN", 10.5)
        + label(657, 400, "ROLE") + text(657, 415, "GROWTH AND AI AT HAAVN", 10.5)
        + label(l, 432, "EDUCATION")
        + text(l, 447, "MSC MANAGEMENT, LSE /", 8.6)
        + text(l, 459, "BENG MECHANICAL ENGINEERING WITH MANAGEMENT, MANCHESTER", 8.6,
               extra=' textLength="284" lengthAdjust="spacingAndGlyphs"')
        + label(l, 476, "SITE") + text(l, 488, "ABDELRAHMANSHAABAN.COM", 10.5)
        + label(l, 503, "SHEET") + text(l, 515, "1 OF 1", 10)
        + label(631, 503, "DATE") + text(631, 515, "DEC 2026", 10)
        + label(748, 503, "SCALE") + text(748, 515, "NTS", 10), 1.0))

    title = "Assembly drawing: things I have built, general assembly"
    return svg(HERO_H, title, "".join(out), 0, style)


# ---------------------------------------------------------------- parts list

def rules(height, verticals=True):
    out = line(10, 0, 10, height, 1.5) + line(828, 0, 828, height, 1.5)
    if verticals:
        out += "".join(line(x, 0, x, height, 0.9) for x in COLS[1:-1])
    return out


def header():
    body = rules(HEAD_H) + line(10, 0.75, 828, 0.75, 1.5) + line(10, HEAD_H - 0.75, 828, HEAD_H - 0.75, 1.5)
    body += text(36, 22, "ITEM", 11, "middle", ' font-weight="bold"')
    for x, s in zip(COLS[1:], ("PART NAME", "DESCRIPTION", "MATERIAL")):
        body += text(x + 10, 22, s, 11, extra=' font-weight="bold" letter-spacing="1"')
    return svg(HEAD_H, "Parts list: item, part name, description, material", body, HERO_H)


def wrap(s, width, lines=2):
    """Greedy word wrap with a clean ellipsis if the text will not fit."""
    out = [""]
    for word in s.split():
        trial = f"{out[-1]} {word}".strip()
        if len(trial) <= width or not out[-1]:
            out[-1] = trial
        else:
            out.append(word)
    if len(out) > lines:
        out = out[:lines]
        out[-1] = out[-1][: width - 3].rstrip(" ,.") + "..."
    return [o if len(o) <= width else o[: width - 3] + "..." for o in out]


def block(x, lines, size, lead):
    y = ROW_H / 2 + size * 0.36 - (len(lines) - 1) * lead / 2
    return "".join(text(x, y + i * lead, s, size) for i, s in enumerate(lines))


def row(n, item, offset):
    body = rules(ROW_H) + line(10, ROW_H - 0.5, 828, ROW_H - 0.5, 0.9)
    body += (f'<circle cx="36" cy="23" r="12" stroke-width="1.5" style="stroke:{AMBER}"/>'
             + text(36, 27.2, str(n), 12, "middle", ' font-weight="bold"', AMBER))
    body += text(COLS[1] + 9, 27.5, item["name"].upper(), 12.5, extra=' font-weight="bold"')
    # character limits assume a 0.6em advance, the widest of the listed fonts
    body += block(COLS[2] + 10, wrap(item["line"].upper(), int((COLS[3] - COLS[2] - 16) / 6.3)), 10.5, 14)
    body += block(COLS[3] + 10, wrap(item["fact"].upper(), int((COLS[4] - COLS[3] - 14) / 6.0)), 10, 14)
    return svg(ROW_H, f"{n}. {item['name']}. {item['line']} {item['fact']}.", body, offset)


def footer(offset):
    body = f'<path d="M10 0V50H828V0" stroke-width="1.5"/>'
    links = ["ABDELRAHMANSHAABAN.COM", "LINKEDIN.COM/IN/ABDELRAHMAN-SHAABAN1", "INSTAGRAM.COM/SHAABAN__AI"]
    body += text(419, 30, "\u00a0\u00a0\u00a0".join(links), 11, "middle")
    return svg(FOOT_H, "abdelrahmanshaaban.com, linkedin.com/in/abdelrahman-shaaban1, instagram.com/shaaban__ai",
               body, offset)


# ---------------------------------------------------------------- build

def img(name, alt, href):
    return (f'<a href="{escape(href)}"><img src="{REL}/{name}" width="100%" align="top" '
            f'alt="{escape(alt)}"></a>')


def main():
    rows = json.loads(DATA.read_text(encoding="utf-8"))["rows"]
    items = [it for r in rows for it in r["items"]]
    assert len(items) == 15, len(items)

    files = {"hero.svg": hero(items), "parts-header.svg": header()}
    tags = [
        img("hero.svg",
            "Engineering assembly drawing by A. Shaaban: things I have built, general assembly. 15 isometric "
            "plates exploded into three groups: hackathons, tools and worlds. Growth and AI at Haavn. MSc "
            "Management, LSE. BEng Mechanical Engineering with Management, Manchester.", SITE),
        img("parts-header.svg", "Parts list. Item, part name, description, material.", SITE),
    ]
    offset = HERO_H + HEAD_H
    for n, item in enumerate(items, 1):
        name = f"part-{n:02d}.svg"
        files[name] = row(n, item, offset)
        tags.append(img(name, f"{n}. {item['name']}. {item['line']} {item['fact']}.", item["href"]))
        offset += ROW_H
    files["parts-footer.svg"] = footer(offset)
    tags.append(img("parts-footer.svg",
                    "abdelrahmanshaaban.com, linkedin.com/in/abdelrahman-shaaban1, instagram.com/shaaban__ai", SITE))

    for name, content in files.items():
        (HERE / name).write_text(content, encoding="utf-8", newline="\n")
        limit = 120_000 if name == "hero.svg" else 12_000
        size = len(content.encode("utf-8"))
        assert size < limit, (name, size)
        assert "\u2014" not in content, name

    block_p = "<p>" + "".join(tags) + "</p>"
    live = (PROFILE / "README.md").read_bytes().decode("utf-8")
    tail = live.split("\n", 1)[1]
    (PROFILE / "README.drawing.md").write_bytes((block_p + "\n" + tail).encode("utf-8"))

    (PROFILE / "_preview_drawing.html").write_text(
        '<!doctype html><meta charset="utf-8"><title>Drawing sheet preview</title>'
        "<style>body{margin:0;background:#fff;color:#1f2328;font:16px/1.5 -apple-system,Segoe UI,sans-serif}"
        "main{width:838px;margin:0 auto;padding:32px}img{max-width:100%;border-style:none}p{margin:0 0 16px}"
        "@media (prefers-color-scheme:dark){body{background:#0d1117;color:#e6edf3}}</style>"
        f"<main>{block_p}\n</main>\n", encoding="utf-8")

    for name in files:
        print(f"{name}\t{(HERE / name).stat().st_size}")


if __name__ == "__main__":
    main()
