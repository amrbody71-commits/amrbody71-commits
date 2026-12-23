# Builds ../profile/README.md (and local preview pages) from data/rows2.json
import json, html, re, sys

ASSETS = sys.argv[1] if len(sys.argv) > 1 else 'assets'
rows = {r['id']: r for r in json.load(open('data/rows2.json', encoding='utf-8'))['rows']}
SITE = 'https://abdelrahmanshaaban.com'
LINKEDIN = 'https://www.linkedin.com/in/abdelrahman-shaaban1'
INSTA = 'https://www.instagram.com/shaaban__ai/'
GH = 'https://github.com/amrbody71-commits'
NAMES = {'LSE EVENTS': 'LSE Events', 'OMR': 'OMR', 'DUAT': 'DUAT', '@SHAABAN__AI': '@shaaban__ai', 'HAAVN': 'HAAVN'}

def nice(n):
    return NAMES.get(n, n.title().replace("'S", "'s").replace("'Ah", "'ah"))

def img(src, w, alt, href=None):
    t = f'<img src="{ASSETS}/{src}" width="{w}" align="top" alt="{html.escape(alt, quote=True)}">'
    return f'<a href="{href}">{t}</a>' if href else t

def wall(rid):
    items = rows[rid]['items']; w = {2: '50%', 3: '33.33%'}[len(items)]
    return ''.join(img(f'{rid}-{i}.webp', w, f"{nice(it['name'])}. {it['line']} {it['fact']}", it['href']) for i, it in enumerate(items))

win = rows['winner']
parts = [
    img('hero.webp', '100%', 'Abdelrahman Shaaban. My 3D avatar dances in front of bronze letters that spell ABDEL. I build AI tools to solve my own problems, then teach people how. Winner, AWS National MedTech Hackathon 2026. Growth and AI at HAAVN. MSc Management, LSE. BEng Mechanical Engineering, Manchester.', SITE),
    img('strip-hackathons.webp', '100%', 'Hackathons. Each one built in a day.'),
    img('winner.webp', '100%', f"Winner. {win['title']}. {win['meta']} {' '.join(win['paras'])} {win['cap']}", win['href']),
    wall('hack'),
    img('strip-tools.webp', '100%', 'Tools. Built for my own problems. Other people use them now.'),
    wall('tools'),
    img('strip-teaching.webp', '100%', 'Teaching. I show people how, in rooms and online.'),
    img('haavn.webp', '100%', "HAAVN. Growth and AI. London, since September 2026. Two ex-Googlers left to start an AI consultancy. They taught me all I know about AI. Now I work with them in Growth and AI, alongside my master's.", 'https://haavn.ai'),
    wall('teach'),
    img('strip-worlds.webp', '100%', 'Worlds. Real-time 3D in a browser tab.'),
    wall('worlds'),
    img('built-with.webp', '100%', 'What I build with. AI products: Claude, DSPy, structured outputs, speech and vision. Web apps: TypeScript, Next.js, React, FastAPI. Data: Python pipelines, SQL (Postgres, SQLite), Supabase, Redis. Desktop: Python, PyQt6, pytest. Automation: agents, command-line tools and scheduled routines in Python and Go. Real-time 3D: three.js, WebGL2, GLSL, MediaPipe. 16 projects live since August 2026, and more on the way.', GH + '?tab=repositories'),
    img('footer.webp', '100%', 'Connect. My avatar waves.', SITE),
    img('sign-0.webp', '25%', 'Signpost: website. abdelrahmanshaaban.com', SITE)
    + img('sign-1.webp', '25%', 'Signpost: Instagram. @shaaban__ai', INSTA)
    + img('sign-2.webp', '25%', 'Signpost: LinkedIn. abdelrahman-shaaban1', LINKEDIN)
    + img('sign-3.webp', '25%', 'Signpost: email. shaaban721@outlook.com', 'mailto:shaaban721@outlook.com'),
]
column = '<p>' + ''.join(parts) + '</p>'

def L(rid, ids=None):
    return [f"[{nice(it['name'])}]({it['href']})" for it in rows[rid]['items'] if ids is None or it['id'] in ids]

