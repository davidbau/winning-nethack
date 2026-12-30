"""Check the published single-page book and its chart snapshot after assembly."""
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
import json
from urllib.parse import unquote

from field_charts import CONFIG, DATA, FIGURES


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = Counter()
        self.targets = set()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if 'id' in attrs:
            self.ids[attrs['id']] += 1
        href = attrs.get('href', '')
        if href.startswith('#') and len(href) > 1:
            self.targets.add(unquote(href[1:]))


page = Path('index.html').read_text()
links = Links()
links.feed(page)
duplicates = [key for key, n in links.ids.items() if n > 1]
assert not duplicates, duplicates
missing = links.targets - links.ids.keys()
assert not missing, missing
assert '{{field:' not in page
embedded = page.split('<script id="field-data" type="application/json">')[1].split('</script>')[0]
assert json.loads(embedded) == dict(config=CONFIG, data=DATA)
for key in FIGURES:
    assert links.ids['wn-' + key] == 1
    for name in CONFIG[key]['views']:
        assert DATA[name], name
for view in ('1–5000', '5001–20000', 'after 20000'):
    assert DATA[view]
assert sum(n for _, n, _ in DATA['pair']) == DATA['offhand'][0][1] == 107
assert sum(n for _, n, _ in DATA['offhand']) == 147
for label, n, total in DATA['health'] + DATA['pair'] + DATA['offhand']:
    assert 0 <= n <= total and total > 0, label
for row in DATA['dip'] + DATA['labels']:
    assert 1 <= row[5] <= row[4] <= row[6] <= row[8] and (row[7] is None or row[7] <= row[1])
for row in DATA['armor']:
    if row[9] is not None:
        assert row[10] <= row[9] <= row[2]
assert max(DATA['marker'], key=lambda r: r[1])[0] == 'enchant armor'
assert max(DATA['marker'], key=lambda r: r[2])[0] == 'charging'
print(f'{len(links.targets)} fragment targets, {len(FIGURES)} figures, chart data OK')
