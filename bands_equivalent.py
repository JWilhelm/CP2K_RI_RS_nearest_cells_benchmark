"""HSE06 bands: largest difference (meV) of the occupied levels and the two lowest empty ones between symmetry-equivalent
lines GAMMA-A and GAMMA-A_x of the band path (special points with the same name up to a suffix _x)."""
import glob, re, os
def rd(f):
    sp = []; pts = []
    for l in open(f):
        m = re.match(r'#\s+Special point\s+\d+\s+(\S+)\s+(\S+)\s+(\S+)\s+(\S+)', l)
        if m: sp.append(m[4])
        elif re.match(r'#\s+Point', l): pts.append([])
        elif not l.startswith('#') and l.strip(): v = l.split(); pts[-1].append((float(v[1]), float(v[2])))
    return sp, pts
def lines(f):
    sp, p = rd(f); n = (len(p)-1)//(len(sp)-1); r = {}
    for i in range(len(sp)-1):
        s = p[i*n:(i+1)*n+1]; a, b = sp[i], sp[i+1]
        if b.startswith('GAMMA'): a, b, s = b, a, s[::-1]
        if a.startswith('GAMMA'): r.setdefault(b, s)
    return r
def split(f):
    L = lines(f); best = (-1,); n = 0
    for a in L:
        for b in L:
            if a >= b or a.split('_')[0] != b.split('_')[0]: continue
            n += 1; nocc = sum(o > .5 for _, o in L[a][0])
            for i, (x, y) in enumerate(zip(L[a], L[b])):
                for j in range(min(nocc+2, len(x))):
                    d = 1000*abs(x[j][0]-y[j][0])
                    if d > best[0]: best = (d, i, j+1, nocc)
    return best, n