R = GH + '/'
text = f"""
Every picture above is a link. The same in text:

**Hackathons.** My team won the [AWS National MedTech Hackathon 2026]({win['href']}) in Manchester on 14 November, taking the Prevent track sponsored by Fujifilm Healthcare UK. I built the tool. I built [Pamoja]({R}pamoja) at Build Circuit on 28 November with Abdulrahman Khafagi, and [Wellness Crew](https://wellness-crew.vercel.app) at the Encode Club Wellness Hackathon on 5 December in a team. Since October I have also built at the Fintech Hackathon and the Encode Club Consumer AI Hackathon.

**Tools.** {', '.join(L('tools'))}, [London Events](https://london-events-d8d4d4.vercel.app), [Jumu'ah Manchester](https://manchester-jumuah.vercel.app), [Style.]({R}style), [Receipt Roll]({R}receipt-roll).

**Teaching.** I work in Growth and AI at [HAAVN](https://haavn.ai), an AI consultancy started by two ex-Googlers, alongside my master's. I run Claude Coach, a weekly AI meetup I founded in September 2026. I showed my projects at the first Claude Community London event, and I post short videos at [@shaaban__ai]({INSTA}).

**Worlds.** {', '.join(L('worlds'))}, [DUAT]({R}duat), [OMR]({R}omr), [Empty Skies]({R}empty-skies).

| What I build | With |
|---|---|
| AI products | Claude, DSPy, structured outputs, speech and vision |
| Web apps | TypeScript, Next.js, React, FastAPI |
| Data | Python pipelines, SQL (Postgres, SQLite), Supabase, Redis |
| Desktop | Python, PyQt6, pytest |
| Automation | Agents, command-line tools and scheduled routines in Python and Go |
| Real-time 3D | three.js, WebGL2, GLSL, MediaPipe |

<sub>The 3D on this page is my own avatar, rendered with three.js.</sub>
"""
readme = column + '\n' + text
assert '\u2014' not in readme and 'First Class' not in readme
open('../profile/README.md', 'w', encoding='utf-8', newline='\n').write(readme)

# local preview that mimics the GitHub README column
body = text
body = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', body)
body = re.sub(r'\[(.+?)\]\((.+?)\)', r'<a href="\2">\1</a>', body)
out = []
for l in body.split('\n'):
    if l.startswith('|'):
        if set(l) <= set('|- '): continue
        out.append('<tr>' + ''.join(f'<td>{c.strip()}</td>' for c in l.strip('|').split('|')) + '</tr>')
    elif l and not l.startswith('<'): out.append(f'<p>{l}</p>')
    else: out.append(l)
body = '\n'.join(out).replace('<tr>', '<table><tr>', 1)
body = re.sub(r'(</tr>)(?![\s\S]*</tr>)', r'\1</table>', body)
page = f"""<!doctype html><meta charset="utf-8"><style>
body{{margin:0;background:BG;font:16px/1.5 -apple-system,'Segoe UI',Helvetica,Arial,sans-serif;color:FG}}
.box{{width:WIDTHpx;margin:24px auto;padding:24px 32px;border:1px solid BD;border-radius:6px;box-sizing:content-box}}
img{{max-width:100%;box-sizing:content-box}} a{{color:#0969da}} p{{margin:0 0 16px}} sub{{font-size:12px;color:#59636e}}
table{{border-collapse:collapse;margin-bottom:16px}} td{{border:1px solid BD;padding:6px 13px}}
</style><div class="box">{column}{body}</div>"""
def w(name, bg, fg, bd, width):
    open(f'../profile/{name}', 'w', encoding='utf-8').write(page.replace('BG', bg).replace('FG', fg).replace('BD', bd).replace('WIDTH', str(width)))
w('_preview_light.html', '#fff', '#1f2328', '#d1d9e0', 846)
w('_preview_dark.html', '#0d1117', '#f0f6fc', '#3d444d', 846)
w('_preview_phone.html', '#fff', '#1f2328', '#d1d9e0', 343)
print('README bytes', len(readme))
