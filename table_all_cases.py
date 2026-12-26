"""Writes tables.md: all test cases, current CP2K master against the pull request. Run in this folder (uses runs/)."""
import glob, os
from evaluate2 import table, rd
from vs_dense import errors
from bands_equivalent import split
from monolayers import differences
o = []
for mesh, t in (('gamma_centred', 'Γ-centred 4x4x4 mesh'), ('default_mesh', 'shifted 4x4x4 mesh')):
    o += [f'### G₀W₀@PBE, equivalent k points (x,x,x) and (x,0,0), {t}', '',
          'Largest difference in meV. Levels that CP2K marks as unreliable (analytic continuation) in one of the runs are left out of the G₀W₀ columns and counted in the last column.', '',
          '| crystal | exchange, current CP2K master | exchange, pull request | G₀W₀, current CP2K master | G₀W₀, pull request | PBE | levels marked |', '|---|---:|---:|---:|---:|---:|---:|']
    for r in table(mesh, 'runs/fcc_crystals'):
        if r[1] is None: o.append(f'| {r[0]} | not finished | | | | | |'); continue
        g = lambda n, v: r[1].get(f'{n} off {v}', ('all marked',))[0]
        o.append(f'| {r[0]} | {g("X","before")} | {g("X","after")} | {g("GW","before")} | {g("GW","after")} | {g("PBE","after")} | {r[2]} of {r[3]} |')
    o.append('')
o += ['### G₀W₀@PBE on 4x4x4 meshes against a Γ-centred 8x8x8 mesh', '',
      'Mean absolute difference in meV over the occupied and the lowest empty band along the band path, levels not marked by CP2K. The 8x8x8 mesh was computed with the pull request.', '',
      '| crystal | mesh | exchange, current CP2K master | exchange, pull request | G₀W₀, current CP2K master | G₀W₀, pull request | gap, current CP2K master (eV) | gap, pull request (eV) | gap, 8x8x8 (eV) |', '|---|---|---:|---:|---:|---:|---:|---:|---:|']
for c, m, a, b, ref in errors('runs'):
    f = lambda x: '%.0f' % x if x is not None else 'all marked'
    o.append(f'| {c} | {"Γ-centred" if m == "gamma_centred" else "shifted"} | {f(a[0])} | {f(b[0])} | {f(a[1])} | {f(b[1])} | {a[2]:.3f} | {b[2]:.3f} | {ref:.3f} |')
o += ['', '### HSE06, equivalent lines of the band path', '', 'Largest difference in meV, occupied and two lowest empty bands, Γ-centred meshes.', '',
      '| material | current CP2K master | pull request |', '|---|---:|---:|']
for d in sorted(glob.glob('runs/HSE06/*')):
    v = []
    for b in ('master', 'fixed'):
        f = f'{d}/{b}/bands.bs'; v.append('%.1f' % split(f)[0][0] if os.path.exists(f) else 'not computed')
    o.append(f'| {os.path.basename(d)} | {v[0]} | {v[1]} |')
o += ['', '### G₀W₀@PBE of monolayers (periodic in x and y), equivalent lines of the band path, 6x6 mesh', '', 'Largest difference in meV, occupied and lowest empty band. Levels that CP2K marks as unreliable are left out of the G₀W₀ columns.', '',
      '| monolayer | exchange, current CP2K master | exchange, pull request | G₀W₀, current CP2K master | G₀W₀, pull request | PBE | levels marked (pull request) |', '|---|---:|---:|---:|---:|---:|---:|']
for c in ('MoS2', 'WSe2'):
    (a, _, _), (b, marked, n) = (differences(f'runs/two_dimensional/{c}/{v}/bandstructure_SCF_and_G0W0') for v in ('master', 'fixed'))
    o.append(f'| {c} | {a["exchange"]:.0f} | {b["exchange"]:.0f} | {a["G0W0"]:.0f} | {b["G0W0"]:.0f} | {b["PBE"]:.0f} | {marked} of {n} |')
open('tables.md', 'w').write('\n'.join(o)+'\n')
