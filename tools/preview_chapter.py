#!/usr/bin/env python3
"""Preview one chapter without touching the shared build: python3 tools/preview_chapter.py brief/chapters/NAME.md OUT.html
Applies the same {{figure}}, {{html}}, {{scene}} macros as brief_assemble.py and runs pandoc with the book template."""
import re, subprocess, sys, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
src, out = sys.argv[1], sys.argv[2]
text = open(src).read()
text = re.sub(r'\{\{html:([\w-]+)\}\}', lambda m: '```{=html}\n' + open(f'brief/interactive/{m.group(1)}.html').read().strip() + '\n```', text)
text = re.sub(r'\{\{figure:([\w-]+)\}\}', lambda m: '```{=html}\n' + open(f'brief/figures/{m.group(1)}.svg').read().strip() + '\n```', text)
tmp = out + '.md'
open(tmp, 'w').write(text)
css = out + '.css.html'
open(css, 'w').write('<style>' + open('brief/scenes.css').read() + '</style>')
subprocess.check_call(['pandoc', tmp, '--from=markdown', '--to=html5', '--template=template.html', '--section-divs', '--syntax-highlighting=none', '--include-in-header=' + css, '--output=' + out])
os.remove(tmp); os.remove(css)
print('wrote', out)
