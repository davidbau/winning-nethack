"""Print index.html to an A5 PDF with headless Chrome: build/winning-nethack.pdf.

Two passes: the first finds the page of every part and chapter, the second prints the contents
page with those numbers. Needs Google Chrome and poppler (pdftotext). Run from the briefing root after build.sh.
"""
import os, re, subprocess, sys, json, tempfile
CHROME = os.environ.get('CHROME', '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome')
OUT = 'winning-nethack.pdf'

def render(html, pdf):
    subprocess.run(['perl', '-e', 'alarm 400; exec @ARGV', CHROME, '--headless=new', '--disable-gpu', '--no-pdf-header-footer',
                    '--generate-pdf-document-outline', '--virtual-time-budget=40000', f'--print-to-pdf={pdf}', 'file://' + os.path.abspath(html)],
                   stderr=subprocess.DEVNULL, check=True)

src = open('index.html').read()
heads = []   # (section id, heading text, is part)
for m in re.finditer(r'<section id="([^"]+)" class="level([12])"[^>]*>\s*<h[12][^>]*>(.*?)</h[12]>', src, re.S):
    sid, lvl, txt = m.group(1), m.group(2), re.sub(r'<[^>]+>', '', m.group(3)).strip()
    if sid == 'part-intro': continue
    heads.append((sid, txt, lvl == '1'))

tmp = tempfile.mkdtemp()
def build(pages, pdf):
    h = '.print-page.html'
    open(h, 'w').write(src.replace('</head>', '<script>window.PRINT_PAGES=' + json.dumps(pages) + '</script></head>', 1))
    # relative assets: the file is self-contained (inline css, svg and scripts)
    render(h, pdf)

pdf1 = tmp + '/p1.pdf'
build({s: '000' for s, _, _ in heads}, pdf1)
npages = int(re.search(r'Pages:\s+(\d+)', subprocess.run(['pdfinfo', pdf1], capture_output=True, text=True).stdout).group(1))
texts = [subprocess.run(['pdftotext', '-f', str(i), '-l', str(i), '-layout', pdf1, '-'], capture_output=True, text=True).stdout for i in range(1, npages + 1)]
pages, cur = {}, 3   # skip the title page and the contents page
norm = lambda t: re.sub(r'\s+', ' ', t).strip().lower()
for sid, txt, part in heads:
    for i in range(cur, npages + 1):
        lines = [norm(l) for l in texts[i - 1].split('\n') if l.strip()]
        if norm(txt) in (lines if sid == 'timeline' else lines[:6]):
            pages[sid] = i; cur = i; break
    else:
        print('page not found for', txt, file=sys.stderr)
build(pages, OUT)
os.remove('.print-page.html')
print(OUT, 'pages:', npages, 'headings located:', len(pages), 'of', len(heads))
