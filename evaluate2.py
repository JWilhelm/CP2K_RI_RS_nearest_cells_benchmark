"""evaluate2.py: G0W0@PBE of fcc crystals, 4x4x4 k mesh. The k points (x,x,x) and (x,0,0) of the primitive cell are equivalent.
Largest difference of the energies of a level between them, in meV, between the points of the k mesh and on them, current CP2K
and with the fix. Levels that CP2K marks as unreliable (* or m) at one of the two k points, in one of the two versions, are only counted."""
import glob, os, re
def rd(f):
    r = {}; k = None
    for l in open(f, errors='replace'):
        if 'coordinate:' in l: k = tuple(round(float(x), 4) for x in l.split('coordinate:')[1].split()[:3]); r[k] = []
        m = re.match(r'\s+(\d+) \((occ|vir)\)\s+\d+\s+(.*)', l)
        if m and (m[2] == 'occ' or not r[k] or r[k][-1][0] == 'occ'):
            v = m[3].split(); r[k].append((m[2], [float(x) for x in v[:5]], len(v) > 5))
    return r
def table(mesh, root='runs/fcc_crystals'):
    out = []
    for d in sorted(glob.glob(f'{root}/*/{mesh}')):
        o = [f'{d}/{b}/bandstructure_SCF_and_G0W0' for b in ('master', 'fixed')]
        if not all(os.path.exists(x) for x in o): out.append((os.path.basename(os.path.dirname(d)), None)); continue
        a, b = (rd(f'{d}/{v}/bandstructure_SCF_and_G0W0') for v in ('master', 'fixed'))
        shift = 0 if mesh == 'gamma_centred' else .5
        on = lambda x: all(abs(4*c-shift-round(4*c-shift)) < 1e-3 for c in x)
        res = {}; n = marked = 0
        for k in a:
            if not (k[0] == k[1] == k[2] and k[0] > 0) or (k[0], 0., 0.) not in a: continue
            q = (k[0], 0., 0.); w = 'on' if on(k) and on(q) else 'off'
            for i in range(len(a[k])):
                n += 1; bad = any(r[p][i][2] for r in (a, b) for p in (k, q)); marked += bad
                for nm, c in (('PBE', 0), ('X', 2), ('GW', 4)):
                    if nm == 'GW' and bad: continue
                    for tag, r in (('before', a), ('after', b)):
                        v = 1000*abs(r[k][i][1][c]-r[q][i][1][c]); key = f'{nm} {w} {tag}'
                        if v > res.get(key, (-1,))[0]: res[key] = (round(v), k[0], i+1, len(a[k])-1)
        out.append((os.path.basename(os.path.dirname(d)), res, marked, n))
    return out
if __name__ == '__main__':
    for m in ('gamma_centred', 'default_mesh'):
        print(m, ': exchange between mesh points before, after, on them before, after | GW same | levels marked of all | largest GW after: x, level, number of occupied')
        for r in table(m):
            if r[1] is None: print('%-26s not finished' % r[0]); continue
            g = lambda n: ' '.join('%5s' % r[1].get(f'{n} {w} {t}', ('-',))[0] for w in ('off', 'on') for t in ('before', 'after'))
            print('%-26s' % r[0], g('X'), '|', g('GW'), '| %d of %d |' % r[2:], r[1].get('GW off after'), 'PBE', g('PBE'))
