# RI-RS GW and Hartree-Fock band structures in CP2K: nearest cells R for every pair of grid points

Inputs, outputs and scripts for the CP2K pull request "RI-RS band structures: use the nearest cells R for every pair of grid points".
The tables of all test cases are in [tables.md](tables.md).

![Figure of the pull request](figure_pr.png)

## What is tested

The self-energy at a k point between the points of the k mesh is Σ(k) = Σ_R exp(ik·R) Σ(R). A k mesh gives Σ(R) only up to the lattice vectors of its supercell. The pull request uses, for every pair of grid points, the cell R in which the two points are closest to each other.

1. **Equivalent k points.** In the primitive cell of an fcc crystal, (x,x,x) and (x,0,0) are equivalent, so all energies must be the same. The tables give the largest difference.
2. **Dense mesh.** The bands on 4x4x4 meshes are compared with those on a Γ-centred 8x8x8 mesh, which was computed with the pull request.
3. **HSE06.** Equivalent lines of the band path.

A half-shifted mesh of a primitive fcc cell lacks some symmetries of the crystal. There, equivalent k points differ also in PBE and with the pull request; this difference often becomes larger, while the bands come closer to those of the 8x8x8 mesh.

## Test sets

- G₀W₀@PBE: 20 fcc crystals (AlAs, AlP, AlSb, BN, BP, C, CdS, CdTe, GaAs, GaP, Ge, InP, LiCl, LiF, MgO, NaCl, Si, SiC, ZnS, ZnSe), each on a Γ-centred and on a shifted 4x4x4 mesh. The list was fixed before the runs, all crystals are in the tables. In Ge, and in GaAs on the shifted mesh, CP2K marks all G₀W₀ levels as unreliable (analytic continuation), so only the exchange can be compared there.
- G₀W₀@PBE: monolayers MoS₂ and WSe₂ (periodic in x and y).
- HSE06: AlN, C, GaAs, Kr, MgO, MoS₂, NaCl, Si, WSe₂, ZnO. MoS₂ and WSe₂ were not computed: RI-RS Hartree-Fock with k-points needs at least two k points in every direction.
- NaCl and MgO with HSE06: 10 and 18 meV remain at the L point. L is a point of the k mesh, so they do not come from the choice of the cell. The PBE bands of the G₀W₀@PBE runs of these crystals are equal there. The cause is not known.
- MoS₂ and WSe₂ with G₀W₀@PBE: the differences of the exchange become much smaller, those of the G₀W₀ energies hardly change (16 and 26 meV remain). The cause is not known; more than half of the levels are marked as unreliable.

## Files

- `runs/fcc_crystals/<crystal>/<mesh>/{master,fixed}`, `runs/dense_mesh/<crystal>`, `runs/two_dimensional`, `runs/HSE06`, `runs/run_time`: input, output (`out.gz`) and bands of every run; `master` = CP2K master of 25 December 2026, `fixed` = with the pull request.
- `evaluate2.py`, `vs_dense.py`, `bands_equivalent.py`, `monolayers.py`, `table_all_cases.py`, `figure_pr.py`: evaluation, tables and figure.
- `fix.patch`: the change of the pull request.
