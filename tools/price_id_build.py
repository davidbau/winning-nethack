#!/usr/bin/env python3
"""Build the price identification widget (brief/interactive/price-id.html) from the NetHack 5.0 source.

Reads nethack-c/upstream (src/objects.c via include/objects.h compiled with the real headers, src/mkobj.c for the
class mix, src/shk.c for the glass-gem mapping, src/o_init.c for the gem depth rule), writes
  data/price-id-data.json            the table the widget and tools/price_id_validate.mjs use
  brief/interactive/price-id.html    tools/price_id_template.html + tools/price_id_core.js + the data inline
and replaces the print table between the price-table markers in brief/chapters/34-identification.md.

usage: python3 tools/price_id_build.py [path to nethack-c/upstream]
"""
import json, os, re, subprocess, sys, tempfile, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from price_id_hints import H as HINTS, CURSED, SINK, VAPOR, CONFUSED, READ

nethack_root = os.environ.get('NETHACK_ROOT') or os.path.abspath(os.path.join(
    os.path.dirname(__file__), '../../teleport/maud/nethack-c/upstream'))
SRC = sys.argv[1] if len(sys.argv) > 1 else nethack_root
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)

C_DUMP = r'''
#include "objects.c"
#include <stdio.h>
int main(void){ int i; objects_globals_init();
 printf("K|%d|%d|%d|%d|%d|%d\n", GLASS, GEMSTONE, MINERAL, FIRST_REAL_GEM, LAST_REAL_GEM, FIRST_GLASS_GEM);
 for (i = 0; i < NUM_OBJECTS; i++)
   printf("O|%d|%s|%s|%d|%d|%d|%d|%d\n", i, obj_descr[i].oc_name ? obj_descr[i].oc_name : "",
          obj_descr[i].oc_descr ? obj_descr[i].oc_descr : "", objects[i].oc_class, objects[i].oc_prob,
          objects[i].oc_cost, objects[i].oc_material, objects[i].oc_name_known);
 for (i = 0; i < NUM_OBJECTS; i++)
   printf("X|%d|%d|%d|%d|%d\n", i, objects[i].oc_magic, objects[i].oc_unique, objects[i].oc_level, objects[i].oc_skill);
 for (i = 0; i < NUM_OBJECTS; i++)
   printf("W|%d|%d|%d|%d|%d|%d|%d\n", i, objects[i].oc_wsdam, objects[i].oc_wldam, objects[i].oc_hitbon, objects[i].oc_dir, objects[i].oc_skill, objects[i].oc_bimanual);
 printf("S|%d|%d|%d|%d|%d|%d|%d\n", P_ATTACK_SPELL, P_HEALING_SPELL, P_DIVINATION_SPELL, P_ENCHANTMENT_SPELL, P_CLERIC_SPELL, P_ESCAPE_SPELL, P_MATTER_SPELL);
 printf("C|%d|%d|%d|%d|%d|%d|%d|%d|%d|%d\n", WEAPON_CLASS, ARMOR_CLASS, RING_CLASS, AMULET_CLASS, TOOL_CLASS,
        FOOD_CLASS, POTION_CLASS, SCROLL_CLASS, SPBOOK_CLASS, WAND_CLASS);
 printf("G|%d\n", GEM_CLASS);
 return 0; }
'''

def dump():
    d = tempfile.mkdtemp()
    open(d + '/dump.c', 'w').write(C_DUMP)
    subprocess.check_call(['cc', '-I', SRC + '/include', '-I', SRC + '/src', '-w', '-o', d + '/dump', d + '/dump.c'])
    return subprocess.check_output([d + '/dump']).decode().splitlines()

