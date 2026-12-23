# Builds ../profile/README.md (and local preview pages) from data/rows2.json
import json, html, re, sys

ASSETS = sys.argv[1] if len(sys.argv) > 1 else 'assets'
rows = {r['id']: r for r in json.load(open('data/rows2.json', encoding='utf-8'))['rows']}
SITE = 'https://abdelrahmanshaaban.com'
LINKEDIN = 'https://www.linkedin.com/in/abdelrahman-shaaban1'
INSTA = 'https://www.instagram.com/shaaban__ai/'
GH = 'https://github.com/amrbody71-commits'
NAMES = {'LSE EVENTS': 'LSE Events', 'LUMA LONDON': 'Luma London', 'OMR': 'OMR', 'DUAT': 'DUAT', '@SHAABAN__AI': '@shaaban__ai', 'HAAVN': 'HAAVN'}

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
    img('haavn.webp', '100%', "HAAVN. Growth and AI. London, since September 2026. Two ex-Googlers left to start an AI consultancy. They taught me all I know about AI. Now I work with them in Growth and AI, alongside my master's.", 'https://haavn.ai'),
    img('strip-hackathons.webp', '100%', 'Hackathons.'),
    img('winner.webp', '100%', f"Winner. {win['title']}. {win['meta']} {' '.join(win['paras'])} {win['cap']}", win['href']),
    img('pamoja.webp', '100%', f"Pamoja. {rows['pamoja']['title']}. {rows['pamoja']['meta']} {' '.join(rows['pamoja']['paras'])}", rows['pamoja']['href']),
    img('wellness-crew.webp', '100%', 'Wellness Crew. Sleep, food and training advice sits in different apps. We put four AI coaches in one chat: Bruce, Andy, Lori and Dave. I built the 3D characters. Encode Club Wellness Hackathon, London, 5 Dec 2026.', 'https://wellness-crew.vercel.app'),
    img('strip-tools.webp', '100%', 'Tools.'),
    wall('tools'), wall('tools2'),
    img('strip-worlds.webp', '100%', 'Worlds.'),
    img('duat.webp', '100%', f"DUAT. {rows['duat']['title']}. {rows['duat']['meta']} {' '.join(rows['duat']['paras'])}", rows['duat']['href']),
    wall('worlds'),
    img('strip-other.webp', '100%', 'Other.'),
    wall('other'),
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
Every picture above is a link. The short version:

**HAAVN**
- Growth and AI at [HAAVN](https://haavn.ai), an AI consultancy started by two ex-Googlers, alongside my master's

**Hackathons**
- My team won the [AWS National MedTech Hackathon 2026]({win['href']}) with a tool I built
- [Pamoja]({R}pamoja) - patient records were on paper, so we built an app. Build Circuit, London
- [Wellness Crew](https://wellness-crew.vercel.app) - four AI coaches in one chat. Encode Club Wellness Hackathon
- Also built at the Fintech Hackathon and the Encode Club Consumer AI Hackathon

**Tools**
- [LSE Events]({R}lse-events) - 19 LSE calendars on one page, used by 100+ students
- [Luma London](https://london-events-d8d4d4.vercel.app) - one page for the week's London tech events
- [Society Watch](https://lse-society-watch.vercel.app) - 104 LSE societies on one page
- [Reminder Plane]({R}airplane-notifier) - a plane tows my next meeting's name across every screen
- [Jumu'ah Manchester](https://manchester-jumuah.vercel.app), [Style.]({R}style), [Receipt Roll]({R}receipt-roll)

**Worlds**
- [DUAT]({R}duat) - my first website, the sun's night journey through the Egyptian underworld
- [Spring Bloom]({R}spring-bloom) - a published children's book as a 3D pop-up
- [Our Beautiful Planet]({R}our-beautiful-planet) - 284 live webcams on one globe
- [Casing]({R}casing), [OMR]({R}omr), [Empty Skies]({R}empty-skies)

**Other**
- Showed my projects at Claude Community London
- Claude Coach - a weekly AI meetup I founded in September 2026
- [@shaaban__ai]({INSTA}) - I film what I build and share the prompts

**What I build with**
- **AI products** - Claude, DSPy, structured outputs, speech and vision
- **Web apps** - TypeScript, Next.js, React, FastAPI
- **Data** - Python pipelines, SQL (Postgres, SQLite), Supabase, Redis
- **Desktop** - Python, PyQt6, pytest
- **Automation** - agents, command-line tools and scheduled routines in Python and Go
- **Real-time 3D** - three.js, WebGL2, GLSL, MediaPipe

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
    elif l.startswith('- '): out.append(f'<li>{l[2:]}</li>')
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
