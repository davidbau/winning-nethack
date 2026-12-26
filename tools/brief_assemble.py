"""Join brief/chapters/*.md into brief/brief.md, inlining {{figure:name}} as raw SVG (reads from brief/figures)."""
import glob, re
parts = [open(p).read() for p in sorted(glob.glob('brief/chapters/*.md'))]
text = '\n\n'.join(p.strip('\n') for p in parts) + '\n'
def fig(m):
    svg = open(f'brief/figures/{m.group(1)}.svg').read().strip()
    return '```{=html}\n' + svg + '\n```'
def scene(m):
    h = open(f'brief/scenes/{m.group(1)}.html').read().strip()
    h = re.sub(r'<div class="ctl">.*?</div>', '', h, flags=re.S)   # the page script supplies playback
    h = re.sub(r'<script>.*?</script>', '', h, flags=re.S)
    return '```{=html}\n' + h + '\n```'
def scenegroup(m):
    inner = ''.join(open(f'brief/scenes/{n}.html').read().strip() for n in m.group(1).split(','))
    inner = re.sub(r'<div class="ctl">.*?</div>', '', inner, flags=re.S)
    inner = re.sub(r'<script>.*?</script>', '', inner, flags=re.S)
    return '```{=html}\n<div class="scenegroup">' + inner + '</div>\n```'
text = re.sub(r'\{\{html:([\w-]+)\}\}', lambda m: '```{=html}\n' + open(f'brief/interactive/{m.group(1)}.html').read().strip() + '\n```', text)
text = re.sub(r'\{\{scenegroup:([\w,-]+)\}\}', scenegroup, text)
text = re.sub(r'\{\{scene:([\w-]+)\}\}', scene, text)
text = re.sub(r'\{\{figure:([\w-]+)\}\}', fig, text)
open('brief/brief.md', 'w').write(text)
vis = re.sub(r'<!--.*?-->', '', text, flags=re.S); vis = re.sub(r'```\{=html\}.*?```', '', vis, flags=re.S)
print(f'brief/brief.md: {len(text.split()):,} words incl. comments and svg; visible prose about {len(vis.split()):,}')
