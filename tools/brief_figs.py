"""Run every tools/brief_fig_NN.py in order from the briefing root and report failures."""
import glob, os, subprocess, sys
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
bad = []
for p in sorted(glob.glob(os.path.join(ROOT, 'tools', 'brief_fig_*.py'))):
    r = subprocess.run([sys.executable, '-IB', p], cwd=ROOT, capture_output=True, text=True)
    print(('ok   ' if r.returncode == 0 else 'FAIL ') + os.path.basename(p))
    if r.returncode:
        bad.append(os.path.basename(p)); print(r.stderr.strip().splitlines()[-1] if r.stderr.strip() else '')
print(f'{len(bad)} failed' + (': ' + ', '.join(bad) if bad else ''))
sys.exit(1 if bad else 0)