def main():
    lines = dump()
    K = [l for l in lines if l.startswith('K|')][0].split('|')[1:]
    GLASS, GEMSTONE, MINERAL, FRG, LRG, FGG = map(int, K)
    C = list(map(int, [l for l in lines if l.startswith('C|')][0].split('|')[1:]))
    GEM = int([l for l in lines if l.startswith('G|')][0].split('|')[1])
    cls_ids = dict(zip(['weapon', 'armor', 'ring', 'amulet', 'tool', 'food', 'potion', 'scroll', 'spellbook', 'wand'], C))
    cls_ids['gem'] = GEM
    by_id = {v: k for k, v in cls_ids.items()}
    objs = []
    for l in lines:
        if l.startswith('O|'):
            _, i, name, desc, oc, prob, cost, mat, nmkn = l.split('|')
            objs.append(dict(i=int(i), name=name, desc=desc, cls=by_id.get(int(oc)), prob=int(prob), cost=int(cost),
                             mat=int(mat), known=int(nmkn)))
    for l in lines:
        if l.startswith('X|'):
            i, mg, un, lv, sk = map(int, l.split("|")[1:])
            objs[i].update(magic=mg, unique=un, level=lv, skill=sk)
    for l in lines:
        if l.startswith('W|'):
            i, sd, ld, hb, dr, sk, bi = map(int, l.split('|')[1:])
            objs[i].update(sdam=sd, ldam=ld, hitbon=hb, strike=dr, wskill=sk, bimanual=bi)
    skillname = {int(n): m.lower().replace('_', ' ') for m, n in re.findall(r'P_(\w+)\s*=\s*(\d+)', open(SRC + '/include/skills.h').read().split('P_NUM_SKILLS')[0])}
    SK = list(map(int, [l for l in lines if l.startswith('S|')][0].split('|')[1:]))
    school = dict(zip(SK, ['attack', 'healing', 'divination', 'enchantment', 'clerical', 'escape', 'matter']))
    # the class mix of a general store: mkobj.c mkobjprobs
    mk = open(SRC + '/src/mkobj.c').read()
    block = re.search(r'mkobjprobs\[\] = \{(.*?)\};', mk, re.S).group(1)
    mix = {}
    for n, c in re.findall(r'\{\s*(\d+),\s*(\w+)_CLASS\s*\}', block):
        mix[{'SPBOOK': 'spellbook'}.get(c, c.lower())] = int(n)
    # glass gem pricing: shk.c get_cost()
    shk = open(SRC + '/src/shk.c').read()
    glass = {}
    for k, a, b in re.findall(r'case (\d):[^\n]*\n\s*i = pseudorand \? (\w+) : (\w+);', shk):
        glass[FGG + int(k)] = [a.lower().replace('_', ' '), b.lower().replace('_', ' ')]
    assert len(glass) == 9, glass
    oh = open(SRC + '/include/objects.h').read()
    slot = {}
    for m, n in re.findall(r'^(HELM|CLOAK|SHIELD|GLOVES|BOOTS|ARMOR)\("([^"]+)"', oh, re.M):
        slot[n] = m.lower() if m != 'ARMOR' else 'body'
    names = {o['name']: o for o in objs if o['cls'] == 'gem'}
    # classes of unidentified types: those with a description (o_init.c: a type is pre-known exactly when it has none)
    def matname(o):
        return 'glass' if o['mat'] == GLASS else 'gem' if o['mat'] == GEMSTONE else 'mineral' if o['mat'] == MINERAL else 'other'
    # shuffle pools (o_init.c obj_shuffle_range): descriptions that can be on any type of the pool
    POOLS = {'helm': ['helmet', 'helm of brilliance', 'helm of opposite alignment', 'helm of telepathy'],
             'gloves': ['leather gloves', 'gauntlets of fumbling', 'gauntlets of power', 'gauntlets of dexterity'],
             'cloak': ['cloak of protection', 'cloak of invisibility', 'cloak of magic resistance', 'cloak of displacement'],
             'boots': ['speed boots', 'water walking boots', 'jumping boots', 'elven boots', 'kicking boots', 'fumble boots', 'levitation boots']}
    pool_of = {}
    for pk, pnames in POOLS.items():
        for n in pnames: pool_of[('armor', n)] = pk
    for o in objs:
        ck = o['cls']
        if ck in ('ring', 'wand') and o['i'] >= 1 and o['desc']: pool_of[(ck, o['name'])] = ck
        if ck == 'potion' and o['desc'] and o['name'] != 'water': pool_of[(ck, o['name'])] = ck
        if ck in ('amulet', 'scroll', 'spellbook') and o['desc'] and o['magic'] and not o['unique']: pool_of[(ck, o['name'])] = ck
    pools = {}
    for o in objs:
        pk = pool_of.get((o['cls'], o['name']))
        if pk and o['desc'] and not o['name'].startswith('generic'): pools.setdefault(pk, []).append(o['desc'])
    def skillname_id(n): return [k for k, v in skillname.items() if v == n][0]
    LINE = 75   # characters that fit on one line of the widget
    def vapor_parts(o):
        v = VAPOR[o['name']]
        label = 'Vapors'
        if v.startswith('A cursed one: '): label, v = 'Cursed vapors', v[len('A cursed one: '):]
        alts = [x.strip().rstrip('.') for x in re.split(r', or |, ', v) if x.strip()] if ' or ' in v and '"' not in v else [v.rstrip('.')]
        return label, [a[0].upper() + a[1:] for a in alts]
    def vapor_text(o):
        label, alts = vapor_parts(o)
        return label + ': ' + ', or '.join(a[0].lower() + a[1:] if i else a for i, a in enumerate(alts)) + '.'
    def hint(o, with_vapor=True):
        ck = o['cls']
        if ck == 'spellbook' and o['name'] in [x['name'] for x in objs if x['cls'] == 'spellbook']:
            sc = school.get(abs(o['skill']))
            if sc and o['magic']: return 'Level %d %s spell.' % (o['level'], sc)
        if ck == 'weapon':
            d = 'd%d' % o['sdam'] if o['sdam'] == o['ldam'] else 'd%d (d%d vs large)' % (o['sdam'], o['ldam'])
            modes = [n for b, n in ((1, 'piercing'), (2, 'slashing'), (4, 'blunt')) if o['strike'] & b]
            sk = o['wskill']; s = skillname.get(abs(sk), '')
            bits = [d + ' damage', ' or '.join(modes)]
            if sk < 0: bits.append('thrown or fired' + (' (ammunition)' if abs(sk) in (skillname_id('bow'), skillname_id('sling'), skillname_id('crossbow')) else ''))
            if s: bits.append(s + ' skill')
            if o['bimanual']: bits.append('two-handed')
            if o['hitbon']: bits.append('%+d to hit' % o['hitbon'])
            return ', '.join(b for b in bits if b) + '.'
        h = HINTS.get(ck + ':' + o['name'], '')
        if ck == 'ring' and o['name'] in SINK: h = ('Sink: ' + SINK[o['name']] + ' ' + h).strip()
        if with_vapor and ck == 'potion' and o['name'] in VAPOR and not vapor_hidden(o, h):
            h = (h + ' ' + vapor_text(o)).strip()
        c = CURSED.get(ck + ':' + o['name'], '')
        return (h + ' ' + c).strip()
    def vapor_hidden(o, h):
        return len((h + ' ' + vapor_text(o)).strip()) > LINE
    def split_hint(o):
        """scroll effects (Read:, Confused:) are not listed by default; a search that matches one shows it"""
        h = hint(o)
        if o['cls'] == 'potion' and o['name'] in VAPOR and vapor_hidden(o, hint(o, False)):
            label, alts = vapor_parts(o)
            return h, [label + ': ' + a for a in alts]
        if o['cls'] != 'scroll': return h, []
        hid = []
        if o['name'] in READ: hid.append('Read: ' + READ[o['name']])
        if o['name'] in CONFUSED: hid.append('Confused: ' + CONFUSED[o['name']])
        return h, hid
    classes = {}
    for ck in ['scroll', 'potion', 'wand', 'ring', 'amulet', 'spellbook', 'armor', 'tool', 'gem', 'weapon', 'food']:
        allc = [o for o in objs if o['cls'] == ck and o['i'] >= 1 and not o['name'].startswith('generic')]
        total = sum(o['prob'] for o in allc)
        items = [[o['name'], o['desc'], o['prob'], o['cost'], o['i'], matname(o), slot.get(o['name'], 'body') if ck == 'armor' else '',
                  pool_of.get((ck, o['name']), ''), split_hint(o)[0], split_hint(o)[1]]
                 for o in allc if o['name'] and (o['prob'] or o['cost'] or (ck == 'gem' and o['desc']))]
        classes[ck] = dict(total=total, items=items)
    gems_all = [[o['name'], o['desc'], o['prob'], o['cost'], o['i'], matname(o)] for o in objs if o['cls'] == 'gem' and o['i'] >= 1
                and not o['name'].startswith('generic')]
    D = dict(classes=classes, classProb=mix, pools=pools, glass={str(k): v for k, v in glass.items()},
             byName={n: dict(cost=names[n]['cost']) for v in glass.values() for n in v},
             gems=dict(firstReal=FRG, lastReal=LRG, items=gems_all))
    json.dump(D, open(ROOT + '/data/price-id-data.json', 'w'), separators=(',', ':'))
    # every named type with its base price (for tools/price_id_scan.py, which calibrates Charisma from known types)
    json.dump({o['name']: [o['cls'], o['cost'], 1 if o['desc'] else 0] for o in objs if o['name'] and o['cls'] and o['i'] > 16},
              open(ROOT + '/data/price-id-all.json', 'w'), separators=(',', ':'))
    core = open(HERE + '/price_id_core.js').read()
    core = core[core.index('var PriceId'):].replace("if (typeof module !== 'undefined') module.exports = PriceId;", '')
    tpl = open(HERE + '/price_id_template.html').read()
    html = tpl.replace('/*CORE*/', core).replace('/*DATA*/null', json.dumps(D, separators=(',', ':')))
    open(ROOT + '/brief/interactive/price-id.html', 'w').write(html)
    print('wrote data/price-id-data.json and brief/interactive/price-id.html', len(html), 'bytes')
    table = print_table(D)
    ch = ROOT + '/brief/chapters/34-identification.md'
    t = open(ch).read()
    a, b = '<!-- price-table:begin -->', '<!-- price-table:end -->'
    if a in t:
        t = t[:t.index(a) + len(a)] + '\n' + table + '\n' + t[t.index(b):]
        open(ch, 'w').write(t)
        print('updated print table in', ch)

def print_table(D):
    """Print edition: base price per class with the commonest types (unidentified types only), as a markdown table."""
    out = ['| Class | Base | Types, commonest first (share of the class) |', '|:--|--:|:--|']
    for ck, label in [('scroll', 'Scroll'), ('potion', 'Potion'), ('wand', 'Wand'), ('ring', 'Ring'), ('amulet', 'Amulet')]:
        C = D['classes'][ck]; byp = collections.defaultdict(list)
        for it in C['items']:
            if it[2]: byp[it[3]].append((it[2], it[0]))
        tot = sum(p for v in byp.values() for p, _ in v)
        for cost in sorted(byp):
            v = sorted(byp[cost], reverse=True); share = 100 * sum(p for p, _ in v) / tot
            short = [re.sub(r'^(scroll|potion|wand|ring|amulet) of ', '', n) for _, n in v]
            more = '' if len(short) <= 3 else ', %d more' % (len(short) - 3)
            out.append('| %s | %d | %s%s (%d%%) |' % (label, cost, ', '.join(short[:3]), more, round(share)))
    out.append('| Spellbook | 100 to 700 | 100 times the book level |')
    return '\n'.join(out)

main()
