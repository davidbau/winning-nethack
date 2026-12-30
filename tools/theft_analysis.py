#!/usr/bin/env python3
"""Analysis half of tools/theft_scan.py: incidents, aftermath, techniques, prevention, recovery against the final inventory.

    python3 tools/theft_scan.py analyze OUT.json data/theft-summary.json data/theft-summary.md
"""
import re, json, collections, statistics, random, math, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from luckevents_scan import boot_share, boot_rate, pct   # same cohort statistics as the luck chapter

AFTER = 300          # turns after a theft that count as aftermath
RECOVER = 50         # turns after the thief's death in which the item must be picked up again
GAVE_UP = 100        # level change within this many turns, no kill: gave up
GAP = 10             # thefts by one thief type within this many turns on one level are one incident
BOOT = 1000


# ------------------------------------------------------------------ items
def cat_slot(item):
    s = item.lower()
    if re.search(r'spellbook', s): return 'spellbook', None
    if re.search(r'\bscrolls?\b', s): return 'scroll', None
    if re.search(r'\bpotions?\b', s): return 'potion', None
    if re.search(r'\bwands?\b', s): return 'wand', None
    if re.search(r'\bamulets?\b', s): return 'amulet', None
    if re.search(r'\b(?:cloak|robe|mantle|cape|apron|alchemy smock|opera cloak)\b', s): return 'armor', 'cloak'
    if re.search(r'\b(?:helm|helmet|hat|cap|crown|cornuthaum|fedora|dunce cap)\b', s): return 'armor', 'helmet'
    if re.search(r'\b(?:gloves|gauntlets)\b', s): return 'armor', 'gloves'
    if re.search(r'\b(?:boots|shoes)\b', s): return 'armor', 'boots'
    if re.search(r'\b(?:shield|buckler)\b', s): return 'armor', 'shield'
    if re.search(r'\bshirt\b', s): return 'armor', 'shirt'
    if re.search(r'\b(?:mail|armor|plate|jacket|scales|brigandine)\b', s): return 'armor', 'body armor'
    if re.search(r'\brings?\b', s): return 'ring', None
    if re.search(r'\b(?:ration|cram|lembas|tin|egg|apple|orange|corpse|candy|pancake|wafer|slime mold|banana|melon|carrot|cookie|tripe|meatball|sandwich|garlic|wolfsbane|fortune|pear|lump of royal jelly|eucalyptus|kelp|sprig|food)\b', s): return 'food', None
    if re.search(r'\b(?:key|lamp|lantern|bag|sack|pick-axe|candle|unicorn horn|towel|blindfold|lenses|stethoscope|mirror|looking glass|horn|flute|harp|whistle|drum|bell|camera|marker|tinning kit|saddle|leash|grappling hook|crystal ball|lock pick|credit card|candelabrum|chest|box|figurine|bugle|magic lamp|oil lamp|holding|bandelier|iron hook)\b', s): return 'tool', None
    if re.search(r'\b(?:gems?|stones?|rocks?|diamond|ruby|sapphire|emerald|amethyst|jade|opal|agate|jacinth|citrine|topaz|turquoise|aquamarine|garnet|glass|worthless)\b', s): return 'gem', None
    if re.search(r'\b(?:dagger|sword|axe|bow|arrows?|spear|mace|club|darts?|knife|scimitar|saber|katana|pick|whip|flail|hammer|lance|halberd|polearm|javelin|trident|quarterstaff|staff|crossbow|bolts?|sling|shuriken|boomerang|bardiche|pike|fork|glaive|partisan|voulge|spetum|ranseur|lucern|bec de corbin|fauchard|guisarme|morning star|rapier|broadsword|dwarvish mattock|aklys|bullwhip|orcish|elven|dwarvish|runed|crude|stiletto|cleaver|battle-axe|dirk|kukri|tsurugi|yumi|ya|unicorn)\b', s): return 'weapon', None
    return 'other', None


def core(item):
    s = item.lower()
    s = re.sub(r'\s*\{.*?\}', '', s)
    s = re.sub(r'\s*\(.*?\)', '', s)
    s = re.sub(r'\bcontaining \d+ items?\b', '', s)
    s = re.sub(r'\b(?:uncursed|cursed|blessed|unholy|holy)\b', '', s)
    s = re.sub(r'(?<![\w-])[+-]\d+\b', '', s)
    s = re.sub(r'\b(?:very|thoroughly|rusty|corroded|burnt|rotted|rustproof|fireproof|corrodeproof|rotproof|fixed|greased|poisoned|partly used|partly eaten|empty|lit|diluted|unlabeled)\b', '', s)
    s = re.sub(r'\bpairs? of\b', '', s)
    s = re.sub(r'^\s*(?:an?|the|\d+)\s+', '', s)
    toks = []
    for w in s.replace('.', ' ').split():
        if len(w) > 3 and w.endswith('ies'): w = w[:-3] + 'y'
        elif w.endswith('s') and not w.endswith('ss') and len(w) > 3: w = w[:-1]
        toks.append(w)
    return ' '.join(toks)


GENERIC = {'wand', 'ring', 'amulet', 'scroll', 'potion', 'spellbook', 'gem', 'stone'}


def same_item(a, b):
    ca, cb = core(a), core(b)
    if not ca or not cb or ca in GENERIC or cb in GENERIC:
        return False
    if ca == cb:
        return True
    ta, tb = set(ca.split()), set(cb.split())
    small = ta if len(ta) <= len(tb) else tb
    big = tb if small is ta else ta
    return len(small) >= 2 and small <= big


VALUE = re.compile(r'life saving|reflection|magic resistance|bag of holding|bag called holding|speed boots|boots of speed|gauntlets of power|free action|conflict|cloak of (?:protection|displacement|invisibility)|'
                   r'helm of (?:brilliance|telepathy|opposite)|wand of (?:death|wishing|digging|sleep|cold|fire|lightning|teleportation|polymorph|cancellation|create monster)|'
                   r'magic marker|unicorn horn|magic lamp|crystal plate|dragon scale|Excalibur|Orcrist|Sting|Magicbane|Mjollnir|Cleaver|Stormbringer|Frost Brand|Fire Brand|Grayswandir|'
                   r'amulet of (?:reflection|magical breathing|ESP|guarding|flying)|ring of (?:free action|conflict|levitation|regeneration|teleport control|polymorph control|slow digestion|protection)', re.I)


# ------------------------------------------------------------------ incidents
def thief_type(t):
    if t['kind'] in ('purse', 'snatch'): return 'leprechaun'
    th = t['thief']
    if 'nymph' in th: return 'nymph'
    if th in ('monkey', 'ape'): return 'monkey'
    if th in ('incubus', 'succubus'): return 'foocubus'
    return 'unknown'


def build(g):
    th = sorted(g['thefts'], key=lambda t: (t['t'], t['i']))
    ded = []
    for t in th:
        if any(u['kind'] == t['kind'] and u['thief'] == t['thief'] and u['item'] == t['item'] and abs(u['t'] - t['t']) <= 2 for u in ded):
            continue
        ded.append(t)
    inc = []
    for t in ded:
        ty = thief_type(t)
        if ty == 'foocubus':
            continue
        for c in inc:
            if c['type'] == ty and c['d'] == t['d'] and t['t'] - c['tl'] <= GAP:
                c['items'].append(t['item']); c['tl'] = t['t']; c['n'] += 1
                if t['kind'] in ('steals',): c['steals'] += 1
                break
        else:
            inc.append(dict(type=ty, t0=t['t'], tl=t['t'], d=t['d'], xl=t['xl'], thief=t['thief'], items=[t['item']] if t['item'] else [], n=1, steals=1 if t['kind'] == 'steals' else 0,
                            w=t['w'], x=t['x'][:140], blind0=t['blind0'], kind=t['kind']))
    for c in inc:
        outcome(g, c)
        end = min([c['t0'] + AFTER] + ([c['tk']] if c['tk'] is not None else []) + ([c['tc']] if c['tc'] is not None else []))
        fu = [u for u in inc if u is not c and u['type'] in ('nymph', 'monkey') and c['tl'] < u['t0'] <= end]
        c['further_incidents'] = len(fu)
        c['further_lines'] = sum(u['n'] for u in fu)
        c['again'] = any(u is not c and u['type'] == c['type'] and u['d'] == c['d'] and 0 < u['t0'] - c['t0'] <= AFTER for u in inc)
    return inc


def name_rx(c):
    th = c['thief']
    if c['type'] == 'leprechaun': return r'leprechaun'
    if c['type'] == 'monkey': return r'(?:monkey|ape)'
    if th in ('water nymph', 'wood nymph', 'mountain nymph'): return th
    return r'(?:water |wood |mountain )?nymph'


PICK = re.compile(r'^([A-Za-z$]) - (.+?)\.?$')
MENU_HDR = re.compile(r'^(?:Weapons|Armor|Comestibles|Scrolls|Potions|Rings|Wands|Tools|Gems/Stones|Amulets|Spellbooks|Coins|Iron balls|Chains|Boulders/Statues|Inventory|Other|Gems|Boulders|Statues)\b')
RANGED_PRE = re.compile(r'^You (?:throw|toss|shoot|fire) ')


