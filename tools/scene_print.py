"""Print only the parts of the recordings that explain a decision.
Coordinates count from the terminal's top left, starting at zero.
Guard excerpts against silent changes if the recordings are recut.
"""
from html import escape, unescape
import re

from scene_pack import frames_of


def illustration(name, recording):
    frames = frames_of(recording)

    def rows(i):
        return unescape(re.sub('<[^>]+>', '', frames[i])).split('\n')

    def panel(i, label, box, marks, *, diagram=None):
        x, y, width, height = box
        screen = rows(i)
        if diagram:
            for (col, row), (old, new) in diagram.items():
                if screen[row][col] != old:
                    raise ValueError(f'{name} frame {i}: expected {old} at {col},{row}')
                screen[row] = screen[row][:col] + new + screen[row][col+1:]
        lines = []
        for col, row, char in marks:
            if screen[row][col] != char:
                raise ValueError(f'{name} frame {i}: expected {char} at {col},{row}')
        for j in range(y, y + height):
            line = ''
            for k in range(x, x + width):
                c = screen[j][k]
                glyph = escape(c)
                if (k, j, c) in marks:
                    tag = 'mark' if c == '<' else 'b'
                    glyph = f'<{tag}>{glyph}</{tag}>'
                line += glyph
            lines.append(line.rstrip() or '&#160;')
        return '<div><strong>' + escape(label) + '</strong><pre>' + '\n'.join(lines) + '</pre></div>'

    def maps(body, caption):
        return (f'<figure class="tty-print tty-{name}"><div class="tty-row">{body}</div>'
                f'<figcaption>{caption}</figcaption></figure>')

    def messages(*excerpts):
        lines = []
        for i, msg in excerpts:
            if msg not in rows(i)[0]:
                raise ValueError(f'{name} frame {i}: expected {msg}')
            lines.append(escape(msg))
        return '<div class="tty-print tty-log">' + '<br>'.join(lines) + '</div>'

    if name == 'travel':
        if rows(4)[0].strip() != 'staircase up' or 'Where do you want to travel to?' not in rows(0)[0]:
            raise ValueError('Travel prompt or destination changed')
        if not re.search(r'<span class="cur"[^>]*>&lt;</span>', frames[4]):
            raise ValueError('Travel cursor must be on the up staircase')
        return maps(panel(4, 'staircase up', (1, 2, 33, 19), [(22, 7, '@'), (6, 19, '<')]) +
                    '<div class="tty-keys"><strong>Travel</strong>'
                    '<p>Type <code>_</code> for “Where do you want to travel to?” Then press <code>&lt;</code> for the upstairs.</p>'
                    '<p>Check the top line for “staircase up.” Press period (<code>.</code>) to walk there, then <code>&lt;</code> to climb.</p>'
                    '<strong>Farlook</strong><p>Try <code>;</code> then <code>&lt;</code> to inspect the same square. '
                    'Read the top line and press <code>Esc</code>. You haven’t spent a turn.</p></div>',
                    'After <code>_</code> and <code>&lt;</code>, the cursor is on the boxed staircase. You’re still at <code>@</code>.')
    if name == 'pet-wait':
        box = (59, 4, 16, 5)
        # The recording skips the last steps. In the print diagram show
        # the approach one square earlier so the hero doesn't hide the stairs.
        return maps(panel(19, 'Approach the stairs', box,
                          [(68, 6, '@'), (69, 6, '>'), (64, 6, 'd')],
                          diagram={(68, 6): ('·', '@'), (69, 6): ('@', '>')}) +
                    panel(23, 'Ready to descend', box, [(69, 6, '@'), (69, 7, 'd')]),
                    'Step onto the stairs (<code>&gt;</code>) and wait. When the dog (<code>d</code>) is beside you, press <code>&gt;</code> to go down.')
    if name == 'vault-closet':
        box = (2, 3, 10, 6)
        return maps(panel(2, 'Read', box, [(8, 5, '@')]) +
                    panel(4, 'Search', box, [(8, 4, '+')]) +
                    panel(24, 'Search again', box, [(8, 3, '^')]),
                    '“ad ae?ar ?m” is enough of a clue. Search by the wall, open the hidden door (<code>+</code>), '
                    'then search from the doorway for the trap (<code>^</code>).')
    if name == 'marker-write':
        box = (1, 7, 20, 10)
        return maps(panel(22, 'Before reading', box, [(2, 12, '@')]) +
                    panel(31, 'After magic mapping', box, [(2, 12, '@'), (15, 14, '>')]),
                    'The scroll reveals the downstairs (<code>&gt;</code>) while you’re still at <code>@</code>.')
    if name == 'pet-buc':
        return messages((20, 'Your little dog steps reluctantly onto a chain mail.'),
                        (34, 'The little dog picks up a crystal helmet.'))
    if name == 'elbereth':
        return messages((1, 'You read: "?lberctn".'),
                        (4, 'Do you want to add to the current engraving? [ynq] (y)'),
                        (15, 'What do you want to write in the dust here? Elbereth'),
                        (17, 'The kobold turns to flee.')).replace('(y)', '(y) <b>n</b>')
    if name == 'altar-conversion':
        return messages((13, 'Your sacrifice is consumed in a flash of light!'),
                        (16, 'You feel the power of Tyr increase.  The altar glows white.'))
    if name == 'holy-water-altar':
        return messages((0, 'H - 9 uncursed clear potions {buy 8}.'),
                        (13, 'You begin praying to Tyr.'),
                        (20, 'The potions on the altar glow light blue for a moment.'),
                        (23, 'H - 9 blessed clear potions {buy 8}.'))
    # Travel through a shop, pursuit and combat need motion. The other
    # outcomes are already given in the adjoining prose.
    if name in {'pet-steal', 'pet-theft', 'credit-cloning', 'thief-recovery',
                'excalibur', 'polypile', 'takauji', 'medusa-blindfold', 'astral-altars'}:
        return ''
    raise ValueError(f'Choose a print treatment for {name}')
