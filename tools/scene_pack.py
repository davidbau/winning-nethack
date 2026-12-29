#!/usr/bin/env python3
"""Pack an animated scene's frames compactly for the book page.

The scene source (brief/scenes/<id>.html) holds one full <pre class="frame"> per frame.  The page gets the first
frame in full (the no-script view), the print frames in full (class "paper"), and one JSON script with every frame:
the rows that changed since the previous frame, spans written as one private-use character per distinct style.
template.html decodes it (nhDecode); decode() below is the same algorithm, used by the check.
"""
import html, json, re

CLOSE = '\uf8ff'
FRAME = re.compile(r'<pre class="frame[^"]*">(.*?)</pre>', re.S)
OPEN = re.compile(r'<span[^>]*>')


def frames_of(h):
    return [m[1] for m in FRAME.finditer(h)]


def pack(h):
    """h: padded, paper-marked scene html (as in brief_assemble.clip).  Returns the compact scene html."""
    allf = frames_of(h)
    assert not any('\ue000' <= c <= '\uf8ff' for f in allf for c in f), 'private-use character in a frame'
    table, styles = {}, []
    def tok(m):
        s = m[0]
        if s not in table:
            table[s] = len(styles); styles.append(s)
        return chr(0xe000 + table[s])
    prev, recs = [], []
    for f in allf:
        rows = OPEN.sub(tok, f).replace('</span>', CLOSE).split('\n')
        recs.append([len(rows), [[i, r] for i, r in enumerate(rows) if i >= len(prev) or prev[i] != r]])
        prev = rows
    assert len(styles) < 0x1800
    data = json.dumps({'s': styles, 'f': recs}, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    paper = [m[0] for m in re.finditer(r'<pre class="frame paper">.*?</pre>', h, re.S)]
    first = f'<pre class="frame">{allf[0]}</pre>'
    head = FRAME.search(h)
    root = h[:head.start()]
    tail = h[h.rfind('</pre>') + 6:]
    return root + first + ''.join(paper) + f'<script type="application/json" class="nhd">{data}</script>' + tail


def decode(h):
    """The frames (inner html of each <pre>) from a packed scene, as nhDecode in template.html builds them."""
    m = re.search(r'<script type="application/json" class="nhd">(.*?)</script>', h, re.S)
    d = json.loads(m[1].replace('<\\/', '</'))
    rows, out = [], []
    for n, edits in d['f']:
        del rows[n:]
        rows.extend([''] * (n - len(rows)))
        for i, r in edits:
            rows[i] = r
        s = '\n'.join(rows)
        s = re.sub('[\ue000-\uf8fe]', lambda c: d['s'][ord(c[0]) - 0xe000], s).replace(CLOSE, '</span>')
        out.append(s)
    return out
