"""Print the built book twice in Chrome to fill in the A5 contents page."""
import html
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'winning-nethack.pdf'
HEADING = re.compile(
    r'<section id="([^"]+)" class="level[12]"[^>]*>\s*<h[12][^>]*>(.*?)</h[12]>', re.S
)


def chrome():
    for name in (os.environ.get('CHROME'), 'google-chrome', 'chromium', 'chromium-browser',
                 '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'):
        if name and shutil.which(name):
            return name
    raise SystemExit('Set CHROME to the path of a Chrome or Chromium executable.')


def render(source, numbers, output, profile):
    script = '<script>window.PRINT_PAGES=' + json.dumps(numbers) + '</script>'
    # Place the temporary page beside index.html so relative assets still resolve.
    with tempfile.NamedTemporaryFile('w', dir=ROOT, suffix='.html', prefix='.print-',
                                     encoding='utf-8') as page:
        page.write(source.replace('</head>', script + '</head>', 1))
        page.flush()
        subprocess.run([
            chrome(), '--headless=new', '--disable-gpu', '--no-pdf-header-footer',
            '--generate-pdf-document-outline', '--virtual-time-budget=40000',
            f'--user-data-dir={profile}', f'--print-to-pdf={output}', Path(page.name).as_uri(),
        ], check=True, timeout=400, stderr=subprocess.PIPE)


def normalize(text):
    return ' '.join(text.split()).lower()


def locate(pdf, headings):
    text = subprocess.check_output(['pdftotext', '-layout', pdf, '-'], encoding='utf-8')
    pages = [[normalize(line) for line in page.splitlines() if line.strip()]
             for page in text.rstrip('\f').split('\f')]
    numbers = {}
    start = 2  # Title and contents
    for section, title in headings.items():
        for i in range(start, len(pages)):
            lines = pages[i] if section == 'timeline' else pages[i][:6]
            if normalize(title) in lines:
                numbers[section] = i + 1
                start = i
                break
        else:
            raise SystemExit(f'Could not locate heading {title!r} in the PDF.')
    return numbers, len(pages)


def main():
    source = (ROOT / 'index.html').read_text(encoding='utf-8')
    headings = {key: html.unescape(re.sub('<[^>]+>', '', title)).strip()
                for key, title in HEADING.findall(source) if key != 'part-intro'}
    if not headings:
        raise SystemExit('No chapters found. Run bash build.sh first.')
    with tempfile.TemporaryDirectory() as tmp:
        draft = Path(tmp) / 'draft.pdf'
        final = Path(tmp) / OUT.name
        profile = Path(tmp) / 'chrome'
        render(source, dict.fromkeys(headings, '000'), draft, profile)
        numbers, count = locate(draft, headings)
        render(source, numbers, final, profile)
        if locate(final, headings) != (numbers, count):
            raise SystemExit('Pagination changed between passes. Check the contents page.')
        shutil.copyfile(final, OUT)
    print(f'{OUT.name}: {count} pages, {len(numbers)} headings verified')


if __name__ == '__main__':
    main()
