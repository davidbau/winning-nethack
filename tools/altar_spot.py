#!/usr/bin/env python3
"""Spot-check sacrifice detections against replayed screens.
usage: altar_spot.py EVENTS.jsonl TTYDIR N SEED   (run where events_extract.py is importable)
For each detector sample, replay the ttyrec to the first frame at/after turn t whose top-3 rows contain the key phrase and print rows 0-2 plus status."""
import json, os, sys, random, re, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from events_extract import Ctx, records
EVF, TTY, N, SEED = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
random.seed(SEED)
E = [json.loads(l) for l in open(EVF)]
DET = {
    'offer_consumed': (lambda e: e['ev'] == 'offer', re.compile(r'sacrifice (is consumed|disappears)')),
    'offer_result_hopeful': (lambda e: e['ev'] == 'offer' and 'hopeful' in e['res'], re.compile(r'hopeful feeling')),
    'offer_result_clover': (lambda e: e['ev'] == 'offer' and 'clover' in e['res'], re.compile(r'four-leaf|brushed')),
    'gift': (lambda e: e['ev'] == 'offer' and 'gift' in e['res'], re.compile(r'gift wisely')),
    'conversion': (lambda e: e['ev'] == 'offer' and 'conv_up' in e['res'], re.compile(r'power of .* increase|altar glows')),
    'prompt_attempt_nothing': (lambda e: e['ev'] == 'attempt' and 'nothing' in e['res'], re.compile(r'sacrifice it\?|Nothing happens|sacrifice\?')),
    'altar_known': (lambda e: e['ev'] == 'offer' and e['altar'] is not None, re.compile(r'altar to')),
}
seen = set()
for name, (pred, rx) in DET.items():
    C = [e for e in E if pred(e) and (e['game'], e['file']) not in seen]
    random.shuffle(C)
    ok = tot = 0
    for e in C[:N]:
        seen.add((e['game'], e['file']))
        path = os.path.join(TTY, e['file'].replace('.jsonl', ''))
        if not os.path.exists(path): path = path + '.bz2'
        if not os.path.exists(path): continue
        ctx = Ctx(); found = None; tt = e['t']
        for ts, ch in records(path):
            ctx.stream.feed(ch)
            if ctx.screen.dirty & {22, 23}: ctx.status()
            ctx.screen.dirty.clear()
            if ctx.T is not None and ctx.T >= tt - 1:
                top = '\n'.join(ctx.line(r).rstrip() for r in range(0, 4))
                # search whole screen top rows and message window for phrase
                if rx.search(top) or any(rx.search(ctx.line(r)) for r in range(24)):
                    found = top; break
                if ctx.T > tt + 3: break
        tot += 1
        if found: ok += 1
        print(f'--- {name} {e["game"]} T{tt} Dlvl{e["d"]} -> {"CONFIRMED" if found else "NOT SEEN"}')
        if found: print('   ' + found.replace('\n', '\n   ')[:400])
    print(f'=== {name}: {ok}/{tot} confirmed on screen\n')