def outcome(g, c):
    w = c['w']
    nm = name_rx(c)
    t0 = c['t0']
    # position of the theft in the window
    p = 0
    for i, s in enumerate(w):
        if s[0] == t0 and s[4][:100] == c['x'][:100]:
            p = i; break
    post = [s for s in w[p:] if s[0] - t0 <= AFTER]
    d0 = c['d']
    hk = re.compile(r'^You (?:kill|destroy) (?:the )?(?:invisible |peaceful )?' + nm + r'[.!]')
    ok = re.compile(r'^(?:The )?(?:invisible )?' + nm + r' (?:is killed|is destroyed|dies)[.!]')
    tk = tk_kind = None
    tc = None
    fights = False
    fights3 = False
    pet_hits = ranged_hits = ray_hits = 0
    thrown_idx = []
    atk = re.compile(r'^You (?!kill|destroy)(?:[a-z]+ )?(?:hit|miss|bite|kick|smite|strike|stab|thrust|slash|whip|hack|bash|pound|zap|swing at|punch|jab|lunge|pierce|pummel|slice|wrap|claw|butt|bash|impale|poke|scratch|slap|knock)\w* (?:at )?(?:the )?(?:invisible )?' + nm)
    hit_obj = re.compile(r'^The (?:\d+(?:st|nd|rd|th) )?([\w\- ,\']+?) (hits|misses) (?:the )?(?:invisible )?' + nm)
    pet_atk = re.compile(r'^(?!You\b)(?!The ' + nm + r'\b)(?:The |Your )?[\w\-\' ]+? (?:bites|hits|kicks|butts|claws|touches|stings|gores|nips|tramples|bashes|slashes|misses|just misses|thrusts|swings) (?:at )?(?:the )?(?:invisible )?' + nm)
    for k, s in enumerate(post):
        if tc is None and s[1] != d0 and s[0] > t0:
            tc = s[0]
        if s[1] != d0 and tk is None:
            continue
        x = s[4]
        if k > 0 and s[0] - t0 <= 3 and (atk.match(x) or hit_obj.match(x)): fights3 = True
        if k > 0 and s[0] - t0 <= 2 and atk.match(x): fights = True
        if tk is None:
            if hk.match(x):
                tk = s[0]; tk_kind = 'hero'
                pre = post[max(0, k - 3):k]
                ranged = any(hit_obj.match(q[4]) and not re.search(r'\b(?:fist|foot|hand)\b', q[4]) and q[0] >= s[0] - 1 for q in pre) or any(RANGED_PRE.match(q[4]) for q in pre if q[0] >= s[0] - 1)
                c['kill_method'] = 'ranged' if ranged else 'melee'
            elif ok.match(x):
                tk = s[0]; tk_kind = 'other'
                c['kill_method'] = 'other'
            else:
                m = hit_obj.match(x)
                if m:
                    if any(RANGED_PRE.match(q[4]) for q in post[max(0, k - 4):k] if q[0] >= s[0] - 1):
                        thrown_idx.append(s[0]); ranged_hits += 1
                    elif re.search(r'bolt|ray|blast|missile|beam|lightning|breath|spell|cone', m.group(1)):
                        ray_hits += 1
                elif pet_atk.match(x) and 'throws' not in x and 'shoots' not in x:
                    pet_hits += 1
    c['killed'] = tk_kind
    c['tk'] = tk
    c['fights_on'] = fights
    c['fights3'] = fights3
    c['tc'] = tc
    hps = [(q[6], q[7]) for q in post if len(q) > 8 and q[6] is not None and q[7]]
    c['hp_drop'] = None
    if hps:
        c['hp_drop'] = round(max(0, hps[0][0] - min(h for h, m in hps)) / max(m for h, m in hps), 3)
    c['other_fight'] = any(set(q[5]) - set('nYlA@') and q[0] - t0 <= AFTER for q in post if len(q) > 5)
    c['left_level'] = (tc is not None and tc - t0 <= GAVE_UP)
    c['gave_up'] = (tk is None and c['left_level'])
    c['pet_hits'] = pet_hits
    c['ranged_hits'] = ranged_hits
    c['ray_hits'] = ray_hits
    # no teleport / vanish
    first = [s[4] for s in post[:12] if s[0] - t0 <= 3]
    c['no_tele'] = any('mysterious force prevents' in x for x in first)
    c['vanished'] = any(re.search(r'vanishes|appears close by|disappears', x) for x in first)
    # techniques before the kill (or all of the window if the thief lived)
    lim = tk if tk is not None else t0 + AFTER
    pre = [s for s in post if s[0] <= lim]
    tech = {}
    tech['blindfold_on'] = any(re.match(r'^You are now wearing (?:a|an|the) [\w ]*?(?:blindfold|towel)', s[4]) for s in pre)
    tech['blind_status'] = any(s[3] for s in pre[1:]) and not c['blind0']
    tech['elbereth'] = any(re.match(r'^What do you want to (?:write|engrave|burn|scribble|scratch|add to the (?:writing|engraving)).*Elbereth', s[4]) for s in pre)
    tech['detect_mon'] = any(s[4].startswith('You sense the presence of monsters') for s in pre)
    tech['detect_obj'] = any(re.match(r'^You (?:detect|sense) the presence of objects', s[4]) for s in pre)
    tech['throw_hit'] = ranged_hits > 0
    tech['ray_zap'] = ray_hits > 0
    tech['pet_hit'] = pet_hits > 0
    tech['dig'] = any(re.match(r'^You (?:start|continue) digging|^You dig a (?:hole|pit)', s[4]) for s in pre)
    tech['zap_prompt'] = any(s[4].startswith('What do you want to zap?') for s in pre)
    tech['read_prompt'] = any(s[4].startswith('What do you want to read?') for s in pre)
    tech['spell_menu'] = any(s[4].startswith('Choose which spell to cast') for s in pre)
    tech['left_level'] = c['left_level']
    c['tech'] = tech
    # thief uses what she took
    c['thief_zaps'] = any(re.search(r'^(?:The )?' + nm + r' zaps ', s[4]) for s in post)
    # recovery
    rec = []
    seen_only = []
    if tk is not None:
        picks = []
        for k, s in enumerate(w):
            if s[0] < tk or s[0] > tk + RECOVER or s[1] != d0:
                continue
            m = PICK.match(s[4])
            if m and '(being worn)' not in s[4]:
                prev = w[max(0, k - 8):k]
                same = [q for q in w if q[0] == s[0] and PICK.match(q[4])]
                if any(MENU_HDR.match(q[4]) for q in prev if q[0] == s[0]):
                    continue
                picks.append(m.group(2))
            elif s[4].startswith('You see here '):
                seen_only.append(s[4][13:].rstrip('.'))
        c['picks'] = picks[:12]
        # weapons the hero threw or fired are picked up again from the floor: no credit for those
        threw = any(RANGED_PRE.match(q[4]) or q[4].startswith('What do you want to throw') for q in w if t0 <= q[0] <= tk + RECOVER)
        picks_w = [q for q in picks if not re.search(r'at the ready|in quiver|alternate weapon', q)]
        if c['type'] == 'leprechaun':
            if any(re.match(r'^(?:You have a little trouble lifting )?\$ - \d+ gold piece', s[4]) for s in w if tk <= s[0] <= tk + RECOVER and s[1] == d0):
                rec.append('gold')
        else:
            for it in c['items']:
                if cat_slot(it)[0] == 'weapon':
                    if not threw and any(same_item(it, q) for q in picks_w):
                        rec.append(it)
                elif any(same_item(it, q) for q in picks):
                    rec.append(it)
        c['seen_only'] = [it for it in c['items'] if any(same_item(it, q) for q in seen_only)] if c['type'] != 'leprechaun' else []
    c['kill_delay'] = None if tk is None else ('<=3' if tk - t0 <= 3 else '4-30' if tk - t0 <= 30 else '31-100' if tk - t0 <= 100 else '101-300')
    if c['type'] == 'leprechaun':
        pre_g = [q[8] for q in w[:p + 1] if len(q) > 8 and q[8] is not None and q[0] >= t0 - 3]
        aft_g = [q[8] for q in w[p:] if len(q) > 8 and q[8] is not None and q[0] <= c['tl'] + 3]
        c['gold_before'] = max(pre_g) if pre_g else None
        c['gold_stolen'] = (max(pre_g) - min(aft_g)) if pre_g and aft_g and max(pre_g) > min(aft_g) else None
        c['pursued'] = any(s_[0] - t0 <= 20 and (atk.match(s_[4]) or hit_obj.match(s_[4])) for s_ in post[1:])
        c['adjacent_later'] = any(s_[0] - t0 <= 20 and s_[0] > t0 and 'l' in s_[5] for s_ in post)
        c['gold_back'] = None
        if tk is not None and c['gold_stolen']:
            gk = [q[8] for q in w if q[0] <= tk and q[0] >= tk - 1 and len(q) > 8 and q[8] is not None]
            ga = [q[8] for q in w if tk <= q[0] <= tk + RECOVER and len(q) > 8 and q[8] is not None]
            c['gold_back'] = min(c['gold_stolen'], max(0, max(ga) - min(gk))) if gk and ga else None
    c['recovered_items'] = rec
    c['recovered'] = bool(rec)
    del c['w']


# ------------------------------------------------------------------ statistics helpers
def boot_ratio(items, n=BOOT, seed=3):
    """items: list of (account, num, den); share = sum num / sum den, 5th-95th percentile over account resamples"""
    by = collections.defaultdict(lambda: [0, 0])
    for a, x, y in items:
        by[a][0] += x; by[a][1] += y
    accts = list(by)
    tot = sum(v[1] for v in by.values())
    if not tot:
        return dict(num=0, den=0, pct=None, ci=None, accounts=0)
    pt = 100.0 * sum(v[0] for v in by.values()) / tot
    rnd = random.Random(seed)
    vals = []
    for _ in range(n):
        h = t = 0
        for _ in accts:
            v = by[accts[rnd.randrange(len(accts))]]
            h += v[0]; t += v[1]
        vals.append(100.0 * h / t if t else 0.0)
    vals.sort()
    return dict(num=sum(v[0] for v in by.values()), den=tot, pct=round(pt, 1), ci=[round(vals[int(n * .05)], 1), round(vals[int(n * .95)], 1)], accounts=len(accts))


def verdict(a, b):
    if a['ci'] is None or b['ci'] is None: return 'no data'
    if a['ci'][1] < b['ci'][0]: return 'strong lower'
    if b['ci'][1] < a['ci'][0]: return 'strong higher'
    return 'NOT DIFFERENT'


def fmt(r):
    if r['ci'] is None: return 'n/a (0)'
    return '%.1f%% (%.1f to %.1f); %d of %d' % (r['pct'], r['ci'][0], r['ci'][1], r['num'], r['den'])


def game_share(games, fn):
    items = [(g['name'], g) for g in games]
    flag = {id(g): bool(fn(g)) for g in games}
    n = sum(flag.values())
    r = boot_share(items, lambda g: flag[id(g)]) if games else None
    return dict(num=n, den=len(games), pct=pct(n, len(games)), ci=r)


def share_fmt(r):
    return '%s%% (%s to %s); %d of %d games' % (r['pct'], r['ci'][0], r['ci'][1], r['num'], r['den']) if r['ci'] else '%d of %d' % (r['num'], r['den'])


def verdict_share(a, b):
    if not a['ci'] or not b['ci']: return 'no data'
    if a['ci'][1] < b['ci'][0]: return 'strong lower'
    if b['ci'][1] < a['ci'][0]: return 'strong higher'
    return 'NOT DIFFERENT'


def med(xs):
    return statistics.median(xs) if xs else None


def median_among(games, fn):
    v = [fn(g) for g in games]
    v = [x for x in v if x]
    return med(v), len(v)


# ------------------------------------------------------------------ section 8: how nymphs are killed
NYM = r'(?:invisible )?(?:water |wood |mountain )?nymph'
WAKE = re.compile(r'wakes up|screams|pretends to be friendly|turns to flee|vanishes|appears close by|charms you|seduces you|stole |steals |zaps|tries to (?:snatch|take)')
THEFT = re.compile(r' stole | steals |charms you|seduces you')
AMMO = re.compile(r'dagger|dart|arrow|bolt|\bya\b|shuriken|throwing star|flint|stone|aklys|club|spear|javelin|axe|knife|boomerang|rock|dart|sling|bullet|stiletto|trident')
ARTIFACT = re.compile(r'^(?:Lightning strikes|The (?:fiery|ice-cold|magic-absorbing|silver|vorpal|golden) (?:blade|sword)|The [\w\- ]+ (?:burns|freezes|stuns|blasts|drains|slices)) ')
BAREH = re.compile(r'bare hands|empty handed|bare handed|gloved hands|martial|You are bare')


def weapon_at(wield, t):
    last = None
    for tt, x in wield:
        if tt <= t: last = x
        else: break
    if last is None: return 'unknown'
    if BAREH.search(last): return 'bare hands'
    m = re.search(r'You now wield (.+?)\.$', last) or re.search(r'bashing monsters with your (.+?)\.$', last) or re.match(r'^[A-Za-z] - (.+?) \((?:weapon in hand|wielded)', last) or re.match(r'^(.+?) \(wielded\)', last)
    if not m:
        return 'unknown' if 'slips' not in last else 'bare hands'
    return core(m.group(1)) or 'unknown'


