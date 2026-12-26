#!/usr/bin/env python3
"""Replay a stratified sample of pieces at 80x24 (as the book's extractor did) and at native size, and compare.

usage:
  sizeaudit_compare.py select SIZES_DIR LABELS.json OUT_SAMPLE.json [N]
  sizeaudit_compare.py run SAMPLE.json SHARD NSHARDS OUTROOT        (writes OUTROOT/std, OUTROOT/native)
  sizeaudit_compare.py report SAMPLE.json OUTROOT OUT.json
"""
import collections, glob, json, os, random, sys

CACHE = os.path.expanduser('~/nao/ttyrec-cache')


def stratum(d):
    if d['iface'] == 'curses': return 'curses'
    if d['iface'] == 'unknown': return 'unknown'
    sr = d['status_rows']
    if sr and min(sr) < 23: return 'small'
    if not d['tall'] and not d['wide']: return 'std'
    if d['tall'] and not d['wide']: return 'tall'
    if not d['tall']: return 'wide%s' % ('81-100' if d['cols'] <= 100 else '101+')
    c = d['cols']
    return 'tall+wide%s' % ('81-120' if c <= 120 else '121-160' if c <= 160 else '161+')


TARGET = {'std': 10, 'small': 12, 'tall': 10, 'wide81-100': 15, 'wide101+': 15, 'tall+wide81-120': 20,
          'tall+wide121-160': 20, 'tall+wide161+': 20, 'curses': 15, 'unknown': 13}


def select(sizes_dir, labels, out, n=150):
    sizes = {}
    for f in glob.glob(os.path.join(sizes_dir, 'sizes*.jsonl')):
        for l in open(f):
            d = json.loads(l)
            if 'err' not in d: sizes[d['file']] = d
    lab = json.load(open(labels))
    random.seed(7)
    by = collections.defaultdict(list)
    for path, kind, name, game, role in lab:
        f = os.path.basename(path); d = sizes.get(f)
        if not d or not (200_000 <= d['bytes'] <= 4_000_000): continue
        by[stratum(d)].append({'file': f, 'kind': kind, 'stratum': stratum(d), 'rows': d['rows'], 'cols': d['cols'],
                               'iface': d['iface']})
    sample = []
    for s, t in TARGET.items():
        pool = by[s]; random.shuffle(pool); sample += pool[:t]
    json.dump({'strata_available': {k: len(v) for k, v in by.items()}, 'sample': sample}, open(out, 'w'), indent=1)
    print(len(sample), {k: len(v) for k, v in by.items()})


def run(sample, shard, nsh, root):
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import sizeaudit_extract as sx
    items = json.load(open(sample))['sample'][shard::nsh]
    for it in items:
        p = os.path.join(CACHE, it['file'])
        for mode in ('std', 'native'):
            try:
                h = sx.process(p, os.path.join(root, mode), native=(mode == 'native'))
                print(json.dumps({'file': it['file'], 'mode': mode, 'ok': True, 'records': h['records']}), flush=True)
            except Exception as e:
                print(json.dumps({'file': it['file'], 'mode': mode, 'err': repr(e)}), flush=True)


def load(path):
    hdr = None; m = []; L = []
    for l in open(path):
        r = json.loads(l)
        if r['k'] == 'H': hdr = r
        elif r['k'] == 'm': m.append(r)
        elif r['k'] == 'L': L.append(r)
    return hdr, m, L


def parse_rate(m, key):
    return sum(1 for r in m if r.get(key) is not None) / len(m) if m else None


