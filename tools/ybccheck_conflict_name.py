#!/usr/bin/env python3
"""YBC check: do players name an unidentified ring "conflict" after their pet attacks them?

Run on minisforum next to ybccheck_pets.py (reuses its game reader and cohorts):
    python3 ybccheck_conflict_name.py scan OUT.json
then, on any machine:
    python3 tools/ybccheck_conflict_name.py analyze OUT.json data/ybccheck-conflict-name.md

Detections
  naming   "Call a <appearance> ring: <text>" prompt (#name type, #call) where <text> contains conflict, confl, cflct or a
           bare CON; texts with '!conflict' (a note that it is NOT conflict) are kept apart.
  window   all sentences in the 100 turns before the naming (same game, same piece).
  pet hit  "Your <pet> <verb>[!.]" with no object (a tame monster hitting the hero prints Monnam = "Your little dog"),
           or "<Name> <verb>!" for a named pet.  Pet-vs-monster lines ("Your dog bites the jackal.") are counted apart.
  worn     an unidentified ring (appearance, no " of ") put on, until the next ring removal, or the end of the game.
"""
import sys, re, json, collections
sys.path.insert(0, '.')
import ybccheck_pets as P

VERBS = r'(?:bites|kicks|butts|claws|stings|hits|misses|touches|scratches|pecks|gores|tramples|slashes|thrusts|whips|lashes|punches|pummels|squeezes|smites|grabs|clubs|pricks|sticks|spits)'
RX_PET_YOU = re.compile(r'^(?:Your [a-z][a-z \-]*?|[A-Z][a-z]{2,12}) ' + VERBS + r'[!.]*$')
RX_PET_MON = re.compile(r'^Your [a-z][a-z \-]*? ' + VERBS + r' (?:the|an?|it)\b')
RX_NAME = re.compile(r'^Call an? (?P<what>[^:]*ring[^:]*): (?P<typed>.*)$')
RX_CONF = re.compile(r'confl|cflct|\bcon\b|conf\b', re.I)
RX_PUT = re.compile(r'\(on (?:left|right) hand\)')
RX_UNK = re.compile(r'^([a-zA-Z]) - (?:an? |\d+ )?(?:uncursed |blessed |cursed )?(?:[+-]\d+ )?(.*?\bring\b.*?)\(on (?:left|right) hand\)')
RX_MVM = P.RX_MVM
RX_REMOVE = re.compile(r'^You were wearing|^You remove|^You finish taking off|^You have removed')
RX_PEACE = re.compile(r'^(?:The|An?) .*(?:shopkeeper|priest|watchman|guard)[^.]* (?:hits|misses|bites|attacks)')
RX_ID = re.compile(r'identif|You have already|seems|formally|This is a ring of|price|offers? \d+|gold pieces?\b.*(?:ring)|sell it|for \d+')


def scan(outf):
    rows = P.load_xlog()
    n1000 = collections.Counter(r['name'] for r in rows if int(r['turns']) >= 1000)
    n100 = collections.Counter(r['name'] for r in rows if int(r['turns']) >= 100)
    skip = {n for n in set(n1000) | set(n100) if n1000[n] > 100 or n100[n] > 500}
    X = {(r['name'], r['starttime']): r for r in rows}
    games = collections.OrderedDict(); seen = set()
    for m in json.load(open(P.RAW + 'MANIFEST.json')):
        name, start = m['game']; r = X.get((name, start))
        if r is None or name in skip or int(r['turns']) < 1000 or m['id'] in seen:
            continue
        seen.add(m['id']); games.setdefault(('strong', name, start), (P.RAW, []))[1].append(m)
    for m in json.load(open(P.ORD + 'MANIFEST.json')):
        name, start = m['game']
        if (name, start) in X:
            games.setdefault(('ordinary', name, start), (P.ORD + 'raw/', []))[1].append(m)
    res = []
    for (kind, name, start), (base, ps) in games.items():
        ps.sort(key=lambda m: (m.get('first_T') or 0, m['id']))
        r = X[(name, start)]
        S = P.read_game(ps, base)
        g = dict(kind=kind, group=ps[0]['group'], name=name, start=start, role=r.get('role'), race=r.get('race'), turns=int(r['turns']),
                 death=r.get('death'), namings=[], petwear=[], n_sent=len(S))
        worn = None
        for i, s in enumerate(S):
            x = s['x']
            u = RX_UNK.match(x)
            if u and ' of ' not in u.group(2) and worn is None and any(P.RX_PROMPT_PUTON.match(n['x']) for n in P.near(S, i, 2, 8)):
                worn = dict(t0=s['t'], d=s['d'], x=x[:90], pet=[], petmon=0, mvm=0)
            elif worn is not None:
                if RX_REMOVE.match(x) and 'ring' in x or P.RX_REMOVED.match(x):
                    worn['t1'] = s['t']
                    if worn['pet']:
                        g['petwear'].append(worn)
                    worn = None
                elif RX_PET_YOU.match(x):
                    worn['pet'].append((s['t'], x[:80]))
                elif RX_PET_MON.match(x):
                    worn['petmon'] += 1
                elif RX_MVM.match(x):
                    worn['mvm'] += 1
            m = RX_NAME.match(x)
            if m and RX_CONF.search(m.group('typed')):
                typed = m.group('typed')
                win = []
                for j in range(i - 1, -1, -1):
                    if S[j]['p'] != s['p'] or s['t'] - S[j]['t'] > 100:
                        break
                    win.append((S[j]['t'], S[j]['x'][:110]))
                win.reverse()
                nxt = [(S[j]['t'], S[j]['x'][:110]) for j in range(i + 1, min(len(S), i + 6)) if S[j]['p'] == s['p'] and S[j]['t'] - s['t'] <= 5]
                g['namings'].append(dict(t=s['t'], d=s['d'], xl=s['xl'], typed=typed[:70], what=m.group('what')[:50], neg=bool(re.search(r'!|\bnot|notconf', typed.lower())),
                                         win=win, nxt=nxt, worn_open=worn is not None and dict(worn, pet=worn['pet'][:5])))
        if worn is not None:
            worn['open'] = True
            if worn['pet']:
                g['petwear'].append(worn)
        g['petwear'] = [dict(w) for w in g['petwear']]
        if g['namings'] or g['petwear']:
            res.append(g)
    json.dump(dict(games=res, n_games={k: sum(1 for key in games if key[0] == k) for k in ('strong', 'ordinary')}), open(outf, 'w'), separators=(',', ':'))
    print(len(res), 'games with namings or pet-wear')


