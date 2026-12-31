"""Check the published single-page book and its chart snapshot after assembly."""
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
import json
from urllib.parse import unquote

from field_charts import CONFIG, DATA, FIGURES, check_data
from scene_dec import dec_frame
from scene_pack import decode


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
check_data()
print(f'{len(links.targets)} fragment targets, {len(FIGURES)} figures, chart data OK')

# Keep native corners, including ones with a hidden neighbour. Infer missing
# corners in ASCII recordings before cropping a map for the printed edition.
native = 'Message\n┌──\n  @\nStatus\nStatus'
assert dec_frame(native) == native
ascii_room = 'Message\n-@--\n|..|\n----\nStatus\nStatus'
assert dec_frame(ascii_room) == 'Message\n┌@─┐\n│..│\n└──┘\nStatus\nStatus'
step = 'Message\n  ---\n---  \nStatus\nStatus'
assert dec_frame(step) == 'Message\n  ┌──\n──┘  \nStatus\nStatus'
for clip in Path('brief/scenes').glob('*.html'):
    frames = decode(page.split(f'id="scene-{clip.stem}"', 1)[1])
    assert all(dec_frame(f) == f for f in frames), clip
