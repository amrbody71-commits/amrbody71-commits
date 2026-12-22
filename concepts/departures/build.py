"""Builds the "Departures" split-flap board: SVG files plus README.departures.md.

Run from anywhere: python build.py   (Python 3.12, standard library only)
"""
import json
import re
import xml.dom.minidom
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROFILE = HERE.parents[1]
DATA = PROFILE.parent / "studio" / "data" / "rows.json"
README = PROFILE / "README.departures.md"
REL = "concepts/departures/"
SITE = "https://abdelrahmanshaaban.com"

W = 838
BOARD, CELL, INK, AMBER, GREY = "#000000", "#141414", "#F2F2F2", "#F2A22C", "#9AA3B5"
MONO = 'ui-monospace,SFMono-Regular,Menlo,Consolas,"Liberation Mono",monospace'

# Column left edges and widths in cells
PITCH, CW, CH = 20, 18, 28
X_DATE, X_NAME, X_TYPE, X_STATUS = 24, 168, 632, 736
N_DATE, N_NAME, N_TYPE, N_STATUS = 6, 22, 4, 4

ROW_H, BAND_H = 60, 34  # 60px stays above 24px when scaled to a phone
ROW_STAGGER, CELL_STAGGER, FLIP = 0.08, 0.025, 0.24

GROUPS = [("HACKATHONS", ["hack"], "HACK"),
          ("TOOLS", ["tools1", "tools2"], "TOOL"),
          ("WORLDS", ["worlds1", "worlds2"], "3D")]


def fit(text, cells):
    """Upper-case and cut to the cell count, preferring a word boundary."""
    text = text.upper()
    if len(text) > cells:
        cut = text[:cells + 1]
        text = cut[:cut.rfind(" ")] if " " in cut else text[:cells]
    return text.ljust(cells)


def flaps(word, x, y, start, colour=INK, cw=CW, ch=CH, pitch=PITCH, size=18, col=0):
    """One static blank flap per cell, with the lettered flap dropping in over it."""
    blanks, live = [], []
    for i, char in enumerate(word):
        cx = x + i * pitch
        mid = ch / 2
        blanks.append(f'<rect x="{cx}" y="{y}" width="{cw}" height="{ch}" rx="2" fill="{CELL}"/>')
        blanks.append(f'<path d="M{cx} {y + mid}h{cw}" stroke="{BOARD}"/>')
        if char == " ":
            face = ""
        else:
            face = (f'<text x="{cw / 2:g}" y="{mid + size * 0.36:.1f}" font-size="{size}" '
                    f'fill="{colour}" text-anchor="middle">{escape(char)}</text>')
        delay = start + (col + i) * CELL_STAGGER
        live.append(
            f'<g transform="translate({cx} {y})"><g class="f" style="animation-delay:{delay:.3f}s;'
            f'transform-origin:{cw / 2:g}px {mid:g}px">'
            f'<rect width="{cw}" height="{ch}" rx="2" fill="{CELL}"/>{face}'
            f'<path d="M0 {mid:g}h{cw}" stroke="{BOARD}"/></g></g>')
    return "".join(blanks), "".join(live)


def plain(x, y, text, size=12, colour=GREY, extra=""):
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{colour}" class="s" '
            f'xml:space="preserve"{extra}>{escape(text)}</text>')


def svg(filename, height, title, body, board=None):
    style = (
        f"text{{font-family:{MONO};font-weight:600}}"
        ".s{font-weight:400}"
        f".f{{animation:flap {FLIP}s linear backwards}}"
        "@keyframes flap{0%{transform:scaleY(0)}35%{transform:scaleY(.75)}"
        "55%{transform:scaleY(.2)}100%{transform:scaleY(1)}}"
        "@media (prefers-reduced-motion:reduce){.f{animation:none}}"
    )
    board = board or f'<rect width="{W}" height="{height}" fill="{BOARD}"/>'
    out = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{height}" '
           f'viewBox="0 0 {W} {height}" role="img"><title>{escape(title)}</title>'
           f"<style>{style}</style>{board}{body}</svg>\n")
    xml.dom.minidom.parseString(out)  # fail loudly on malformed output
    size = len(out.encode("utf-8"))
    assert size < 40_000, f"{filename} is {size} bytes"
    (HERE / filename).write_text(out, encoding="utf-8", newline="\n")
    print(f"{filename:28} {size:6} bytes")


def img(filename, alt):
    return f'<img src="{REL}{filename}" width="100%" align="top" alt="{escape(alt)}">'


def link(href, inner):
    return f'<a href="{escape(href)}">{inner}</a>'


