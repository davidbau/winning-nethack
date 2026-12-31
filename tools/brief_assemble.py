"""Join brief/chapters/*.md into brief/brief.md, inlining {{figure:name}} as raw SVG (reads from brief/figures)."""
import glob, html, json, os, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import field_charts
from scene_print import illustration

parts = [open(p).read() for p in sorted(glob.glob('brief/chapters/*.md'))]
text = '\n\n'.join(p.strip('\n') for p in parts) + '\n'
def fig(m):
    svg = open(f'brief/figures/{m.group(1)}.svg').read().strip()
    return '```{=html}\n' + svg + '\n```'
def pad_frames(h):
    """Pad every line of every frame in one scene to the widest line in that scene,
    so the animation keeps one width, never under the 80 columns of a terminal."""
    pat = re.compile(r'(<pre class="frame[^"]*">)(.*?)(</pre>)', re.S)
    def width(line):
        return len(html.unescape(re.sub(r'<[^>]+>', '', line)))
    wide = max(80, max((width(l) for m in pat.finditer(h) for l in m[2].split('\n')), default=0))
    def fix(m):
        lines = [l + ' ' * (wide - width(l)) for l in m[2].split('\n')]
        return m[1] + '\n'.join(lines) + m[3]
    return pat.sub(fix, h)

DUMP = {} if os.environ.get('SCENE_PACK_DUMP') else None

def pack_scene(name, h):
    if 'data-delays' not in h:
        return h
    import scene_pack
    if DUMP is not None:
        DUMP[name] = scene_pack.frames_of(h)
    return scene_pack.pack(h)

def clip(name):
    h = pad_frames(open(f'brief/scenes/{name}.html').read().strip())
    h = re.sub(r'<div class="ctl">.*?</div>', '', h, flags=re.S)
    h = re.sub(r'<script>.*?</script>', '', h, flags=re.S)
    return pack_scene(name, h) + illustration(name, h)

def scene(m):
    return '```{=html}\n' + clip(m[1]) + '\n```'

def scenegroup(m):
    names = m[1].split(',')
    inner = ''.join(clip(n) for n in names)
    return '```{=html}\n<div class="scenegroup">' + inner + '</div>\n```'
text = re.sub(r'\{\{field:([\w-]+)\}\}', lambda m: '```{=html}\n' + field_charts.FIGURES[m[1]] + '\n```', text)
text += '\n\n```{=html}\n' + field_charts.assets() + '\n```\n'
def widget(m):
    content = Path(f'brief/interactive/{m[1]}.html').read_text().strip()
    if m[1] == 'ludios-map':
        # Other glyphs (including dragons) share the ANSI trap colors.
        content = re.sub(r'<span (style="[^"]*")>\^</span>', r'<span class="trap" \1>^</span>', content)
    return '```{=html}\n' + content + '\n```'

text = re.sub(r'\{\{html:([\w-]+)\}\}', widget, text)
text = re.sub(r'\{\{scenegroup:([\w,-]+)\}\}', scenegroup, text)
text = re.sub(r'\{\{scene:([\w-]+)\}\}', scene, text)
text = re.sub(r'\{\{figure:([\w-]+)\}\}', fig, text)
open('brief/brief.md', 'w').write(text)
vis = re.sub(r'<!--.*?-->', '', text, flags=re.S); vis = re.sub(r'```\{=html\}.*?```', '', vis, flags=re.S)
print(f'brief/brief.md: {len(text.split()):,} words incl. comments and svg; visible prose about {len(vis.split()):,}')

if DUMP is not None:
    json.dump(DUMP, open(os.environ['SCENE_PACK_DUMP'], 'w'))