def report(sample, root, out):
    items = json.load(open(sample))['sample']
    per = []
    for it in items:
        a = os.path.join(root, 'std', it['file'] + '.jsonl'); b = os.path.join(root, 'native', it['file'] + '.jsonl')
        if not (os.path.exists(a) and os.path.exists(b)): continue
        ha, ma, La = load(a); hb, mb, Lb = load(b)
        ta = collections.Counter(r['x'] for r in ma); tb = collections.Counter(r['x'] for r in mb)
        inter = sum((ta & tb).values())
        pref_a_of_b = 0  # std messages that are a strict prefix of a native message: truncated by the 80-column replay
        sb = [r['x'] for r in mb if len(r['x']) > 80]
        for x in sb:
            pass
        sa_set = set(ta)
        trunc = sum(1 for x in sb if any(x.startswith(y) and y != x and len(y) >= 60 for y in sa_set))
        dr = hb.get('dlvl_rows') or {}
        mode = int(max(dr, key=dr.get)) if dr else None
        layout = 'none' if mode is None else 'small' if mode < 23 else 'tty' if mode == 23 else 'tty3' if mode == 24 else 'curses'
        row = {'file': it['file'], 'kind': it['kind'], 'stratum': it['stratum'], 'layout': layout, 'width': ('<=80' if hb['cols'] - 8 <= 80 else '81-120' if hb['cols'] - 8 <= 120 else '121-160' if hb['cols'] - 8 <= 160 else '161+'), 'cols': hb['cols'], 'rows': hb['rows'],
               'm_std': len(ma), 'm_native': len(mb), 'm_common': inter, 'L_std': len(La), 'L_native': len(Lb),
               'last_T_std': ha['last_T'], 'last_T_native': hb['last_T'], 'long_native': hb['long_msgs'], 'long_trunc': trunc,
               'pat_std': ha['pat'], 'pat_native': hb['pat']}
        for k in ('t', 'd', 'hp', 'ac', 'xl', 'g'):
            row['parse_std_' + k] = parse_rate(ma, k); row['parse_native_' + k] = parse_rate(mb, k)
        row['hunger_std'] = sum(1 for r in ma if r['hg']); row['hunger_native'] = sum(1 for r in mb if r['hg'])
        per.append(row)
    agg = collections.defaultdict(lambda: collections.defaultdict(float))
    cnt = collections.Counter()
    for r in per:
        s = r['stratum']; cnt[s] += 1
        g = agg[s]
        g['m_std'] += r['m_std']; g['m_native'] += r['m_native']; g['m_common'] += r['m_common']
        g['L_std'] += r['L_std']; g['L_native'] += r['L_native']
        g['long_native'] += r['long_native']; g['long_trunc'] += r['long_trunc']
        for k in ('t', 'd', 'hp', 'ac', 'xl', 'g'):
            for md in ('std', 'native'):
                v = r['parse_%s_%s' % (md, k)]
                if v is not None: g['parse_%s_%s' % (md, k)] += v; g['parse_n_%s_%s' % (md, k)] += 1
        g['hunger_std'] += r['hunger_std']; g['hunger_native'] += r['hunger_native']
        for p in r['pat_std']:
            g['pat_std_' + p] += r['pat_std'][p]; g['pat_native_' + p] += r['pat_native'][p]
        g['pieces_pat_diff'] += any(r['pat_std'][p] != r['pat_native'][p] for p in r['pat_std'])
        g['pieces_msg_diff'] += (r['m_std'] != r['m_native'] or r['m_common'] != r['m_std'])
    def summarize(key):
        out = {}
        for r in per:
            g = out.setdefault(r[key], collections.defaultdict(float)); g['pieces'] += 1
            g['m_std'] += r['m_std']; g['m_native'] += r['m_native']; g['m_common'] += r['m_common']
            g['long_native'] += r['long_native']; g['long_trunc'] += r['long_trunc']
            g['L_std'] += r['L_std']; g['L_native'] += r['L_native']
            for k in ('t', 'd', 'hp', 'ac', 'xl', 'g'):
                for md in ('std', 'native'):
                    v = r['parse_%s_%s' % (md, k)]
                    if v is not None: g['parse_%s_%s' % (md, k)] += v; g['parse_n_%s_%s' % (md, k)] += 1
            for p in r['pat_std']:
                g['pat_std_' + p] += r['pat_std'][p]; g['pat_native_' + p] += r['pat_native'][p]
            g['hunger_std'] += r['hunger_std']; g['hunger_native'] += r['hunger_native']
        return {k: dict(v) for k, v in out.items()}
    res = {'n': cnt, 'agg': {s: dict(g) for s, g in agg.items()}, 'by_layout': summarize('layout'), 'by_width': summarize('width'), 'per': per}
    json.dump(res, open(out, 'w'), indent=1, default=dict)
    print(len(per), 'pieces compared')


if __name__ == '__main__':
    c = sys.argv[1]
    if c == 'select': select(sys.argv[2], sys.argv[3], sys.argv[4], int(sys.argv[5]) if len(sys.argv) > 5 else 150)
    elif c == 'run': run(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5])
    elif c == 'report': report(sys.argv[2], sys.argv[3], sys.argv[4])
