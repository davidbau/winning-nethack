"""Join front.md and chapters/*.md into briefing.md, inlining {{figure:name}} as raw SVG."""
import glob, re
parts = [open('front.md').read()] + [open(p).read() for p in sorted(glob.glob('chapters/*.md'))]
text = '\n\n'.join(p.strip('\n') for p in parts) + '\n'
def fig(m):
    svg = open(f'figures/{m.group(1)}.svg').read().strip()
    return '```{=html}\n' + svg + '\n```'
text = re.sub(r'\{\{figure:([\w-]+)\}\}', fig, text)
open('briefing.md', 'w').write(text)
print(f'briefing.md: {len(text.split()):,} words')