def classify(x, pre):
    """attack line on the nymph -> (kind, hit?)  kind in melee, kick, thrown, spell, wand, ray, pet, other"""
    if re.match(r'^You (?:kill|destroy) (?:the )?' + NYM, x): return 'kill', True
    m = re.match(r'^You (hit|miss|smite|strike|slash|stab|thrust|bash|whip|pummel|punch|kick|jab|pierce|pound|slice|hack|lash|chop|impale|swing|bite|claw|butt|stumble|attack|poke|scratch|slap|knock|club|cleave|bludgeon|gore|stomp|nibble|kicked)\w*(?: wildly)? (?:at )?(?:the )?' + NYM, x)
    if m:
        v = m.group(1)
        return ('kick' if v == 'kick' else 'melee'), v != 'miss' and 'miss' not in x.split(' the ')[0]
    if re.match(r'^You kick', x): return 'kick', True
    m = re.match(r'^The (?:\d+(?:st|nd|rd|th) )?([\w\-\' ]+?) (hits|misses|just misses|whizzes by) (?:the )?' + NYM, x)
    if m:
        subj = m.group(1); hit = m.group(2) == 'hits'
        if subj == 'spell': return 'spell', hit
        if subj == 'wand': return 'wand', hit
        if re.search(r'ray|bolt of|blast|missile|lightning|cone', subj) and not AMMO.search(subj.replace('bolt of', '')): return 'ray', hit
        if any(re.match(r'^You (?:throw|toss|shoot|fire) ', q) for q in pre): return 'thrown', hit
        return 'thrown', hit          # a monster's missile reads "X throws a dart at", so a bare "The dagger hits" is the hero's
    m = re.match(r'^(?!You\b)(?!The ' + NYM + r')(?:The |Your )?[\w\-\' ]+? (bites|hits|kicks|butts|claws|touches|stings|gores|nips|tramples|misses|just misses|thrusts|swings at)(?: at)? (?:the )?' + NYM, x)
    if m and 'throws' not in x and 'shoots' not in x:
        return 'pet or other monster', m.group(1) in ('bites', 'hits', 'kicks', 'butts', 'claws', 'touches', 'stings', 'gores', 'nips', 'tramples', 'thrusts')
    return None, None


def killing_mode(pre):
    for q in reversed(pre):
        k, h = classify(q, [])
        if k in ('thrown', 'spell', 'wand', 'ray', 'other missile') or re.match(r'^The (?:\d+(?:st|nd|rd|th) )?[\w\-\' ]+? hits (?:the )?' + NYM, q):
            for q2 in pre:
                if re.match(r'^You (?:throw|toss|shoot|fire) ', q2): return 'thrown'
            m = re.match(r'^The ([\w\-\' ]+?) hits', q)
            if m:
                if m.group(1) == 'spell': return 'spell'
                if m.group(1) == 'wand': return 'wand'
                if re.search(r'ray|bolt of|blast|missile|lightning', m.group(1)): return 'ray'
            return 'thrown'
        if re.match(r'^(?!You\b)[\w\-\' ]+? (?:bites|hits|kicks|butts|claws) (?:the )?' + NYM, q): return 'pet or other monster'
    return 'melee'


def nymph_chases(g):
    by = collections.defaultdict(list)
    for l in g['ctrl']['nyl']:
        by[l[1]].append(l)
    out = []
    wield = g['ctrl']['wield']
    for d, ls in by.items():
        ls.sort(key=lambda l: l[0])
        cl = []
        for l in ls:
            if cl and l[0] - cl[-1][-1][0] <= 100: cl[-1].append(l)
            else: cl.append([l])
        for k in cl:
            kill_t = theft_t = None; kill_line = None
            for l in k:
                x = l[2]
                if kill_t is None and (re.match(r'^You (?:kill|destroy) ', x) or re.search(r'is killed|is destroyed|dies', x)):
                    kill_t = l[0]; kill_line = l
                if theft_t is None and THEFT.search(x) and ' from ' not in x: theft_t = l[0]
            if kill_line is None or not re.match(r'^You (?:kill|destroy)', kill_line[2]):
                hero_kill = False
            else:
                hero_kill = True
            end = min([t for t in (kill_t, theft_t) if t is not None], default=None)
            woke = None
            for l in k:
                if WAKE.search(l[2]) and (kill_t is None or l[0] <= kill_t) and not re.search(r'You (?:kill|destroy)', l[2]) and (l[0] < (kill_t or 10 ** 9) or 'wakes up' in l[2] or THEFT.search(l[2])):
                    # a wake line at the turn of the kill counts only if it is before the kill line itself
                    woke = l[0] if woke is None else woke
            hits = misses = 0
            kinds = collections.Counter(); turns = set(); art = False
            kmode = None; first_att = None; first_xl = first_d = None; first_kind = None; mel = ran = 0
            for l in k:
                if end is not None and l[0] > end: break
                x = l[2]; pre = l[4:]
                if ARTIFACT.match(x):
                    art = True; continue
                kind, hit = classify(x, pre)
                if kind is None: continue
                if kind == 'kill':
                    kmode = killing_mode(pre)
                    if first_att is None:
                        first_xl, first_d = l[3], l[1]; first_kind = 'melee' if kmode == 'melee' else 'pet' if kmode == 'pet or other monster' else 'ranged'
                    if kmode == 'melee': mel += 1
                    elif kmode != 'pet or other monster': ran += 1
                    if kmode == 'melee':
                        hits += 1; kinds['melee with a weapon (or unknown)' if weapon_at(wield, l[0]) != 'bare hands' else 'bare-handed melee'] += 1
                    turns.add(l[0]); first_att = first_att if first_att is not None else l[0]
                    continue
                if first_att is None:
                    first_xl, first_d = l[3], l[1]; first_kind = 'melee' if kind in ('melee', 'kick') else 'pet' if kind == 'pet or other monster' else 'ranged'
                if kind in ('melee', 'kick'): mel += 1
                elif kind != 'pet or other monster': ran += 1
                if kind == 'melee':
                    kinds['bare-handed melee' if weapon_at(wield, l[0]) == 'bare hands' else 'melee with a weapon (or unknown)'] += 1
                else:
                    kinds[kind] += 1
                if hit: hits += 1
                else: misses += 1
                turns.add(l[0]); first_att = first_att if first_att is not None else l[0]
            wp = weapon_at(wield, kill_t) if (hero_kill and kmode == 'melee') else None
            out.append(dict(name=g['name'], kind=g['kind'], hero_kill=hero_kill, kill_t=kill_t, theft_t=theft_t, first_theft=(theft_t is not None and (kill_t is None or theft_t <= kill_t)),
                            woke_before_end=woke is not None, hits=hits, misses=misses, volleys=len(turns), kinds=dict(kinds), kmode=kmode, weapon=wp, artifact=art,
                            attacked=bool(turns), xl=first_xl, dl=first_d, first_kind=first_kind, mel=mel, ran=ran, first_att=first_att))
    return out


def section8(C, games):
    R8 = {}
    chases = {c: [x for g in gs for x in nymph_chases(g)] for c, gs in C.items()}
    for c in chases:
        for x in chases[c]:
            x['asleep'] = x['hero_kill'] and not x['first_theft'] and not x['woke_before_end']
    def dist(xs, key):
        n = len(xs)
        v = [x[key] for x in xs]
        def q(p): return sorted(v)[int(p * (len(v) - 1))] if v else None
        return dict(n=n, median=med(v), q1=q(.25), q3=q(.75), one=sum(1 for a in v if a == 1), two=sum(1 for a in v if a == 2), three=sum(1 for a in v if a == 3), four_plus=sum(1 for a in v if a >= 4))
    for c, xs in chases.items():
        r = {}
        groups = collections.OrderedDict([
            ('asleep: killed by the hero, no wake or theft line first', [x for x in xs if x['asleep']]),
            ('woke: killed by the hero after a wake line, no theft first', [x for x in xs if x['hero_kill'] and not x['first_theft'] and x['woke_before_end']]),
            ('killed by the hero after she stole', [x for x in xs if x['hero_kill'] and x['first_theft']]),
            ('all nymph kills by the hero', [x for x in xs if x['hero_kill']])])
        for name, g_ in groups.items():
            kc = collections.Counter(); weap = collections.Counter(); modes = collections.Counter()
            for x in g_:
                for k, v in x['kinds'].items(): kc[k] += v
                modes[x['kmode']] += 1
                if x['weapon']: weap[x['weapon']] += 1
            tot = sum(kc.values())
            row = dict(n=len(g_), attack_lines_by_kind=dict(kc.most_common()), attack_share_by_kind={k: round(100.0 * v / tot, 1) for k, v in kc.most_common()} if tot else {},
                       kill_mode=dict(modes.most_common()), hits=dist(g_, 'hits'), volleys=dist(g_, 'volleys'),
                       misses_before_kill=dict(total=sum(x['misses'] for x in g_), chases_with_a_miss=sum(1 for x in g_ if x['misses'])),
                       artifact_line_seen=sum(1 for x in g_ if x['artifact']), weapons_wielded_for_melee_kills=dict(weap.most_common(14)),
                       single_hit_or_volley=pct(sum(1 for x in g_ if x['volleys'] <= 1), len(g_)))
            mm = [x for x in g_ if x['kmode'] == 'melee']; rr = [x for x in g_ if x['kmode'] not in (None, 'melee')]
            row['melee_kills'] = dist(mm, 'hits'); row['ranged_or_other_kills'] = dist(rr, 'hits')
            row['kill_mode_hits'] = {m: dist([x for x in g_ if x['kmode'] == m], 'hits') for m in set(x['kmode'] for x in g_ if x['kmode'])}
            r[name] = row
        # hits delivered when the encounter ended, by outcome
        hz = {}
        for h in ('0', '1', '2', '3', '4+'):
            sel = [x for x in xs if x['attacked'] or True]
            def hh(x): return str(x['hits']) if x['hits'] < 4 else '4+'
            ks = [x for x in xs if x['hero_kill'] and not x['first_theft'] and hh(x) == h]
            ts = [x for x in xs if x['first_theft'] and hh(x) == h]
            hz[h] = dict(kills_no_theft=len(ks), thefts_first=len(ts), share_theft=pct(len(ts), len(ks) + len(ts)))
        r['hits_before_end_by_outcome'] = hz
        r['encounters'] = len(xs)
        R8[c] = r
    return R8


def p_one_hit(level, dmg_fn):
    """chance one hit does at least the monster's hit points (hp = level d8), dmg_fn = list of (damage, probability)"""
    hp = {0: 1.0}
    for _ in range(level):
        nh = collections.defaultdict(float)
        for v, p in hp.items():
            for f in range(1, 9): nh[v + f] += p / 8.0
        hp = nh
    return sum(p * sum(q for d, q in dmg_fn if d >= v) for v, p in hp.items())


def dice(n, sides, bonus=0):
    dist = {0: 1.0}
    for _ in range(n):
        nd = collections.defaultdict(float)
        for v, p in dist.items():
            for f in range(1, sides + 1): nd[v + f] += p / sides
        dist = nd
    return [(v + bonus, p) for v, p in dist.items()]


XL_BANDS = [('XL 1-4', 1, 4), ('XL 5-8', 5, 8), ('XL 9-13', 9, 13), ('XL 14+', 14, 99)]
DL_BANDS = [('Dlvl 1-4', 1, 4), ('Dlvl 5-9', 5, 9), ('Dlvl 10+', 10, 99)]


