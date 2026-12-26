"""Figure of the pull request. (a) largest difference of G0W0@PBE levels between the equivalent k points (x,x,x) and (x,0,0),
Gamma-centred 4x4x4 mesh, between the mesh points; (b) mean difference of the shifted 4x4x4 mesh from the 8x8x8 mesh.
Run in this folder. Crystals in which every level is marked as unreliable are printed by name."""
import re, sys, glob
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator
from evaluate2 import table, rd
plt.rcParams.update({'font.family': 'sans-serif', 'font.sans-serif': ['Liberation Sans', 'Arial', 'DejaVu Sans'], 'font.size': 9})
name = lambda c: re.sub(r'(_cubic|_zincblende|_GTH.*)', '', c)
A = []
for r in table('gamma_centred'):
    if r[1] is None: print('(a) not finished:', r[0]); continue
    if 'GW off before' not in r[1]: print('(a) all levels marked:', r[0]); continue
    A.append((name(r[0]), r[1]['GW off before'][0], r[1]['GW off after'][0]))
B = []
for d in sorted(glob.glob('runs/dense_mesh/*')):
    c = d.split('/')[-1]
    try:
        ref = rd(f'{d}/bandstructure_SCF_and_G0W0'); s = [rd(f'runs/fcc_crystals/{c}/default_mesh/{v}/bandstructure_SCF_and_G0W0') for v in ('master', 'fixed')]
    except FileNotFoundError: print('(b) not finished:', c); continue
    e = ([], [])
    for k in ref:
        if not all(k in x for x in s): continue
        for i in range(len(ref[k])):
            if any(x[k][i][2] for x in [ref, *s]): continue
            for j in (0, 1): e[j].append(1000*abs(s[j][k][i][1][4]-ref[k][i][1][4]))
    if not e[0]: print('(b) all levels marked:', c); continue
    B.append((name(c), sum(e[0])/len(e[0]), sum(e[1])/len(e[1])))
fig, ax = plt.subplots(1, 2, figsize=(9, 3.6), layout='constrained')
for a, D, lab, t in ((ax[0], A, '(a)', 'Largest difference between\nequivalent k points (meV)'), (ax[1], B, '(b)', 'Mean absolute difference\nfrom the 8×8×8 mesh (meV)')):
    for j, (l, c) in enumerate((('current CP2K', '#d95f02'), ('this pull request', '#1b6ca8'))):
        a.bar([i+(j-.5)*.4 for i in range(len(D))], [d[j+1] for d in D], .4, label=l, color=c)
    a.set_xticks(range(len(D)), [d[0] for d in D], rotation=60, ha='right', rotation_mode='anchor'); a.set_ylabel(t)
    top = max(max(d[1:]) for d in D); a.set_ylim(0, 1.25*top); a.yaxis.set_major_locator(MultipleLocator(10 if top < 70 else 20))
    a.grid(True, color='0.85', linewidth=.5); a.set_axisbelow(True)
    a.text(.02, .97, lab, transform=a.transAxes, va='top', fontweight='bold')
    a.legend(loc='upper right', frameon=True, fancybox=False, edgecolor='black', facecolor='white', framealpha=1)
for t, D in (('a', A), ('b', B)):
    print(t, *['%s %.0f -> %.0f' % d for d in D], sep='; '); print(t, 'smaller in %d of %d' % (sum(d[2] < d[1] for d in D), len(D)))
fig.savefig('figure_pr.png', dpi=200)
