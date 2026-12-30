#!/usr/bin/env python3
"""Every dip into holy (or unholy) water, by what is dipped; plus drinking holy water.  Companion of holywater_scan.py.

Run on minisforum:   python3 holydip_scan.py OUT.json        (imports holywater_scan.py from the same directory)
then  python3 tools/holydip_analyze.py OUT.json data/holydip-summary.json data/holydip-summary.md   (any machine).

Cohort and de-duplication are holywater_scan.py's, unchanged: ascended + near-ascended games of 1,000+ turns, accounts over the
book caps left out, the rawN pieces of one game merged in time order, curses repaint of old lines dropped.

Message strings were checked against nethack-c/upstream/src/potion.c H2Opotion_dip (called from potion_dip when the potion
dipped into is water).  The dipped stack is one object, so the whole stack changes and one potion of the water is used up:
  blessed water, target cursed      "Your <stack> glow(s) amber."                     (uncursed; formatted without 'aura')
  blessed water, target not blessed "Your <stack> glow(s) with a light blue aura."    (blessed)
  cursed water, target blessed      "Your <stack> glow(s) brown."                     (unblessed)
  cursed water, target not cursed   "Your <stack> glow(s) with a black aura."         (cursed)
  blessed water, target already blessed, or cursed water on a cursed target: nothing is changed and dodip ends with
  "Interesting..." (the same text as plain water that harms nothing), so a dip with no change cannot be told apart.
  plain water: water_damage(force): "Your <stack> dilute(s)" / "fade(s)" / rusts ... (holywater_scan.py counts those).
A glow message counts as a dip only with the prompt "What do you want to dip <stack> into?" in the previous few sentences.
Drinking (peffect_water): blessed water for a non-chaotic hero "You feel full of awe." (cures sickness "You feel cured.  What a
relief!" and lycanthropy "You feel purified."); chaotic or undead heroes get "This burns like acid!" from blessed water (and
the same text from cursed water for a lawful hero), so that text is counted apart; "You feel full of dread." is cursed water.
"""
import os, re, sys, json, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import holywater_scan as H

GLOW = re.compile(r'^Your (.+?) glows? (?:with an? (light blue|black) aura|(amber|brown))\.?$')
PROMPT = re.compile(r'^What do you want to dip (.+?) into\?')
FIRSTPROMPT = re.compile(r'^What do you want to dip\? ')
DRINK = [
    ('awe', re.compile(r'^You feel full of awe\.')),
    ('burns', re.compile(r'^This burns like (?:acid|.*)!$')),
    ('dread', re.compile(r'^You feel full of dread\.')),
    ('proud', re.compile(r'^You feel quite proud of yourself\.')),
    ('tastes', re.compile(r'^This tastes like water\.')),
    ('cured', re.compile(r'^You feel cured\.  What a relief!')),
    ('purified', re.compile(r'^You feel purified\.')),
    ('affinity', re.compile(r'^Your affinity to .* disappears!')),
]


def scan_game(S):
    ev = []
    for i, s in enumerate(S):
        x = s['x']
        base = dict(t=s['t'], d=s['d'], xl=s['xl'], i=i, cls=s['cls'], x=x[:120])
        m = GLOW.match(x)
        if m:
            pr = None
            for j in range(i - 1, max(-1, i - 9), -1):
                u = S[j]
                if s['t'] - u['t'] > 3 or u['p'] != s['p']:
                    break
                if PROMPT.match(u['x']):
                    pr = u['x'][:120]
                    break
            if pr is None:
                continue
            name = m.group(1)
            n = 1
            mm = re.match(r'(\d+) (.+)$', name)
            if mm:
                n = int(mm.group(1)); name = mm.group(2)
            eff = {'light blue': 'blessed', 'amber': 'uncursed', 'black': 'cursed', 'brown': 'unblessed'}[m.group(2) or m.group(3)]
            ev.append(dict(base, k='dip', eff=eff, n=n, item=name, prompt=pr, hallu='Hallu' in s['cd']))
            continue
        m = PROMPT.match(x)
        if m:
            # a dip with no visible change: "Interesting..." right after (holy on blessed, plain water on an unaffected thing)
            nxt = None
            for j in range(i + 1, min(len(S), i + 6)):
                u = S[j]
                if u['t'] - s['t'] > 3 or u['p'] != s['p']:
                    break
                if GLOW.match(u['x']) or PROMPT.match(u['x']):
                    nxt = 'glow'; break
                if u['x'].startswith('Interesting...'):
                    nxt = 'interesting'; break
                if re.match(r'^Your .* (?:dilutes?|fades?)|^Dip .* into the|^You (?:cancel|can.t)|^Never mind', u['x']):
                    nxt = 'other'; break
            if nxt == 'interesting':
                mm = re.match(r'(?:(\d+|a|an) )?(.+)$', m.group(1))
                ev.append(dict(base, k='nochange', item=m.group(1), prompt=x[:120]))
            continue
        for key, rx in DRINK:
            if rx.match(x):
                ev.append(dict(base, k='drink', what=key))
                break
    return ev


def main():
    outf = sys.argv[1]
    # reuse holywater_scan's cohort selection by monkeypatching its scan_game
    H.scan_game = scan_game
    H.main.__globals__['scan_game'] = scan_game
    sys.argv = [sys.argv[0], outf]
    H.main()


if __name__ == '__main__':
    main()