def section9(C):
    out = {}
    chases = {c: [x for g in gs for x in nymph_chases(g)] for c, gs in C.items()}
    for c in chases:
        for x in chases[c]:
            x['asleep'] = x['hero_kill'] and not x['first_theft'] and not x['woke_before_end']
    def dist(v):
        s_ = sorted(v)
        return dict(n=len(v), median=med(v), q1=s_[int(.25 * (len(s_) - 1))] if s_ else None, q3=s_[int(.75 * (len(s_) - 1))] if s_ else None,
                    one=pct(sum(1 for a in v if a == 1), len(v)), two=pct(sum(1 for a in v if a == 2), len(v)), three=pct(sum(1 for a in v if a == 3), len(v)), four_plus=pct(sum(1 for a in v if a >= 4), len(v)))
    def stratum(xs):
        k = [x for x in xs if x['hero_kill'] and not x['first_theft']]
        att = [x for x in xs if x['attacked'] and x['first_kind'] in ('melee', 'ranged') and (x['theft_t'] is None or x['theft_t'] >= x['first_att'])]   # she had not stolen before the first blow
        tot = sum(sum(x['kinds'].values()) for x in k)
        kinds = collections.Counter()
        for x in k:
            for a, v in x['kinds'].items(): kinds[a] += v
        def mix(x): return 'melee only' if x['mel'] and not x['ran'] else 'ranged only' if x['ran'] and not x['mel'] else 'mixed' if x['mel'] and x['ran'] else 'other'
        hq = {m: dist([x['hits'] for x in k if mix(x) == m]) for m in ('melee only', 'ranged only', 'mixed')}
        r = dict(stole_before_first_attack=sum(1 for x in xs if x['attacked'] and x['theft_t'] is not None and x['theft_t'] < x['first_att']), encounters_attacked=len(att), kills_before_theft=len(k), asleep_share=pct(sum(1 for x in k if x['asleep']), len(k)), woke_share_of_kills=pct(sum(1 for x in k if x['woke_before_end']), len(k)),
                 hits_to_kill=dist([x['hits'] for x in k]), one_hit_share=pct(sum(1 for x in k if x['hits'] == 1), len(k)), one_volley_share=pct(sum(1 for x in k if x['volleys'] <= 1), len(k)),
                 attack_mix={a: round(100.0 * v / tot, 1) for a, v in kinds.most_common()} if tot else {}, hits_by_mix=hq,
                 asleep_hits=dist([x['hits'] for x in k if x['asleep']]), woke_hits=dist([x['hits'] for x in k if x['woke_before_end']]))
        for fk in ('melee', 'ranged'):
            f = [x for x in att if x['first_kind'] == fk]
            r['first_attack_' + fk] = dict(n=len(f), stole_before_kill=pct(sum(1 for x in f if x['first_theft']), len(f)), killed_no_theft=pct(sum(1 for x in f if x['hero_kill'] and not x['first_theft']), len(f)))
        rr = [x for x in att if x['woke_before_end'] and x['ran'] >= 2]
        r['woke_and_2plus_ranged'] = dict(n=len(rr), killed_no_theft=pct(sum(1 for x in rr if x['hero_kill'] and not x['first_theft']), len(rr)), stole_first=pct(sum(1 for x in rr if x['first_theft']), len(rr)),
                                          hits_median=med([x['hits'] for x in rr if x['hero_kill'] and not x['first_theft']]))
        return r
    for c, xs in chases.items():
        out[c] = dict(by_xl={n: stratum([x for x in xs if x['xl'] is not None and lo <= x['xl'] <= hi]) for n, lo, hi in XL_BANDS},
                      by_dlvl={n: stratum([x for x in xs if x['dl'] is not None and lo <= x['dl'] <= hi]) for n, lo, hi in DL_BANDS})
    # the C rule: one-hit chance by monster level and damage
    chance = {}
    for lvl in (2, 3, 4):
        chance['monster level %d (%dd8 hp, mean %.1f)' % (lvl, lvl, 4.5 * lvl)] = {
            'd4+1': round(100 * p_one_hit(lvl, dice(1, 4, 1)), 1), 'd6+1': round(100 * p_one_hit(lvl, dice(1, 6, 1)), 1), 'd8': round(100 * p_one_hit(lvl, dice(1, 8)), 1),
            'd8+2': round(100 * p_one_hit(lvl, dice(1, 8, 2)), 1), 'd8+4': round(100 * p_one_hit(lvl, dice(1, 8, 4)), 1), '2d6+2': round(100 * p_one_hit(lvl, dice(2, 6, 2)), 1)}
    out['one_hit_chance_percent'] = chance
    return out


