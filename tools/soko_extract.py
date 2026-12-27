#!/usr/bin/env python3
"""Extract the eight Sokoban solutions from brief/chapters/18-sokoban.md into
compact JSON for the pager widget (brief/interactive/sokoban.html).

usage: python3 tools/soko_extract.py            # print a summary
       python3 tools/soko_extract.py --build    # also rewrite brief/interactive/sokoban.html
                                                # from tools/sokoban_template.html

Per level: id (heading anchor), title, w, h, boards, steps, notes.
 boards: list of {after: k, rows: [...]}; after=0 is the opening map, after=k
         is the board the text prints after step k. The first line of a map
         (column tens) and the second (column units) are kept as 'head'.
 steps:  list of step strings (continuation lines joined).
 notes:  list of {after: k, text} for prose paragraphs between steps
         ("One boulder (A) remains." etc), other than the "map now looks" cue.
"""
import re, json, sys, os
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
SRC = os.path.join(ROOT, 'brief/chapters/18-sokoban.md')

def extract(text=None):
    text = text if text is not None else open(SRC).read()
    text = re.sub(r'<!--.*?-->', '', text, flags=re.S)
    parts = re.split(r'^#### (Level \d, Version [AB]) \{[^}]*data-width=(\d+) data-height=(\d+)[^}]*\}\s*$', text, flags=re.M)
    levels = []
    for i in range(1, len(parts), 4):
        title, w, h, body = parts[i], int(parts[i+1]), int(parts[i+2]), parts[i+3]
        # body ends where the next heading would be; the last one runs to EOF
        steps, boards, notes = [], [], []
        lines = body.split('\n')
        j = 0
        while j < len(lines):
            ln = lines[j]
            if ln.startswith('```'):
                j += 1; rows = []
                while not lines[j].startswith('```'):
                    rows.append(lines[j].rstrip()); j += 1
                head = rows[:2]
                boards.append({'after': len(steps), 'head': head, 'rows': rows[2:]})
            elif re.match(r'^\d+\. ', ln):
                s = re.sub(r'^\d+\. ', '', ln)
                while j + 1 < len(lines) and re.match(r'^\s+\S', lines[j+1]):
                    j += 1; s += ' ' + lines[j].strip()
                steps.append(s)
            elif ln.strip() and ln.strip() != '---' and not ln.startswith('The map now looks'):
                p = ln.strip()
                while j + 1 < len(lines) and lines[j+1].strip() and not lines[j+1].startswith(('```', '1')):
                    j += 1; p += ' ' + lines[j].strip()
                notes.append({'after': len(steps), 'text': p})
            j += 1
        levels.append({'id': re.sub(r'[^a-z0-9]+', '-', title.lower()).strip('-'),
                       'title': title, 'w': w, 'h': h,
                       'boards': boards, 'steps': steps, 'notes': notes})
    return levels

TEMPLATE = os.path.join(ROOT, 'tools/sokoban_template.html')
OUT = os.path.join(ROOT, 'brief/interactive/sokoban.html')

def build(levels):
    data = json.dumps(levels, ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c')
    html = open(TEMPLATE).read().replace('__SOKO_DATA__', data)
    open(OUT, 'w').write(html)
    print('wrote', OUT, len(html), 'bytes')

if __name__ == '__main__':
    lv = extract()
    if '--build' in sys.argv:
        build(lv)
    for L in lv:
        print(L['id'], L['w'], L['h'], 'boards@', [b['after'] for b in L['boards']],
              'steps', len(L['steps']), 'notes', [(n['after'], n['text'][:40]) for n in L['notes']])
