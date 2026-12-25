"""Chapter 5: what the 335 ascensions in the cohort did on the way down."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from svgkit import hbars
from cohort_util import load

C = load()
A = [r for r in C if r['death'] == 'ascended']
keys = [('entered_the_gnomish_mines', 'Entered the Mines'), ('entered_mine_town', 'Reached Minetown'), ('entered_sokoban', 'Entered Sokoban'),
        ('obtained_the_sokoban_prize', 'Took the Sokoban prize'), ('obtained_the_luckstone_from_the_mines', "Took the Mines' End luckstone")]
rows = [(lab, 100 * sum(k in r['ach'] for r in A) / len(A)) for k, lab in keys]
open('figures/ascenders-route.svg', 'w').write(hbars(rows, 'What ascenders did on the way down', f'share of the {len(A)} ascensions in the data',
    max_v=100, label_w=230, note='Compare the funnel: 76%, 36%, 19%, 6% and 7% of all games.', bar_h=18, gap=6))
