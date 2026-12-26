"""G0W0@PBE of the monolayers (periodic in x and y), 6x6 k mesh: largest difference (meV) of a level between equivalent k points,
Gamma-M against Gamma-M_2 and Gamma-K against Gamma-K_2, occupied bands and the lowest empty band. Levels that CP2K marks as unreliable
(* or m) at one of the two k points are left out of the G0W0 value and counted."""
import re
def rd(f):
    r = []
    for l in open(f, errors='replace'):
        if 'coordinate:' in l: r.append((tuple(float(x) for x in l.split('coordinate:')[1].split()[:3]), []))
        m = re.match(r'\s+(\d+) \((occ|vir)\)\s+\d+\s+(.*)', l)
        if m: v = m[3].split(); r[-1][1].append((m[2], [float(x) for x in v[:5]], len(v) > 5))
    return r
def differences(f):
    p = rd(f); best = {'PBE': 0, 'exchange': 0, 'G0W0': 0}; n = marked = 0
    for (a, b, _), levels in p:
        if a <= 0 or not (b == 0 or abs(a-b) < 1e-6): continue
        e = (a, -a) if b == 0 else (2*a, -a)
        other = next((l for k, l in p if abs(k[0]-e[0]) < 2e-3 and abs(k[1]-e[1]) < 2e-3), None)
        if other is None: continue
        for i in range(sum(x[0] == 'occ' for x in levels)+1):
            bad = levels[i][2] or other[i][2]; n += 1; marked += bad
            for name, c in (('PBE', 0), ('exchange', 2), ('G0W0', 4)):
                if not (name == 'G0W0' and bad): best[name] = max(best[name], 1000*abs(levels[i][1][c]-other[i][1][c]))
    return best, marked, n