def header():
    name = "ABDELRAHMAN SHAABAN"
    about = ("Growth and AI at HAAVN. MSc Management, LSE. "
             "BEng Mechanical Engineering with Management, Manchester.")
    blanks, live = flaps(name, X_DATE, 20, 0, cw=22, ch=34, pitch=24, size=21)
    body = blanks + live
    body += plain(X_DATE, 76, about)
    body += plain(814, 44, "DEPARTURES", 21, AMBER, ' style="text-anchor:end;letter-spacing:4px;font-weight:700"')
    body += f'<rect x="{X_DATE}" y="96" width="790" height="2" fill="{AMBER}"/>'
    for x, label in ((X_DATE, "DATE"), (X_NAME, "PROJECT"), (X_TYPE, "TYPE"), (X_STATUS, "STATUS")):
        body += plain(x, 132, label, 12, GREY, ' style="letter-spacing:2px"')
    r = 8
    board = (f'<path fill="{BOARD}" d="M0 150V{r}Q0 0 {r} 0H{W - r}Q{W} 0 {W} {r}V150Z"/>')
    title = f"Abdelrahman Shaaban, departures board. {about}"
    svg("header.svg", 150, title, body, board)
    return link(SITE, img("header.svg", title))


def row(item, kind, date, status, index, band=""):
    """One project row. The first row of a group also carries the group label.

    A separate 34px divider image would be shorter than GitHub's 24px line box on
    phones and leave a white stripe, so the label lives inside the row.
    """
    start = index * ROW_STAGGER
    blanks, live = "", ""
    col = 0
    for word, x, colour in ((fit(date, N_DATE), X_DATE, INK), (fit(item["name"], N_NAME), X_NAME, INK),
                            (fit(kind, N_TYPE), X_TYPE, INK), (fit(status, N_STATUS), X_STATUS, AMBER)):
        b, l = flaps(word, x, 7, start, colour, col=col)
        blanks, live, col = blanks + b, live + l, col + len(word)
    assert (col - 1) * CELL_STAGGER + FLIP < 1.6
    assert X_NAME + len(item["line"]) * 7.25 <= W - 8, f"line too long: {item['line']}"
    body = blanks + live + plain(X_NAME, 52, item["line"])
    fact = item["fact"].rstrip(".")
    alt = f"{item['name']}. {item['line'].rstrip('.')}. {fact}."
    filename = f"row-{index:02d}-{item['id']}.svg"
    height = ROW_H
    if band:
        label = plain(X_DATE, 24, band, 13, AMBER, ' style="letter-spacing:5px;font-weight:700"')
        body = f'{label}<g transform="translate(0 {BAND_H})">{body}</g>'
        alt = f"{band.title()}. {alt}"
        height += BAND_H
    svg(filename, height, alt, body)
    return link(item["href"], img(filename, alt))


def footer(index):
    links = "abdelrahmanshaaban.com   linkedin.com/in/abdelrahman-shaaban1   instagram.com/shaaban__ai"
    blanks, live = flaps("BOARDING", X_NAME, 10, index * ROW_STAGGER, AMBER)
    body = blanks + live + plain(X_NAME, 57, links)
    r = 8
    board = f'<path fill="{BOARD}" d="M0 0H{W}V{70 - r}Q{W} 70 {W - r} 70H{r}Q0 70 0 {70 - r}Z"/>'
    title = "Boarding. abdelrahmanshaaban.com, linkedin.com/in/abdelrahman-shaaban1, instagram.com/shaaban__ai"
    svg("footer.svg", 70, title, body, board)
    return link(SITE, img("footer.svg", title))


def status_for(item, is_first_hack):
    if is_first_hack:
        return "WON"
    if "vercel.app" in item["href"]:
        return "LIVE"
    if "github.com" in item["href"]:
        return "CODE"
    raise ValueError(f"no status rule for {item['href']}")


def date_for(item, kind):
    if kind != "HACK":
        return "2026"
    day, month = re.search(r"(\d{1,2}) (Nov|Dec) 2026", item["fact"]).groups()
    return f"{int(day):02d} {month.upper()}"


def main():
    rows = {r["id"]: r["items"] for r in json.loads(DATA.read_text(encoding="utf-8"))["rows"]}
    parts, index = [header()], 0
    for label, ids, kind in GROUPS:
        for n, item in enumerate(i for rid in ids for i in rows[rid]):
            index += 1
            parts.append(row(item, kind, date_for(item, kind),
                             status_for(item, kind == "HACK" and n == 0), index,
                             label if n == 0 else ""))
    parts.append(footer(index + 1))

    live = (PROFILE / "README.md").read_text(encoding="utf-8")
    tail = live.split("\n", 1)[1]
    assert tail.lstrip().startswith('<p align="center">')
    README.write_text(f"<p>{''.join(parts)}</p>\n{tail}", encoding="utf-8", newline="\n")
    print("wrote", README)

    block = README.read_text(encoding="utf-8").split("\n", 1)[0]
    preview = f"""<!doctype html><meta charset="utf-8"><title>Departures preview</title>
<style>
body{{margin:0;background:#fff;color:#1f2328;font:16px/1.5 -apple-system,"Segoe UI",Helvetica,Arial,sans-serif}}
body.dark{{background:#0d1117;color:#f0f6fc}}
.col{{width:838px;padding:32px;margin:0 auto}}
.col p{{margin:0 0 16px}}
.col img{{max-width:100%;box-sizing:content-box}}
</style>
<body><script>if(location.search==="?dark")document.body.className="dark"</script>
<div class="col">{block}</div></body>
"""
    (PROFILE / "_preview_departures.html").write_text(preview, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
