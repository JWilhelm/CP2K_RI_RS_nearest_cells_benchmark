"""Mean absolute difference of the 4x4x4 results from the Γ-centred 8x8x8 mesh: exchange (all levels) and G0W0 (levels not marked by CP2K)."""
from evaluate2 import rd
import glob, os
def errors(root):
    F = 'bandstructure_SCF_and_G0W0'; out = []
    for d in sorted(glob.glob(f'{root}/dense_mesh/*')):
        c = os.path.basename(d); ref = rd(f'{d}/{F}')
        runs = {(m, v): rd(f'{root}/fcc_crystals/{c}/{m}/{v}/{F}') for m in ('gamma_centred', 'default_mesh') for v in ('master', 'fixed')}
        gap = lambda s: min(l[1][4] for k in s for l in s[k] if l[0] == 'vir')-max(l[1][4] for k in s for l in s[k] if l[0] == 'occ')
        for m in ('gamma_centred', 'default_mesh'):
            res = []; pair = [runs[m, 'master'], runs[m, 'fixed']]
            for r in pair:
                x = []; g = []
                for k in ref:
                    if any(k not in s for s in pair): continue
                    for i in range(len(ref[k])):
                        x.append(1000*abs(r[k][i][1][2]-ref[k][i][1][2]))
                        if not any(s[k][i][2] for s in [ref, *pair]): g.append(1000*abs(r[k][i][1][4]-ref[k][i][1][4]))
                res.append((sum(x)/len(x), sum(g)/len(g) if g else None, gap(r)))
            out.append((c, m, *res, gap(ref)))
    return out
