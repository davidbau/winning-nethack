"""Join brief/chapters/*.md into brief/brief.md, inlining {{figure:name}} as raw SVG (reads from brief/figures)."""
import glob, html, json, os, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import field_charts
parts = [open(p).read() for p in sorted(glob.glob('brief/chapters/*.md'))]
text = '\n\n'.join(p.strip('\n') for p in parts) + '\n'
def fig(m):
    svg = open(f'brief/figures/{m.group(1)}.svg').read().strip()
    return '```{=html}\n' + svg + '\n```'
# Select the telling moment(s) from the recording, independent of the
# animation playhead. Check the text too, so recutting a clip cannot
# silently substitute the wrong move. Indices are zero-based.
paper = {
    'medusa-blindfold': [(357, 'You are now wearing a blindfold'), (451, 'You kill Medusa!')],
    'thief-recovery': [(10, 'stole a blessed spellbook'), (49, 'k - a blessed spellbook')],
    'travel': [(26, 'T:1110'), (38, 'T:1127')],
    'pet-wait': [(10, 'C note squeak'), (24, 'You descend the stairs')],
    'pet-buc': [(20, 'steps reluctantly onto a chain mail'), (42, 'g - a crystal helmet')],
    'pet-steal': [(7, 'The kitten picks up a scroll'), (28, 'A - a scroll labeled HAPAX')],
    'elbereth': [(15, 'here? Elbereth'), (17, 'The kobold turns to flee.')],
    'pet-theft': [(12, 'The kitten picks up'), (27, 'A - a scroll labeled')],
    'credit-cloning': [(97, 'established 730 zorkmids credit'), (134, 'cat drops a bag')],
    'excalibur': [(6, 'long sword into the fountain?'), (8, 'a hand reaches up')],
    'vault-closet': [(2, 'You read: "ad ae'), (51, 'You materialize'), (119, 'The corridor disappears')],
    'altar-conversion': [(14, 'Your sacrifice is consumed'), (18, 'The altar glows white.')],
    'holy-water-altar': [(4, '9 uncursed clear potions'), (21, 'glow light blue')],
    'marker-write': [(22, 'write? magic mapping'), (31, 'A map coalesces')],
    'polypile': [(34, 'wand called polymorph'), (39, 'shuddering vibrations')],
    'astral-altars': [(2, 'high altar to Anu (lawful)'), (14, 'high altar to Ishtar (neutral)')],
    'takauji': [(11, 'Ashikaga Takauji picks up'), (17, 'You kill Ashikaga Takauji!')],
}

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

def clip(name, print_clip=True):
    h = pad_frames(open(f'brief/scenes/{name}.html').read().strip())
    h = re.sub(r'<div class="ctl">.*?</div>', '', h, flags=re.S)
    h = re.sub(r'<script>.*?</script>', '', h, flags=re.S)
    if not print_clip:
        return pack_scene(name, h)
    frames = list(re.finditer(r'<pre class="frame[^"]*">.*?</pre>', h, re.S))
    for index, evidence in reversed(paper[name]):
        frame = frames[index]
        if evidence not in html.unescape(re.sub('<[^>]+>', '', frame[0])):
            raise ValueError(f'{name} frame {index} no longer shows {evidence}')
        h = h[:frame.start()] + frame[0].replace('class="frame', 'class="frame paper', 1) + h[frame.end():]
    return pack_scene(name, h)

def scene(m):
    return '```{=html}\n' + clip(m[1]) + '\n```'

def scenegroup(m):
    names = m[1].split(',')
    # A tabbed illustration gets one paper example, matching the adjacent prose.
    if sum(n in paper for n in names) != 1:
        raise ValueError(f'Choose one print example for {names}')
    inner = ''.join(clip(n, n in paper) for n in names)
    return '```{=html}\n<div class="scenegroup">' + inner + '</div>\n```'
text = re.sub(r'\{\{field:([\w-]+)\}\}', lambda m: '```{=html}\n' + field_charts.FIGURES[m[1]] + '\n```', text)
text += '\n\n```{=html}\n' + field_charts.assets() + '\n```\n'
text = re.sub(r'\{\{html:([\w-]+)\}\}', lambda m: '```{=html}\n' + open(f'brief/interactive/{m.group(1)}.html').read().strip() + '\n```', text)
text = re.sub(r'\{\{scenegroup:([\w,-]+)\}\}', scenegroup, text)
text = re.sub(r'\{\{scene:([\w-]+)\}\}', scene, text)
text = re.sub(r'\{\{figure:([\w-]+)\}\}', fig, text)
open('brief/brief.md', 'w').write(text)
vis = re.sub(r'<!--.*?-->', '', text, flags=re.S); vis = re.sub(r'```\{=html\}.*?```', '', vis, flags=re.S)
print(f'brief/brief.md: {len(text.split()):,} words incl. comments and svg; visible prose about {len(vis.split()):,}')

if DUMP is not None:
    json.dump(DUMP, open(os.environ['SCENE_PACK_DUMP'], 'w'))