# ------------------------------------------------------------------ analysis
def analyze(inf, outj, outm):
    D = json.load(open(inf))
    games = [g for g in D['games'] if g['kind'] == 'strong' or not g['capped']]
    for g in games:
        g['inc'] = build(g)
    C = collections.OrderedDict([('strong', [g for g in games if g['kind'] == 'strong']), ('ordinary', [g for g in games if g['kind'] == 'ordinary'])])
    R = collections.OrderedDict()
    cohort_info = {c: dict(games=len(gs), accounts=len({g['name'] for g in gs}), recorded_turns=sum(g['observed'] for g in gs), game_turns=sum(g['turns'] for g in gs),
                           median_game_turns=med([g['turns'] for g in gs])) for c, gs in C.items()}
    R['cohorts'] = cohort_info
    R['excluded'] = D['excluded']
    TYPES = [('nymph', 'nymph (water, wood, mountain)'), ('monkey', 'monkey or ape'), ('leprechaun', 'leprechaun (gold)'), ('unknown', 'unseen thief ("It"/"Something")')]

    # ---------------- Q1: theft per game by type
    q1 = {}
    for ty, label in TYPES:
        row = {}
        for c, gs in C.items():
            cnt_inc = lambda g, ty=ty: sum(1 for i in g['inc'] if i['type'] == ty)
            cnt_items = lambda g, ty=ty: sum(i['n'] for i in g['inc'] if i['type'] == ty)
            sh = game_share(gs, lambda g: cnt_inc(g) > 0)
            m, k = median_among(gs, cnt_inc)
            mi, _ = median_among(gs, cnt_items)
            obs = sum(g['observed'] for g in gs)
            rate = boot_rate(gs, [cnt_inc(g) for g in gs])
            row[c] = dict(share=sh, median_incidents_among_with=m, median_items_among_with=mi, incidents=sum(cnt_inc(g) for g in gs), theft_lines=sum(cnt_items(g) for g in gs),
                          per_10k_recorded_turns=rate, max_incidents=max(cnt_inc(g) for g in gs))
        row['verdict_share'] = verdict_share(row['strong']['share'], row['ordinary']['share'])
        r1, r2 = row['strong']['per_10k_recorded_turns'], row['ordinary']['per_10k_recorded_turns']
        row['verdict_rate'] = 'no data' if not r1 or not r2 else ('strong lower' if r1[2] < r2[1] else 'strong higher' if r2[2] < r1[1] else 'NOT DIFFERENT')
        q1[ty] = row
    anyt = {}
    for c, gs in C.items():
        anyt[c] = dict(share=game_share(gs, lambda g: any(i['type'] in ('nymph', 'monkey', 'leprechaun') for i in g['inc'])),
                       median_incidents=median_among(gs, lambda g: sum(1 for i in g['inc']))[0])
    q1['any'] = anyt
    q1['any']['verdict_share'] = verdict_share(anyt['strong']['share'], anyt['ordinary']['share'])
    R['q1_per_game'] = q1

    # what is taken: item theft lines of nymphs and monkeys
    taken = {}
    for c, gs in C.items():
        cnt = collections.Counter(); slot = collections.Counter(); val = []; cursed = bk = 0; total = 0
        names = collections.Counter(); byty = collections.defaultdict(collections.Counter)
        for g in gs:
            for i in g['inc']:
                if i['type'] not in ('nymph', 'monkey', 'unknown'): continue
                for it in i['items']:
                    ca, sl = cat_slot(it)
                    cnt[ca] += 1; byty[i['type']][ca] += 1
                    if sl: slot[sl] += 1
                    total += 1
                    if re.search(r'\bcursed\b', it) and 'uncursed' not in it: cursed += 1
                    if re.search(r'\b(?:uncursed|blessed|cursed)\b', it): bk += 1
                    if VALUE.search(it): val.append(it)
                    names[core(it) or it] += 1
        taken[c] = dict(items=total, by_category=dict(cnt.most_common()), by_category_by_thief={k: dict(v.most_common()) for k, v in byty.items()}, armor_by_slot=dict(slot.most_common()),
                        with_known_buc=bk, cursed=cursed, valuable_named=len(val), valuable_examples=val[:25], most_common_items=names.most_common(25))
    R['q1_taken'] = taken
    # leprechaun
    # armor removal by seduction (the line before 'stole'/'steals')
    sed = {}
    for c, gs in C.items():
        n_sed = n_gl = 0
        slots = collections.Counter()
        for g in gs:
            for t, d, b, x in g['mentions']:
                m = re.search(r'(?:seduces you and (?:you )?(?:take off|start taking off|continue taking off|helps you to take off)|You gladly (?:hand over|start removing|continue removing|let her take)) your (.+?)\.?$', x)
                if m:
                    n_sed += 1; slots[m.group(1)] += 1
                elif re.search(r'seduces you|charms you', x):
                    n_gl += 1
        sed[c] = dict(armor_removals=n_sed, seduction_lines=n_gl, slots=dict(slots.most_common(12)))
    R['q1_seduction'] = sed
    # foocubi
    foo = {}
    for c, gs in C.items():
        enc = lambda g: sum(1 for t, d, b, x in g['mentions'] if 'very attracted' in x)
        foo[c] = dict(share=game_share(gs, lambda g: enc(g) > 0), encounters=sum(enc(g) for g in gs),
                      time_stands_still=sum(1 for g in gs for t, d, b, x in g['mentions'] if 'Time stands still' in x),
                      gold_taken=sum(1 for g in gs for t, d, b, x in g['mentions'] if 'services rendered' in x),
                      ring_taken=sum(1 for g in gs for t, d, b, x in g['mentions'] if 'and takes it' in x),
                      undress=sum(1 for g in gs for t, d, b, x in g['mentions'] if 'helping you undress' in x))
    R['q1_foocubus'] = foo

    # ---------------- Q2: aftermath
    q2 = {}
    for ty, label in TYPES[:3]:
        row = {}
        for c, gs in C.items():
            items = [(g['name'], i) for g in gs for i in g['inc'] if i['type'] == ty]
            def rr(f):
                return boot_ratio([(a, 1 if f(i) else 0, 1) for a, i in items])
            r = dict(incidents=len(items))
            r['killed_by_hero'] = rr(lambda i: i['killed'] == 'hero')
            r['killed_by_other'] = rr(lambda i: i['killed'] == 'other')
            r['killed_any'] = rr(lambda i: i['killed'] is not None)
            r['escaped_or_unresolved'] = rr(lambda i: i['killed'] is None)
            r['gave_up_left_level_100'] = rr(lambda i: i['gave_up'])
            r['fights_on_within_2_turns'] = rr(lambda i: i['fights_on'])
            r['recovered_of_all'] = rr(lambda i: i['recovered'])
            killed = [(a, i) for a, i in items if i['killed'] is not None]
            r['recovered_of_killed'] = boot_ratio([(a, 1 if i['recovered'] else 0, 1) for a, i in killed])
            r['kill_method'] = dict(collections.Counter(i.get('kill_method') for a, i in killed))
            tks = [i['tk'] - i['t0'] for a, i in killed]
            r['median_turns_to_kill'] = med(tks)
            r['kill_delay'] = {b: rr(lambda i, b=b: i['kill_delay'] == b) for b in ('<=3', '4-30', '31-100', '101-300')}
            r['stolen_from_again_same_level'] = rr(lambda i: i['again'])
            r['no_teleport_message'] = rr(lambda i: i['no_tele'])
            r['seen_to_vanish'] = rr(lambda i: i['vanished'])
            r['thief_zaps_stolen_wand'] = rr(lambda i: i['thief_zaps'])
            row[c] = r
        q2[ty] = row
        q2[ty]['verdict'] = {k: verdict(row['strong'][k], row['ordinary'][k]) for k in ('killed_any', 'killed_by_hero', 'gave_up_left_level_100', 'fights_on_within_2_turns', 'recovered_of_all', 'recovered_of_killed')}
    R['q2_aftermath'] = q2
    # nymph kill split by whether she could teleport
    nt = {}
    for c, gs in C.items():
        its = [(g['name'], i) for g in gs for i in g['inc'] if i['type'] == 'nymph']
        nt[c] = dict(no_tele=boot_ratio([(a, 1 if i['killed'] else 0, 1) for a, i in its if i['no_tele']]), teleports=boot_ratio([(a, 1 if i['killed'] else 0, 1) for a, i in its if not i['no_tele']]),
                     recovered_no_tele=boot_ratio([(a, 1 if i['recovered'] else 0, 1) for a, i in its if i['no_tele']]), recovered_teleports=boot_ratio([(a, 1 if i['recovered'] else 0, 1) for a, i in its if not i['no_tele']]))
    R['q2_nymph_by_teleport'] = nt
    # by item taken: recovery of valuable stolen items
    # ---------------- Q3: techniques
    techs = [('blindfold_on', 'put on a blindfold or towel'), ('blind_status', 'blind at any point (Blind status, not blind when she stole)'), ('detect_mon', 'monster detection ("You sense the presence of monsters")'),
             ('detect_obj', 'object detection ("You detect the presence of objects")'), ('throw_hit', 'threw or fired something that hit or missed her'), ('ray_zap', 'ray or bolt hit or missed her'),
             ('pet_hit', 'a pet or other monster attacked her ("The kitten bites the nymph")'), ('spell_menu', 'opened the spell menu'), ('zap_prompt', 'zap prompt'), ('read_prompt', 'read prompt'),
             ('elbereth', 'engraved Elbereth'), ('dig', 'dug'), ('left_level', 'left the level within 100 turns')]
    q3 = {}
    for ty in ('nymph', 'monkey', 'leprechaun'):
        t3 = {}
        for tk, label in techs:
            row = {}
            for c, gs in C.items():
                its = [(g['name'], i) for g in gs for i in g['inc'] if i['type'] == ty]
                gs_with = [g for g in gs if any(i['type'] == ty for i in g['inc'])]
                row[c] = dict(share_of_incidents=boot_ratio([(a, 1 if i['tech'][tk] else 0, 1) for a, i in its]),
                              share_of_games_with_theft=game_share(gs_with, lambda g, tk=tk: any(i['tech'][tk] for i in g['inc'] if i['type'] == ty)),
                              recovered_given_tech=boot_ratio([(a, 1 if i['recovered'] else 0, 1) for a, i in its if i['tech'][tk]]),
                              recovered_given_no_tech=boot_ratio([(a, 1 if i['recovered'] else 0, 1) for a, i in its if not i['tech'][tk]]),
                              killed_given_tech=boot_ratio([(a, 1 if i['killed'] else 0, 1) for a, i in its if i['tech'][tk]]),
                              share_of_recoveries=boot_ratio([(a, 1 if i['tech'][tk] else 0, 1) for a, i in its if i['recovered']]))
            t3[tk] = row
        q3[ty] = t3
    R['q3_techniques'] = q3
    R['q3_labels'] = dict(techs)
    # control: share of recorded 300-turn bins (40+ messages) holding the technique, in the same games
    exp = {}
    for c, gs in C.items():
        e = {}
        for k, name in (('blindfold_on', 'blindfold_on'), ('blind_on', 'blind_status'), ('elbereth', 'elbereth'), ('throw', 'throw_hit'), ('zap', 'zap_prompt'), ('read', 'read_prompt'),
                        ('spell', 'spell_menu'), ('detect_mon', 'detect_mon'), ('detect_obj', 'detect_obj'), ('dig', 'dig')):
            e[name] = boot_ratio([(g['name'], g['ctrl']['tbins'].get(k, 0), g['ctrl']['bins']) for g in gs])
        exp[c] = e
    R['q3_base_rates'] = exp
    # recovery by kill method (all thief types except leprechaun)
    km = {}
    for c, gs in C.items():
        its = [(g['name'], i) for g in gs for i in g['inc'] if i['type'] in ('nymph', 'monkey') and i['killed']]
        km[c] = {m: boot_ratio([(a, 1 if i['recovered'] else 0, 1) for a, i in its if i.get('kill_method') == m]) for m in ('melee', 'ranged', 'other')}
    R['q3_recovery_by_kill_method'] = km
    # all cohorts pooled: what share of recoveries followed which technique
    pooled = {}
    for ty in ('nymph', 'monkey', 'leprechaun'):
        its = [i for g in games for i in g['inc'] if i['type'] == ty]
        rec = [i for i in its if i['recovered']]
        pooled[ty] = dict(incidents=len(its), recoveries=len(rec), killed=sum(1 for i in its if i['killed']),
                          recoveries_by_kill_method=dict(collections.Counter(i.get('kill_method') for i in rec)),
                          recoveries_with_technique={tk: sum(1 for i in rec if i['tech'][tk]) for tk, _ in techs},
                          recoveries_with_no_listed_technique=sum(1 for i in rec if not any(i['tech'][tk] for tk, _ in techs if tk != 'left_level')))
    R['q3_pooled_recoveries'] = pooled

    rk = {}
    for ty in ('nymph', 'monkey', 'both'):
        its = [i for g in games for i in g['inc'] if (i['type'] in ('nymph', 'monkey') if ty == 'both' else i['type'] == ty)]
        base = [i for i in its if i['killed'] is not None]
        rows = []
        for tk, label in techs:
            u = [i for i in its if i['tech'][tk]]
            n_ = [i for i in its if not i['tech'][tk]]
            rows.append(dict(tech=tk, label=label, used=len(u), recovered_used=sum(1 for i in u if i['recovered']), killed_used=sum(1 for i in u if i['killed']),
                             recovered_not_used=sum(1 for i in n_ if i['recovered']), not_used=len(n_),
                             pct_recovered_used=pct(sum(1 for i in u if i['recovered']), len(u)), pct_recovered_not_used=pct(sum(1 for i in n_ if i['recovered']), len(n_)),
                             pct_of_recoveries=pct(sum(1 for i in its if i['recovered'] and i['tech'][tk]), sum(1 for i in its if i['recovered']))))
        none = [i for i in its if i['recovered'] and not any(i['tech'][tk] for tk, _ in techs if tk not in ('left_level', 'pet_hit'))]
        rk[ty] = dict(incidents=len(its), recoveries=sum(1 for i in its if i['recovered']), rows=sorted(rows, key=lambda r: -(r['pct_recovered_used'] or 0)),
                      recoveries_by_kill_method=dict(collections.Counter(i.get('kill_method') for i in its if i['recovered'])),
                      recoveries_plain_melee_no_technique=len(none))
    R['q3_ranked_pooled'] = rk

    # ---------------- Q4: prevention (encounters from the mention lists)
    NY = re.compile(r'nymph')
    BAD = re.compile(r'corpse|statue|figurine|egg|tin of|for sale|mirror|potion|called|named')
    enc = {}
    for c, gs in C.items():
        rows = []
        for g in gs:
            by = collections.defaultdict(list)
            for t, d, b, x in g['mentions']:
                if NY.search(x) and not BAD.search(x):
                    by[d].append((t, x))
            for d, ls in by.items():
                ls.sort()
                cl = []
                for t, x in ls:
                    if cl and t - cl[-1][-1][0] <= 100: cl[-1].append((t, x))
                    else: cl.append([(t, x)])
                for k in cl:
                    th = [t for t, x in k if re.search(r' stole | steals ', x) and ' from ' not in x]
                    hk = [t for t, x in k if re.match(r'^You (?:kill|destroy) ', x)]
                    ok_ = [t for t, x in k if re.search(r'is killed|is destroyed|dies', x)]
                    hit = [t for t, x in k if re.match(r'^The [\w\- ,\']+ (?:hits|misses) the .*nymph', x) and ' nymph ' not in x.split(' hits ')[0] + ' ']
                    seduced = any(re.search(r'seduces you|charms you', x) for t, x in k)
                    woke = any('wakes up' in x for t, x in k)
                    rows.append(dict(name=g['name'], t0=k[0][0], theft=min(th) if th else None, hk=min(hk) if hk else None, ok=min(ok_) if ok_ else None, hit=hit, woke=woke, n=len(k),
                                     seduced=seduced, first_line=k[0][1][:80]))
        # classify
        cls = collections.Counter()
        for r in rows:
            kill = min([t for t in (r['hk'], r['ok']) if t is not None], default=None)
            if r['theft'] is None:
                r['cls'] = 'killed_no_theft_hero' if r['hk'] is not None else 'killed_no_theft_other' if r['ok'] is not None else 'no_theft_no_kill'
            else:
                r['cls'] = 'theft_then_killed' if kill is not None and kill >= r['theft'] else 'theft_not_killed' if kill is None else 'killed_then_theft'
            cls[r['cls']] += 1
        enc[c] = dict(encounters=len(rows), classes=dict(cls), rows=rows)
    R['q4_encounters'] = {c: {k: v for k, v in e.items() if k != 'rows'} for c, e in enc.items()}
    q4 = {}
    for c, e in enc.items():
        rows = e['rows']
        r = {}
        r['theft'] = boot_ratio([(x['name'], 1 if x['theft'] is not None else 0, 1) for x in rows])
        r['hero_killed_no_theft'] = boot_ratio([(x['name'], 1 if x['cls'] == 'killed_no_theft_hero' else 0, 1) for x in rows])
        r['other_killed_no_theft'] = boot_ratio([(x['name'], 1 if x['cls'] == 'killed_no_theft_other' else 0, 1) for x in rows])
        r['no_theft_no_kill'] = boot_ratio([(x['name'], 1 if x['cls'] == 'no_theft_no_kill' else 0, 1) for x in rows])
        r['theft_then_killed'] = boot_ratio([(x['name'], 1 if x['cls'] == 'theft_then_killed' else 0, 1) for x in rows])
        r['theft_not_killed'] = boot_ratio([(x['name'], 1 if x['cls'] == 'theft_not_killed' else 0, 1) for x in rows])
        hk = [x for x in rows if x['cls'] == 'killed_no_theft_hero']
        r['hero_kill_ranged_first'] = boot_ratio([(x['name'], 1 if x['hit'] else 0, 1) for x in hk])
        r['hero_kill_no_wake_line'] = boot_ratio([(x['name'], 1 if not x['woke'] else 0, 1) for x in hk])
        r['hero_kill_one_line'] = boot_ratio([(x['name'], 1 if x['n'] <= 2 else 0, 1) for x in hk])
        q4[c] = r
    R['q4_prevention'] = q4
    R['q4_prevention_verdict'] = {k: verdict(q4['strong'][k], q4['ordinary'][k]) for k in q4['strong']}
    # leprechaun hits without a purse line
    lep = {}
    for c, gs in C.items():
        hits = purse = 0
        gs_nohit = 0
        per = []
        for g in gs:
            m = [(t, x) for t, d, b, x in g['mentions'] if 'leprechaun' in x or 'purse feels lighter' in x or 'snatches some gold' in x]
            h = p = 0
            for k, (t, x) in enumerate(m):
                if re.search(r'leprechaun (?:hits|bites)\b', x) and not re.search(r'purse', x) or re.search(r'leprechaun hits!\s*$', x):
                    h += 1
                    if any(('purse feels lighter' in y or 'snatches' in y) and 0 <= u - t <= 1 for u, y in m[k:k + 3]):
                        p += 1
            hits += h; purse += p
            per.append((g['name'], p, h))
        lep[c] = dict(hits=hits, hits_followed_by_purse_line=purse, hits_with_no_purse_line=hits - purse, share_with_no_purse=boot_ratio([(a, h - p, h) for a, p, h in per]))
        lep[c]['games_with_hit'] = sum(1 for a, p, h in per if h)
    R['q4_leprechaun_hits'] = lep
    # first theft timing
    ft = {}
    for c, gs in C.items():
        row = {}
        for ty in ('any', 'nymph', 'monkey', 'leprechaun'):
            firsts = []
            for g in gs:
                its = [i for i in g['inc'] if (ty == 'any' and i['type'] in ('nymph', 'monkey', 'leprechaun')) or i['type'] == ty]
                if its:
                    f = min(its, key=lambda i: i['t0'])
                    firsts.append(f)
            dl = [f['d'] for f in firsts if f['d'] is not None]; xl = [f['xl'] for f in firsts if f['xl'] is not None]; tt = [f['t0'] for f in firsts]
            q = lambda v, p_: sorted(v)[int(p_ * (len(v) - 1))] if v else None
            row[ty] = dict(games=len(firsts), dlvl_median=med(dl), dlvl_q1_q3=[q(dl, .25), q(dl, .75)], xl_median=med(xl), xl_q1_q3=[q(xl, .25), q(xl, .75)], turn_median=med(tt), turn_q1_q3=[q(tt, .25), q(tt, .75)])
        ft[c] = row
    R['q4_first_theft'] = ft

    # ---------------- Q5: does recovering matter (ascender dumplogs)
    asc = [g for g in C['strong'] if g['group'] == 'ascended' and g.get('inv')]
    rows = []
    for g in asc:
        inv = g['inv']
        for i in g['inc']:
            if i['type'] not in ('nymph', 'monkey'): continue
            for it in i['items']:
                ca, sl = cat_slot(it)
                if ca in ('food', 'scroll', 'potion', 'gem', 'other'): continue
                if core(it) in GENERIC: continue
                have = any(same_item(it, l[4:] if re.match(r'^[A-Za-z] - ', l) else l) for l in inv)
                rows.append(dict(item=it[:70], cat=ca, slot=sl, recovered=(it in i['recovered_items']), killed=bool(i['killed']), in_final=have, valuable=bool(VALUE.search(it))))
    def share(rs, f):
        return dict(num=sum(1 for r in rs if f(r)), den=len(rs))
    q5 = dict(ascender_games_with_dumplog=len(asc), stolen_items_considered=len(rows),
              recovered=dict(n=sum(1 for r in rows if r['recovered']), in_final=share([r for r in rows if r['recovered']], lambda r: r['in_final'])),
              not_recovered=dict(n=sum(1 for r in rows if not r['recovered']), in_final=share([r for r in rows if not r['recovered']], lambda r: r['in_final'])),
              valuable_recovered=share([r for r in rows if r['valuable'] and r['recovered']], lambda r: r['in_final']),
              valuable_not_recovered=share([r for r in rows if r['valuable'] and not r['recovered']], lambda r: r['in_final']),
              by_category={ca: dict(items=sum(1 for r in rows if r['cat'] == ca), recovered=sum(1 for r in rows if r['cat'] == ca and r['recovered']),
                                    in_final_recovered=sum(1 for r in rows if r['cat'] == ca and r['recovered'] and r['in_final']), in_final_not_recovered=sum(1 for r in rows if r['cat'] == ca and not r['recovered'] and r['in_final']))
                           for ca in sorted({r['cat'] for r in rows})},
              examples_not_recovered_in_final=[r['item'] for r in rows if not r['recovered'] and r['in_final']][:12],
              examples_valuable_lost=[r['item'] for r in rows if r['valuable'] and not r['recovered'] and not r['in_final']][:12])
    # gold: ascenders who had a leprechaun theft, final gold in dumplog? (not parsed) -> not answered
    R['q5_final_inventory'] = q5

    # ---------------- Q6: combinations (nymph and monkey incidents; chases where she was not hit in melee within 3 turns)
    def cell(i):
        t = i['tech']
        b = t['blind_status'] or t['blindfold_on']; r = t['throw_hit'] or t['ray_zap']; pe = t['pet_hit']
        return ' + '.join(n for n, f in (('blind', b), ('ranged', r), ('pet', pe)) if f) or 'none'
    CELLS = ['none', 'blind', 'ranged', 'pet', 'blind + ranged', 'pet + ranged', 'blind + pet', 'blind + ranged + pet']
    q6 = {}
    for scope, cond in (('not hit in melee within 3 turns', lambda i: not i['fights3']), ('all incidents', lambda i: True)):
        sc = {}
        for cname, gs in list(C.items()) + [('pooled', games)]:
            its = [(g['name'], i) for g in gs for i in g['inc'] if i['type'] in ('nymph', 'monkey') and cond(i)]
            def row(sel):
                x = [(a, i) for a, i in sel]
                drops = [i['hp_drop'] for a, i in x if i['hp_drop'] is not None]
                return dict(n=len(x), games=len({id(i) and a for a, i in x}),
                            recovered=boot_ratio([(a, 1 if i['recovered'] else 0, 1) for a, i in x]), killed=boot_ratio([(a, 1 if i['killed'] else 0, 1) for a, i in x]),
                            further_theft_share=boot_ratio([(a, 1 if i['further_incidents'] else 0, 1) for a, i in x]),
                            further_thefts_per_chase=round(sum(i['further_lines'] for a, i in x) / len(x), 2) if x else None,
                            median_hp_drop_share_of_max=med(drops), other_monster_adjacent=boot_ratio([(a, 1 if i['other_fight'] else 0, 1) for a, i in x]))
            cells = {k: row([(a, i) for a, i in its if cell(i) == k]) for k in CELLS}
            cells['any single technique'] = row([(a, i) for a, i in its if cell(i) in ('blind', 'ranged', 'pet')])
            cells['any two or three'] = row([(a, i) for a, i in its if cell(i).count('+') >= 1])
            cells['all incidents'] = row(its)
            sc[cname] = cells
        q6[scope] = sc
    R['q6_combinations'] = q6
    # ---------------- Q7: leprechaun gold by amount
    BANDS = [('under 100', 1, 99), ('100 to 499', 100, 499), ('500 to 1,999', 500, 1999), ('2,000 and up', 2000, 10 ** 9)]
    q7 = {}
    for cname, gs in C.items():
        its = [(g['name'], i) for g in gs for i in g['inc'] if i['type'] == 'leprechaun']
        known = [(a, i) for a, i in its if i['gold_stolen']]
        r = dict(incidents=len(its), amount_readable=len(known), median_stolen=med([i['gold_stolen'] for a, i in known]), total_stolen=sum(i['gold_stolen'] for a, i in known),
                 total_recovered=sum(i['gold_back'] or 0 for a, i in known))
        r['share_of_gold_recovered'] = pct(r['total_recovered'], r['total_stolen'])
        bands = {}
        for name, lo, hi in BANDS:
            x = [(a, i) for a, i in known if lo <= i['gold_stolen'] <= hi]
            bands[name] = dict(n=len(x), pursued=boot_ratio([(a, 1 if i['pursued'] else 0, 1) for a, i in x]), adjacent_again=boot_ratio([(a, 1 if i['adjacent_later'] else 0, 1) for a, i in x]),
                               killed=boot_ratio([(a, 1 if i['killed'] else 0, 1) for a, i in x]), recovered=boot_ratio([(a, 1 if i['recovered'] else 0, 1) for a, i in x]),
                               gold_stolen=sum(i['gold_stolen'] for a, i in x), gold_back=sum(i['gold_back'] or 0 for a, i in x),
                               share_of_gold_recovered=pct(sum(i['gold_back'] or 0 for a, i in x), sum(i['gold_stolen'] for a, i in x)))
        r['bands'] = bands
        q7[cname] = r
    R['q7_leprechaun_amount'] = q7

    R['q8_nymph_kills'] = section8(C, games)
    R['q9_by_experience'] = section9(C)

    # ---------------- verbatim examples
    ex = collections.OrderedDict()
    for ty in ('nymph', 'monkey', 'leprechaun'):
        ex[ty] = dict(steal=[], kill=[])
    seen = set()
    for g in games:
        for t in g['thefts']:
            ty = thief_type(t)
            if ty in ex and len(ex[ty]['steal']) < 6 and t['x'] not in seen:
                seen.add(t['x']); ex[ty]['steal'].append(t['x'])
    R['examples'] = ex
    json.dump(R, open(outj, 'w'), indent=1, default=str)
    write_md(R, outm)
    print('wrote', outj, outm)


