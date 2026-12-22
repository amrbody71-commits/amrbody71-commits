# Builds ../profile/README.md (and a local preview page) from data/rows.json
import json, html, io
rows = {r['id']: r for r in json.load(open('data/rows.json', encoding='utf-8'))['rows']}
SITE = 'https://abdelrahmanshaaban.com'

def img(src, w, alt, href=None):
    t = f'<img src="assets/{src}" width="{w}" align="top" alt="{html.escape(alt, quote=True)}">'
    return f'<a href="{href}">{t}</a>' if href else t

def wall(rid):
    out = []
    for i, it in enumerate(rows[rid]['items']):
        alt = f"{it['name'].title() if it['name'].isupper() else it['name']}. {it['line']} {it['fact']}."
        out.append(img(f'{rid}-{i}.webp', '33.33%', alt, it['href']))
    return ''.join(out)

parts = [
    img('hero.webp', '100%', 'Abdelrahman Shaaban. My 3D avatar dances in front of bronze letters that spell ABDEL. I build AI tools to solve my own problems, then teach people how. MSc Management at LSE, BEng Mechanical Engineering with Management at Manchester.', SITE),
    img('sign-0.webp', '25%', 'Signpost: website. abdelrahmanshaaban.com', SITE)
    + img('sign-1.webp', '25%', 'Signpost: Instagram. @shaaban__ai', 'https://www.instagram.com/shaaban__ai/')
    + img('sign-2.webp', '25%', 'Signpost: LinkedIn. abdelrahman-shaaban1', 'https://www.linkedin.com/in/abdelrahman-shaaban1')
    + img('sign-3.webp', '25%', 'Signpost: email. shaaban721@outlook.com', 'mailto:shaaban721@outlook.com'),
    img('strip-hackathons.webp', '100%', 'Hackathons. Three, each built in a day. My avatar sprints past the word.'),
    wall('hack'),
    img('crew-cards.webp', '100%', 'The Wellness Crew cards: Bruce the head coach, Andy for sleep, Lori for food and Dave for exercise. On the site each card is a 3D hologram you can tilt.', 'https://wellness-crew.vercel.app/viewer/crew-card.html'),
    img('strip-tools.webp', '100%', 'Tools. Built for my own problems, open for anyone.'),
    wall('tools1'), wall('tools2'),
    img('strip-worlds.webp', '100%', 'Worlds. Real-time 3D in a browser tab. My avatar does a backflip.'),
    wall('worlds1'), wall('worlds2'),
    img('footer.webp', '100%', 'Connect. My avatar waves. abdelrahmanshaaban.com, linkedin.com/in/abdelrahman-shaaban1, instagram.com/shaaban__ai, shaaban721@outlook.com', SITE),
]
column = '<p>' + ''.join(parts) + '</p>'

def links(rid_list):
    out = []
    for rid in rid_list:
        for it in rows[rid]['items']:
            nm = it['name'].title() if it['name'].isupper() else it['name']
            nm = {'Lse Events': 'LSE Events', 'Omr': 'OMR', 'Duat': 'DUAT', "Jumu'Ah Manchester": "Jumu'ah Manchester"}.get(nm, nm)
            out.append(f"[{nm}]({it['href']})")
    return out

text = f"""
<p align="center">
<a href="{SITE}"><b>abdelrahmanshaaban.com</b></a>
&nbsp;·&nbsp;
<a href="https://www.linkedin.com/in/abdelrahman-shaaban1">LinkedIn</a>
&nbsp;·&nbsp;
<a href="https://www.instagram.com/shaaban__ai/">@shaaban__ai</a>
&nbsp;·&nbsp;
<a href="mailto:shaaban721@outlook.com">shaaban721@outlook.com</a>
</p>

Every picture above is a link. The same list in text:

**Hackathons.** [Guideline top-up](https://gtg-evidence-top-up.vercel.app) won the National MedTech Hackathon in Manchester on 14 November 2026. [Pamoja](https://github.com/amrbody71-commits/pamoja) was built at Build Circuit in London on 28 November 2026 with Abdulrahman Khafagi. [Wellness Crew](https://wellness-crew.vercel.app) was built at the Encode Club Wellness Hackathon in London on 5 December 2026.

**Tools.** {', '.join(links(['tools1', 'tools2']))}, [Receipt Roll](https://github.com/amrbody71-commits/receipt-roll).

**Worlds.** {', '.join(links(['worlds1', 'worlds2']))}.

<sub>The 3D on this page is my own avatar, rendered with three.js. Guideline top-up and Wellness Crew were team builds.</sub>
"""
readme = column + '\n' + text
assert '\u2014' not in readme
open('../profile/README.md', 'w', encoding='utf-8', newline='\n').write(readme)

# local preview that mimics the GitHub README column
body = text
import re
body = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', body)
body = re.sub(r'\[(.+?)\]\((.+?)\)', r'<a href="\2">\1</a>', body)
body = '\n'.join(f'<p>{l}</p>' if l and not l.startswith('<') and not l.startswith('&') else l for l in body.split('\n'))
page = f"""<!doctype html><meta charset="utf-8"><style>
body{{margin:0;background:BG;font:16px/1.5 -apple-system,'Segoe UI',Helvetica,Arial,sans-serif;color:FG}}
.box{{width:838px;margin:24px auto;padding:24px 32px;border:1px solid BD;border-radius:6px}}
img{{max-width:100%;box-sizing:content-box}} a{{color:#0969da}} p{{margin:0 0 16px}} sub{{font-size:12px;color:#59636e}}
</style><div class="box">{column}{body}</div>"""
open('../profile/_preview_light.html', 'w', encoding='utf-8').write(page.replace('BG', '#fff').replace('FG', '#1f2328').replace('BD', '#d1d9e0'))
open('../profile/_preview_dark.html', 'w', encoding='utf-8').write(page.replace('BG', '#0d1117').replace('FG', '#f0f6fc').replace('BD', '#3d444d').replace('#0969da', '#4493f8'))
print('README bytes', len(readme))