# Hand-checked from the verbatim windows (data/ybccheck-conflict-name.md section 3): (account, game start, naming turn) -> trigger.
TRIGGER = {
    ('Hamfist', '1788067153', 5329): 'ATTACKER: ring tried on in Kadirli\'s shop, shopkeeper hits 3 times at once, ring off, named at once',
    ('bwv', '1783649348', 25680): 'ATTACKER: opal ring on, the priestess of Ptah wields a mace and attacks, ring off, named next turn',
    ('choedev', '1796189717', 6512): 'ATTACKER: ring (already "conflict?") put on in a temple, priest Kiltamagh attacks, ring off, named',
    ('ais523', '1777932977', 13036): 'MONSTERS FIGHT: two chickatrices fight each other with the ring on, ring off, on again, "conflict?"',
    ('appleslushie', '1792755373', 38745): 'WISH: wished "blessed ring of conflict" the turn before; names the arrived ring',
    ('jmst', '1782304290', 68686): 'WISH: wished "blessed ring of conflict" the turn before; names the arrived ring',
    ('Prowler', '1783672302', 5821): 'PRICE/ALTAR: price-labelled "gold 300z" ring, altar BUC session; no attack',
    ('PawnOfGerald', '1797854293', 14623): 'ALTAR/SHOP: ring tried on in a shop (sell offers), no attack in window',
    ('Prowler', '1779657795', 17187): 'NO TRIGGER SEEN: rings tried one after another, no attack',
    ('Yurla', '1783871445', 51781): 'NO TRIGGER SEEN: no ring worn in the window',
}


def classify(n):
    """what happened in the 100 turns before the naming"""
    w = n['win']
    c = dict(puton=[], pet=[], petmon=[], mvm=[], rm=[], idl=[])
    for t, x in w:
        if RX_UNK.match(x) and ' of ' not in x: c['puton'].append((t, x))
        elif RX_PET_YOU.match(x): c['pet'].append((t, x))
        elif RX_PET_MON.match(x): c['petmon'].append((t, x))
        elif RX_MVM.match(x): c['mvm'].append((t, x))
        elif RX_REMOVE.match(x) or P.RX_REMOVED.match(x): c['rm'].append((t, x))
        if RX_ID.search(x) and 'ring' in x: c['idl'].append((t, x))
    return c