# ------------------------------------------------------------------ markdown
def write_md(R, outm):
    L = []
    P = L.append
    ci = R['cohorts']
    P('# Theft: nymphs, monkeys, leprechauns and foocubi, strong against ordinary players\n')
    P('Tool: `tools/theft_scan.py` (scan on minisforum, `analyze` here; analysis in `tools/theft_analysis.py`). Cohorts, de-duplication and message reading as `tools/luckevents_scan.py`: strong = ascended and near-ascended games of 1,000+ turns, ordinary = the ordinary cohort, accounts over the book caps left out, curses re-displays within 30 turns dropped. Recordings are partial, so every count is a lower bound; a message window may show a line a few turns late. Intervals are 5th to 95th percentile of account resamples; NOT DIFFERENT where they overlap.\n')
    for c, v in ci.items():
        P('- %s: %d games, %d accounts, %d recorded turns of %d, median game %d turns' % (c, v['games'], v['accounts'], v['recorded_turns'], v['game_turns'], v['median_game_turns']))
    P('\nExcluded while building the cohort: %s.\n' % R['excluded'])
    P('Definitions. Theft line: "X stole Y." or "X steals Y!" (nymph, monkey, ape; "She stole" resolved to the nymph named just before), "Your purse feels lighter." (leprechaun). Incident: theft lines by one thief type on one level within %d turns of each other. Aftermath window: %d turns from the first theft line, same level for kills. Thief killed: "You kill/destroy the <thief>" (hero) or "The <thief> is killed" (a pet or another monster). Recovered: after her death an item with the same name is picked up (a "x - item" line outside an inventory menu) within %d turns. Gave up: left the level within %d turns with no kill. Fights on: hero attack message on her within 2 turns after the theft line.\n' % (GAP, AFTER, RECOVER, GAVE_UP))
    # Q1
    P('## 1. Theft per game, by thief\n')
    P('| thief | strong: games with a theft incident | ordinary | verdict | strong median incidents among games with any (theft lines) | ordinary median | per 10,000 recorded turns strong [point, lo, hi] | ordinary | verdict |')
    P('|---|---|---|---|---|---|---|---|---|')
    lab = dict(nymph='nymph', monkey='monkey or ape', leprechaun='leprechaun gold', unknown='unseen thief')
    for ty in ('nymph', 'monkey', 'leprechaun', 'unknown'):
        r = R['q1_per_game'][ty]
        s, o = r['strong'], r['ordinary']
        P('| %s | %s | %s | %s | %s (%s) | %s (%s) | %s | %s | %s |' % (lab[ty], share_fmt(s['share']), share_fmt(o['share']), r['verdict_share'], s['median_incidents_among_with'], s['median_items_among_with'],
                                                                o['median_incidents_among_with'], o['median_items_among_with'], s['per_10k_recorded_turns'], o['per_10k_recorded_turns'], r['verdict_rate']))
    a = R['q1_per_game']['any']
    P('| any of the three | %s | %s | %s | | | | | |' % (share_fmt(a['strong']['share']), share_fmt(a['ordinary']['share']), a['verdict_share']))
    P('\nIncidents and theft lines: ' + '; '.join('%s %s: %d incidents, %d lines' % (c, ty, R['q1_per_game'][ty][c]['incidents'], R['q1_per_game'][ty][c]['theft_lines']) for ty in ('nymph', 'monkey', 'leprechaun') for c in ('strong', 'ordinary')) + '.\n')
    P('### What is taken (nymph, monkey and unseen thief theft lines)\n')
    P('| | strong | ordinary |')
    P('|---|---|---|')
    T = R['q1_taken']
    P('| items stolen | %d | %d |' % (T['strong']['items'], T['ordinary']['items']))
    cats = sorted({k for c in T for k in T[c]['by_category']}, key=lambda k: -T['strong']['by_category'].get(k, 0))
    for k in cats:
        P('| %s | %d (%.1f%%) | %d (%.1f%%) |' % (k, T['strong']['by_category'].get(k, 0), 100.0 * T['strong']['by_category'].get(k, 0) / max(1, T['strong']['items']),
                                               T['ordinary']['by_category'].get(k, 0), 100.0 * T['ordinary']['by_category'].get(k, 0) / max(1, T['ordinary']['items'])))
    slots = sorted({k for c in T for k in T[c]['armor_by_slot']})
    for k in slots:
        P('| armor: %s | %d | %d |' % (k, T['strong']['armor_by_slot'].get(k, 0), T['ordinary']['armor_by_slot'].get(k, 0)))
    P('| name shows a curse or blessing status | %d | %d |' % (T['strong']['with_known_buc'], T['ordinary']['with_known_buc']))
    P('| named cursed | %d | %d |' % (T['strong']['cursed'], T['ordinary']['cursed']))
    P('| valuable by name (life saving, reflection, magic resistance, holding, speed, free action, attack wands, artifacts...) | %d | %d |' % (T['strong']['valuable_named'], T['ordinary']['valuable_named']))
    P('\nBy thief and category (strong): %s. Ordinary: %s.\n' % (T['strong']['by_category_by_thief'], T['ordinary']['by_category_by_thief']))
    P('Valuable examples (strong): ' + '; '.join(T['strong']['valuable_examples'][:15]) + '\n')
    P('Most common stolen items (strong): ' + '; '.join('%s %d' % kv for kv in T['strong']['most_common_items'][:15]) + '\n')
    P('Armor taken by seduction (the removal line before the theft): ' + '; '.join('%s: %d removal lines, slots %s' % (c, v['armor_removals'], v['slots']) for c, v in R['q1_seduction'].items()) + '\n')
    P('Foocubi (very attracted lines; their armor removal is voluntary and they steal only a ring or gold): ' + '; '.join('%s: %s, time stands still %d, gold taken %d, ring taken %d' % (c, share_fmt(v['share']), v['time_stands_still'], v['gold_taken'], v['ring_taken']) for c, v in R['q1_foocubus'].items()) + '\n')
    # Q2
    P('## 2. Aftermath\n')
    P('| thief | measure | strong | ordinary | verdict |')
    P('|---|---|---|---|---|')
    Q = R['q2_aftermath']
    for ty in ('nymph', 'monkey', 'leprechaun'):
        for k, name in (('killed_any', 'thief killed within 300 turns (hero, pet or other)'), ('killed_by_hero', 'killed by the hero'), ('killed_by_other', 'killed by a pet or another monster'),
                        ('escaped_or_unresolved', 'no kill seen'), ('gave_up_left_level_100', 'gave up: left the level within 100 turns, no kill'), ('fights_on_within_2_turns', 'hero attacks her within 2 turns after the theft'),
                        ('recovered_of_all', 'item (or gold) recovered, of all incidents'), ('recovered_of_killed', 'item recovered, of incidents where she died'),
                        ('no_teleport_message', 'thief could not teleport (no-teleport level)'), ('thief_zaps_stolen_wand', 'thief zaps a wand afterwards')):
            s, o = Q[ty]['strong'][k], Q[ty]['ordinary'][k]
            vd = verdict(s, o)
            P('| %s | %s | %s | %s | %s |' % (ty, name, fmt(s), fmt(o), vd))
        P('| %s | median turns from theft to her death | %s | %s | |' % (ty, Q[ty]['strong']['median_turns_to_kill'], Q[ty]['ordinary']['median_turns_to_kill']))
        for b in ('<=3', '4-30', '31-100', '101-300'):
            s, o = Q[ty]['strong']['kill_delay'][b], Q[ty]['ordinary']['kill_delay'][b]
            P('| %s | she died %s turns after the theft | %s | %s | %s |' % (ty, b, fmt(s), fmt(o), verdict(s, o)))
        s, o = Q[ty]['strong']['stolen_from_again_same_level'], Q[ty]['ordinary']['stolen_from_again_same_level']
        P('| %s | a further theft by the same kind on the same level within 300 turns | %s | %s | %s |' % (ty, fmt(s), fmt(o), verdict(s, o)))
        s, o = Q[ty]['strong']['seen_to_vanish'], Q[ty]['ordinary']['seen_to_vanish']
        P('| %s | "vanishes" / "appears close by" line within 3 turns | %s | %s | %s |' % (ty, fmt(s), fmt(o), verdict(s, o)))
        P('| %s | how the hero killed her | %s | %s | |' % (ty, Q[ty]['strong']['kill_method'], Q[ty]['ordinary']['kill_method']))
    P('\nNymph death by whether she could teleport: ' + '; '.join('%s no-teleport killed %s, teleporting killed %s; recovered %s against %s' % (c, fmt(v['no_tele']), fmt(v['teleports']), fmt(v['recovered_no_tele']), fmt(v['recovered_teleports'])) for c, v in R['q2_nymph_by_teleport'].items()) + '\n')
    # Q3
    P('## 3. Techniques in the 300 turns after a theft (before the thief died, or the whole window if she lived)\n')
    L_ = R['q3_labels']
    for ty in ('nymph', 'monkey', 'leprechaun'):
        P('### %s\n' % ty)
        P('| technique | strong: share of incidents | ordinary | recovered when used (strong) | recovered when not used (strong) | share of strong recoveries that used it |')
        P('|---|---|---|---|---|---|')
        for tk, label in L_.items():
            r = R['q3_techniques'][ty][tk]
            s, o = r['strong'], r['ordinary']
            P('| %s | %s | %s | %s | %s | %s |' % (label, fmt(s['share_of_incidents']), fmt(o['share_of_incidents']), fmt(s['recovered_given_tech']), fmt(s['recovered_given_no_tech']), fmt(s['share_of_recoveries'])))
        P('')
    P('Control: share of ordinary 300-turn stretches (aligned bins with 40 or more recorded messages) in the same games that hold the technique, for comparison with the incident shares above (the throw row counts any throw or shot, the zap, read and spell rows the prompt):\n')
    P('| technique | strong | ordinary |')
    P('|---|---|---|')
    for k in R['q3_base_rates']['strong']:
        P('| %s | %s | %s |' % (k, fmt(R['q3_base_rates']['strong'][k]), fmt(R['q3_base_rates']['ordinary'][k])))
    P('')
    P('Recovery by how she died (nymph and monkey incidents where she died): ' + '; '.join('%s %s' % (c, {m: fmt(v) for m, v in e.items()}) for c, e in R['q3_recovery_by_kill_method'].items()) + '\n')
    P('### Techniques ranked by recovery (strong and ordinary pooled; techniques seen before she died; a quick melee kill leaves no time for any technique, so "not used" is flattered)\n')
    for ty in ('nymph', 'monkey', 'both'):
        r = R['q3_ranked_pooled'][ty]
        P('%s: %d incidents, %d recoveries; recoveries by kill method %s; recoveries with none of the listed techniques (plain melee) %d.\n' % (ty, r['incidents'], r['recoveries'], r['recoveries_by_kill_method'], r['recoveries_plain_melee_no_technique']))
        P('| technique | incidents using it | recovered when used | recovered when not used | share of all recoveries that used it |')
        P('|---|---|---|---|---|')
        for x in r['rows']:
            P('| %s | %d | %s%% (%d of %d) | %s%% (%d of %d) | %s%% |' % (x['label'], x['used'], x['pct_recovered_used'], x['recovered_used'], x['used'], x['pct_recovered_not_used'], x['recovered_not_used'], x['not_used'], x['pct_of_recoveries']))
        P('')
    # Q4
    P('## 4. Prevention\n')
    P('Nymph encounters = runs of nymph lines on a level with no more than 100 turns between lines (statues, corpses, shop stock left out).\n')
    P('| outcome of the encounter | strong | ordinary | verdict |')
    P('|---|---|---|---|')
    Q4 = R['q4_prevention']
    for k, name in (('theft', 'any theft'), ('theft_then_killed', 'theft, then she died'), ('theft_not_killed', 'theft, no kill seen'), ('hero_killed_no_theft', 'hero killed her, no theft first'), ('other_killed_no_theft', 'pet or other killed her, no theft'),
                    ('no_theft_no_kill', 'no theft, no kill (avoided or left)'), ('hero_kill_ranged_first', 'of hero kills before any theft: a missile or ray line first'), ('hero_kill_no_wake_line', 'of hero kills before any theft: no "wakes up" line'),
                    ('hero_kill_one_line', 'of hero kills before any theft: two lines or fewer in the encounter')):
        P('| %s | %s | %s | %s |' % (name, fmt(Q4['strong'][k]), fmt(Q4['ordinary'][k]), R['q4_prevention_verdict'][k]))
    P('\nEncounters: %s.\n' % {c: (v['encounters'], v['classes']) for c, v in R['q4_encounters'].items()})
    P('Leprechaun hits and the purse line: ' + '; '.join('%s: %d hits in %d games, %d followed by the purse line, %d with none (no loose gold to take): %s' % (c, v['hits'], v['games_with_hit'], v['hits_followed_by_purse_line'], v['hits_with_no_purse_line'], fmt(v['share_with_no_purse'])) for c, v in R['q4_leprechaun_hits'].items()) + '\n')
    P('First theft (median, quartiles): \n')
    P('| thief | cohort | games | Dlvl | XL | turn |')
    P('|---|---|---|---|---|---|')
    for ty in ('any', 'nymph', 'monkey', 'leprechaun'):
        for c in ('strong', 'ordinary'):
            f = R['q4_first_theft'][c][ty]
            P('| %s | %s | %d | %s %s | %s %s | %s %s |' % (ty, c, f['games'], f['dlvl_median'], f['dlvl_q1_q3'], f['xl_median'], f['xl_q1_q3'], f['turn_median'], f['turn_q1_q3']))
    # Q5
    P('\n## 5. Does recovering matter? Final inventory of ascenders\n')
    q = R['q5_final_inventory']
    P('Ascender games with a final inventory: %d; stolen armor, weapons, tools, rings, amulets, wands and spellbooks with a specific name: %d. Generic names (an unidentified "wand", "ring") cannot be matched and are left out; items can also be sold, used up or replaced, so this is a rough guide.\n' % (q['ascender_games_with_dumplog'], q['stolen_items_considered']))
    P('- recovered after the thief died: %d items, %d of them in the final inventory' % (q['recovered']['n'], q['recovered']['in_final']['num']))
    P('- not recovered: %d items, %d of them in the final inventory (found again, bought or the same name)' % (q['not_recovered']['n'], q['not_recovered']['in_final']['num']))
    P('- valuable by name, recovered: %d of %d in the final inventory; not recovered: %d of %d' % (q['valuable_recovered']['num'], q['valuable_recovered']['den'], q['valuable_not_recovered']['num'], q['valuable_not_recovered']['den']))
    P('- by category: %s' % q['by_category'])
    P('- stolen, not recovered, yet in the final inventory (same name): %s' % q['examples_not_recovered_in_final'])
    P('- valuable stolen and never seen again: %s\n' % q['examples_valuable_lost'])
    P('## 6. Combinations after a nymph or monkey theft\n')
    P('Technique cells use what is seen before she died (or in the 300 turns if she lived): blind = Blind status or blindfold put on after the theft; ranged = a thrown or fired item or a ray hit or missed her; pet = a pet or other monster attacked her. Safely = no further theft (a later nymph or monkey incident, same or another thief, not the same incident repeated) before she dies, you leave the level, or 300 turns pass. Cells with fewer than 20 chases cannot be read. A technique needs time and a thief in sight, and a ranged hit is itself a step toward her death, so a high death share in the ranged and pet cells is partly built in. HP lost is the drop from the theft-line HP to the lowest HP in the window. A quick kill leaves no time for a technique, so the first table keeps only chases where the hero did not attack her within 3 turns.\n')
    for scope, sc in R['q6_combinations'].items():
        for cname in ('pooled', 'strong', 'ordinary'):
            P('### %s: %s\n' % (scope, cname))
            P('| technique cell | chases | recovered | she died | any further theft | further thefts per chase | median HP lost (share of max) |')
            P('|---|---|---|---|---|---|---|')
            for k, r in sc[cname].items():
                note = '' if r['n'] >= 20 else ' (too few)'
                P('| %s | %d%s | %s | %s | %s | %s | %s |' % (k, r['n'], note, fmt(r['recovered']), fmt(r['killed']), fmt(r['further_theft_share']), r['further_thefts_per_chase'], r['median_hp_drop_share_of_max']))
            P('')
    P('## 7. Leprechaun gold by amount stolen\n')
    P('Amount = status-line gold before the first purse line minus the lowest value within 3 turns of the last purse line of the incident. Pursued = an attack or ranged hit on her within 20 turns. Gold back = the rise in status-line gold within 50 turns after she died, capped at the amount stolen.\n')
    P('| cohort | band | thefts | pursued | she died | gold picked up again | share of gold in the band recovered |')
    P('|---|---|---|---|---|---|---|')
    for cname, r in R['q7_leprechaun_amount'].items():
        for b, x in r['bands'].items():
            P('| %s | %s | %d | %s | %s | %s | %s%% (%d of %d gold) |' % (cname, b, x['n'], fmt(x['pursued']), fmt(x['killed']), fmt(x['recovered']), x['share_of_gold_recovered'], x['gold_back'], x['gold_stolen']))
        P('| %s | all readable | %d of %d | | | | %s%% (%d of %d gold); median stolen %s |' % (cname, r['amount_readable'], r['incidents'], r['share_of_gold_recovered'], r['total_recovered'], r['total_stolen'], r['median_stolen']))
    P('')
    P('## 8. How strong players kill nymphs\n')
    P('Source: nymph lines with the two sentences before them, grouped into encounters (100 turns between lines, one level). Attack types come from the message form: "You hit/smite/slash the nymph" is melee (bare-handed when the last wield line says bare, gloved or empty hands, else a weapon or unknown, since the weapon is named only when the inventory or a wield line was shown); "You kick"; "The dagger hits the nymph" after "You throw/shoot" is thrown or fired (a monster\'s missile reads "X throws a dart at"); "The spell hits", "The wand hits" and "The sleep ray hits" are spell, wand and ray; "The kitten bites the nymph" is a pet or other monster. Artifact lines ("Lightning strikes", "The fiery blade burns") are counted as an artifact weapon, not as an extra hit. Hits are hit lines plus the killing blow of a melee kill (a ranged kill already shows its hit line); misses are counted separately. The weapon at a melee kill is the last wield line in the recording before the kill, so it can be stale or missing (unknown); it shows what was wielded, mostly a pick-axe, bare hands or a dagger, not a full weapon census. Two-weapon fighting and applying a polearm show no distinct line and are not separated.\n')
    P('C rules (5.0): a melee blow at a sleeping monster gets +2 to hit (find_roll_to_hit); a thrown object at a sleeping target gets +2 as well (dothrow.c). After a melee hit that does not kill, wakeup() clears the sleep and prints "wakes up!" (hmon_hitmon), so a nymph killed by the first hit never shows the line; a missed melee swing also wakes her, a missed throw only 1 time in 3. A kill in her sleep therefore needs a first strike that kills. A nymph has level 3 and about 3d8 hit points (13.5 on average); a long sword does d8 (d12 against large) plus bonuses, a dagger d4, so 1 to 3 hits.\n')
    for c, r in R['q8_nymph_kills'].items():
        P('### %s (%d nymph encounters)\n' % (c, r['encounters']))
        P('| group | encounters | attack lines by kind (share) | how she died | hits: median [q1-q3] | 1 / 2 / 3 / 4+ hits | one hit or one volley | chases with a miss (misses) | artifact line seen |')
        P('|---|---|---|---|---|---|---|---|---|')
        for name, v in r.items():
            if not isinstance(v, dict) or 'attack_share_by_kind' not in v: continue
            h = v['hits']
            P('| %s | %d | %s | %s | %s [%s-%s] | %d / %d / %d / %d | %s%% | %d (%d) | %d |' % (name, v['n'], ', '.join('%s %s%%' % kv for kv in v['attack_share_by_kind'].items()), v['kill_mode'], h['median'], h['q1'], h['q3'], h['one'], h['two'], h['three'], h['four_plus'], v['single_hit_or_volley'], v['misses_before_kill']['chases_with_a_miss'], v['misses_before_kill']['total'], v['artifact_line_seen']))
        P('')
        for name in list(r)[:2]:
            v = r[name]
            P('- %s: melee kills hits %s; ranged and other kills hits %s; weapon at the melee kill %s' % (name, {k: v['melee_kills'][k] for k in ('n', 'median', 'one', 'two', 'three', 'four_plus')}, {k: v['ranged_or_other_kills'][k] for k in ('n', 'median', 'one', 'two', 'three', 'four_plus')}, v['weapons_wielded_for_melee_kills']))
        P('')
        P('Hits the hero had delivered when the encounter ended, by outcome (theft first = the nymph stole before dying; 0 hits = she stole before the hero struck):\n')
        P('| hits so far | killed, no theft first | she stole first | share that ended in theft |')
        P('|---|---|---|---|')
        for hh, v in r['hits_before_end_by_outcome'].items():
            P('| %s | %d | %d | %s%% |' % (hh, v['kills_no_theft'], v['thefts_first'], v['share_theft']))
        P('')
    P('## 9. Nymph kills by experience level and depth\n')
    P('Strata use the XL and Dlvl on the status line at the first attack (hit, miss, throw or the killing blow). Kills = hero killed her with no theft first. Melee only, ranged only and mixed refer to the attack lines before the kill (ranged = thrown, fired, spell, wand, ray). First attack melee or ranged = the type of the first attack on her; "stole" = she stole before dying. Encounters where she stole before the first blow are left out of the first-attack comparison (counted in the stole_before_first_attack field of the JSON). Strata with fewer than 20 kills are marked and cannot be read.\n')
    P('C rule: a monster of level L has L d8 hit points (makemon.c); a nymph is level 3 but adj_lev() lowers it by one when the level difficulty is under 3 (Dlvl 1 and 2: level 2, mean 9 hit points) and raises it by one per five levels of difficulty over 3 (Dlvl 8 to 12: level 4, mean 18) and by (XL - 3)/4 when your level is over 3. Chance that one hit does at least her hit points, by damage per hit (weapon die plus Strength and enchantment):\n')
    P('| nymph | d4+1 | d6+1 | d8 | d8+2 | d8+4 | 2d6+2 |')
    P('|---|---|---|---|---|---|---|')
    for k, v in R['q9_by_experience']['one_hit_chance_percent'].items():
        P('| %s | %s%% | %s%% | %s%% | %s%% | %s%% | %s%% |' % (k, v['d4+1'], v['d6+1'], v['d8'], v['d8+2'], v['d8+4'], v['2d6+2']))
    P('\nA sleeping monster needs no extra damage, only the +2 to hit, so at XL 1 to 3 with a d6 or d8 weapon and a Strength bonus of 0 to 2 a one-hit kill is a minority outcome: about 1 in 6 to 1 in 3 on Dlvl 1 and 2 where she is level 2, and about 1 in 30 to 1 in 12 on Dlvl 3 to 7 where she is level 3.\n')
    for dim, key in (('experience level', 'by_xl'), ('depth', 'by_dlvl')):
        for c in ('strong', 'ordinary'):
            P('### %s, %s\n' % (c, dim))
            P('| stratum | attacked | kills before theft | asleep | woke | hits median [q1-q3] | one hit | 1/2/3/4+ hits (%) | one volley | attack mix | hits: melee only / ranged only / mixed (median, n) | stole, first attack melee | stole, first attack ranged | woke and 2+ ranged: killed / stole (n) |')
            P('|---|---|---|---|---|---|---|---|---|---|---|---|---|---|')
            for name, r in R['q9_by_experience'][c][key].items():
                h = r['hits_to_kill']
                hm = r['hits_by_mix']
                fm, fr = r['first_attack_melee'], r['first_attack_ranged']
                w2 = r['woke_and_2plus_ranged']
                note = '' if r['kills_before_theft'] >= 20 else ' (too few)'
                P('| %s | %d | %d%s | %s%% | %s%% | %s [%s-%s] | %s%% | %s/%s/%s/%s | %s%% | %s | %s (%d) / %s (%d) / %s (%d) | %s%% of %d | %s%% of %d | %s%% / %s%% (%d) |' % (
                    name, r['encounters_attacked'], r['kills_before_theft'], note, r['asleep_share'], r['woke_share_of_kills'], h['median'], h['q1'], h['q3'], r['one_hit_share'], h['one'], h['two'], h['three'], h['four_plus'],
                    r['one_volley_share'], ', '.join('%s %s%%' % kv for kv in r['attack_mix'].items()), hm['melee only']['median'], hm['melee only']['n'], hm['ranged only']['median'], hm['ranged only']['n'], hm['mixed']['median'], hm['mixed']['n'],
                    fm['stole_before_kill'], fm['n'], fr['stole_before_kill'], fr['n'], w2['killed_no_theft'], w2['stole_first'], w2['n']))
            P('')
    P('## What the data cannot answer\n')
    P('- Intent. A kill after a theft may be the hero chasing her, the nymph returning to steal again, or an unrelated fight; the messages do not say which. "Killed within 300 turns" credits any nymph of the same kind on the same level, not necessarily the thief.')
    P('- Telepathy. Telepathy shows monsters on the map, not as a message; only the blindfold line and the Blind status are visible, and the data cannot show that a blinded hero saw her. Intrinsic telepathy while blind from other causes counts the same.')
    P('- Teleporting, scroll of teleportation, magic mapping, crystal ball and similar leave no recognizable message on success, so they are not counted. Spells show only the spell menu, not the spell chosen.')
    P('- Whether a hero removed armor or wore no cloak before the nymph arrived (a take-off line before the first nymph line is not kept), and whether a leprechaun found no gold because it was in a container: a hit with no purse line only shows that no loose gold was taken.')
    P('- Recordings are partial (strong games are recorded for about 16%% of their turns, ordinary about 46%%), so every count is a lower bound, and a recovery that happened out of sight is missed. A pick-up line after her death is matched to the stolen item by name within %d turns; a different object of the same name can match.' % RECOVER)
    P('- The final inventory (ascender dumplogs) comes thousands of turns after the theft and items are sold, used, dropped or replaced, so a missing item is weak evidence either way.\n')
    P('## Verbatim steal lines\n')
    for ty, e in R['examples'].items():
        P('- %s: %s' % (ty, ' | '.join(e['steal'])))
    open(outm, 'w').write('\n'.join(L) + '\n')


if __name__ == '__main__':
    analyze(*sys.argv[1:4])
