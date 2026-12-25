"""Fit role effects with a player effect (random intercept) and practice (log game number in the account).
Writes data/adjusted.json: for each role and outcome, the rate if an average player of the pool picked that role.
Needs numpy, pandas, statsmodels (not used by the build; run once: python3 tools/adjust.py)."""
import sys, os, json, collections
import numpy as np, pandas as pd
from statsmodels.genmod.bayes_mixed_glm import BinomialBayesMixedGLM
sys.path.insert(0, os.path.dirname(__file__))
from cohort_util import load

C = load()
for r in C:
    r['med'] = int('defeated_medusa' in r['ach']); r['asc'] = int(r['death'] == 'ascended')
by = collections.defaultdict(list)
for r in C: by[r['name']].append(r)
rows = []
for name, g in by.items():
    g.sort(key=lambda r: int(r.get('endtime', 0)))
    for k, r in enumerate(g):
        rows.append(dict(name=name, role=r['role'], med=r['med'], asc=r['asc'], lg=np.log1p(k)))
df = pd.DataFrame(rows)
SKIP = int(os.environ.get('SKIP', 0))
if SKIP: df = df[df.lg >= np.log1p(SKIP)].reset_index(drop=True)
roles = sorted(df.role.unique())
rng = np.random.default_rng(1)
gh_x, gh_w = np.polynomial.hermite_e.hermegauss(40); gh_w = gh_w / gh_w.sum()
out = {}
for y in ('med', 'asc'):
    X = pd.get_dummies(df.role).astype(float)[roles]
    X['lg'] = df.lg
    exog = X.values
    ident = pd.factorize(df.name)[0]
    exog_vc = np.zeros((len(df), ident.max() + 1)); exog_vc[np.arange(len(df)), ident] = 1
    from scipy import sparse
    m = BinomialBayesMixedGLM(df[y].values, exog, sparse.csr_matrix(exog_vc), ident=np.zeros(ident.max() + 1, dtype=int),
                              vcp_p=2.0, fe_p=3.0)
    res = m.fit_vb()
    fe, fesd = res.fe_mean, res.fe_sd
    sd, sdsd = np.exp(res.vcp_mean[0]), res.vcp_sd[0]
    # typical practice: the average log game number in the pool
    lg0 = df.lg.mean()
    def rate(a, s, b):
        z = a + b * lg0
        return float((1 / (1 + np.exp(-(z + s * gh_x)))) @ gh_w)
    res_roles = {}
    draws = []
    for _ in range(400):
        f = rng.normal(fe, fesd); s = np.exp(rng.normal(res.vcp_mean[0], res.vcp_sd[0]))
        draws.append([rate(f[i], s, f[-1]) for i in range(len(roles))])
    draws = np.array(draws)
    for i, r in enumerate(roles):
        res_roles[r] = dict(rate=100 * rate(fe[i], sd, fe[-1]), lo=100 * np.percentile(draws[:, i], 2.5), hi=100 * np.percentile(draws[:, i], 97.5))
    out[y] = dict(roles=res_roles, player_sd=float(sd), practice=float(fe[-1]), practice_sd=float(fesd[-1]))
    print(y, 'player sd', round(sd, 2), 'practice', round(fe[-1], 3))
    for r in sorted(res_roles, key=lambda k: -res_roles[k]['rate']):
        v = res_roles[r]; print(f'  {r:4} {v["rate"]:.2f}  [{v["lo"]:.2f}, {v["hi"]:.2f}]')
json.dump(out, open(os.environ.get('OUT', 'data/adjusted.json'), 'w'), indent=1)