def analyze(scanf, outm):
    d = json.load(open(scanf)); G = d['games']
    out = ['# Naming a ring "conflict" after a pet attack (ybccheck_conflict_name)', '',
           'Tool: tools/ybccheck_conflict_name.py (scan on minisforum; reads the rawN and ordinary message tables, never the network). Cohorts as ybccheck-pets.md:',
           'strong = rawN ascended and near, 1,000+ turns, capped accounts left out; ordinary = the 656 ordinary games. Recordings are partial: all counts are lower bounds.', '']
    N = d['n_games']
    out += ['', 'Answer in brief: the user scenario (ring on, a pet or peaceful monster hits the hero, ring off, player types "conflict") appears 3 times, and in none of them is the attacker a pet: a shopkeeper (near-ascender Wizard), a temple priestess (ascender Wizard) and a temple priest (ordinary Samurai). A pet attacking the hero with a worn unknown ring never shows. Other naming triggers: monsters fighting each other (1 ascender), a wish for conflict (2 ascenders), price or altar identification (2 ascenders, 1 near), none visible (2 ascenders).', '']
    out.append(f'Games scanned: strong {N["strong"]}, ordinary {N["ordinary"]}.')
    rows = []
    for g in G:
        for n in g['namings']:
            rows.append((g, n, classify(n)))
    out += ['', '## 1. Naming events (type text contains conflict, confl, cflct or CON)', '',
            '| cohort | account | game start | role | turn | Dlvl | prompt | typed | attacker lines (Your X / Name verbs!) in 100 turns | ring on in window | monster-vs-monster | removed in window | price/identify line |', '|---|---|---|---|---|---|---|---|---|---|---|---|---|']
    for g, n, c in rows:
        out.append(f'| {g["group"]} | {g["name"]} | {g["start"]} | {g["role"]} | {n["t"]} | {n["d"]} | {n["what"]} | {n["typed"]}{" (NOT)" if n["neg"] else ""} | {len(c["pet"])} | {len(c["puton"])} | {len(c["mvm"]) + len(c["petmon"])} | {len(c["rm"])} | {len(c["idl"])} |')
    out.append('')
    pos = [(g, n, c) for g, n, c in rows if not n['neg']]
    for k in ('ascended', 'near', 'ordinary'):
        pp = [(g, n, c) for g, n, c in pos if g['group'] == k]
        out.append(f'- {k}: {len(pp)} positive namings in {len({(g["name"], g["start"]) for g, n, c in pp})} games; with a pet-hit line in the 100 turns before: {sum(1 for g, n, c in pp if c["pet"])}; with a ring put on in the window: {sum(1 for g, n, c in pp if c["puton"])}; with monster-vs-monster lines in the window: {sum(1 for g, n, c in pp if c["mvm"] or c["petmon"])}.')
    out += ['', '## 1b. What triggered each positive naming (read by hand from the windows)', '']
    done = set()
    for g, n, c in pos:
        if (g['name'], g['start'], n['t']) in done:
            continue
        done.add((g['name'], g['start'], n['t']))
        tr = TRIGGER.get((g['name'], str(g['start']), n['t']))
        if tr:
            out.append(f'- {g["group"]} {g["name"]} ({g["role"]}) T{n["t"]} Dlvl {n["d"]}: {tr}')
    out += ['', '## 2. Pet attacks while an unidentified ring is worn (any naming or none)', '']
    for k in ('ascended', 'near', 'ordinary'):
        gg = [g for g in G if g['group'] == k and g['petwear']]
        out.append(f'- {k}: {len(gg)} games with a pet-hit line while an unidentified ring was worn ({sum(len(g["petwear"]) for g in gg)} wears, {sum(len(w["pet"]) for g in gg for w in g["petwear"])} lines); of them named conflict: {sum(1 for g in gg if any(not n["neg"] for n in g["namings"]))}.')
    out += ['', 'Checked by hand (windows via ctx script): the attackers named in these wears are a shopkeeper (Kadirli), a temple priest (Kiltamagh), a shapeshifter in a zoo (Leogorerd, ring already called conflict), unverified uniques (Madame, Countess, Dlvl 33) and Fafnir (a wear opened at T292 and never closed in the table, so the line is not tied to the ring). No line of the form "Your <pet> bites!" appears while an unidentified ring is worn in any strong or ordinary game: the only "Your X <verb>!" lines in all 1,202 games are 4 in 4 games, none of them a pet hitting the hero ("Your large dog eats a newt misses!" is a hallucination or garbled merge).', '', 'Pet-hit lines are "Your <pet> <verb>!" with no object or "<Name> <verb>!"; a hostile named monster or a hostile unique can match the second form, so the count is an upper bound for named pets.', '']
    for g in G:
        for w in g['petwear'][:3]:
            out.append(f'  - {g["group"]} {g["name"]}/{g["start"]} {g["role"]}: ring on T{w["t0"]} Dlvl {w["d"]} "{w["x"]}", pet lines {[(t, x) for t, x in w["pet"][:3]]}, removed T{w.get("t1")}')
    out += ['', '## 3. Verbatim windows (naming events with the most signals)', '']
    def score(r):
        g, n, c = r
        return (len(c['pet']) > 0, len(c['puton']) > 0, len(c['rm']) > 0, len(c['mvm']) + len(c['petmon']))
    for g, n, c in sorted(pos, key=score, reverse=True):
        out += [f'### {g["name"]} ({g["group"]}, {g["role"]}), game {g["start"]}, T{n["t"]} Dlvl {n["d"]}: "{n["what"]}" -> "{n["typed"]}"', '', '```']
        keep = [(t, x) for t, x in n['win'] if RX_UNK.match(x) or RX_PET_YOU.match(x) or RX_PET_MON.match(x) or RX_MVM.match(x) or RX_REMOVE.match(x) or P.RX_REMOVED.match(x) or ('ring' in x) or RX_PEACE.match(x)]
        for t, x in keep[-25:]:
            out.append(f'T{t}  {x}')
        out.append(f'T{n["t"]}  Call: {n["what"]}: {n["typed"]}')
        for t, x in n['nxt'][:3]:
            out.append(f'T{t}  (after) {x}')
        out += ['```', '']
    open(outm, 'w').write('\n'.join(out) + '\n')


if __name__ == '__main__':
    if sys.argv[1] == 'scan':
        scan(sys.argv[2])
    else:
        analyze(sys.argv[2], sys.argv[3])
