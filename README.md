# RI-RS GW and Hartree-Fock band structures in CP2K: nearest cells R for every pair of grid points

Inputs, outputs and scripts for the CP2K pull request "RI-RS band structures: use the nearest cells R for every pair of grid points".
The tables of all test cases are in [tables.md](tables.md).

![Figure of the pull request](figure_pr.png)

Explanation with derivation and results: [choice_of_cells.pdf](choice_of_cells.pdf) (2 pages). Its figure of the two choices of the cell: [figure_cells.png](figure_cells.png).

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

## Splitting of degenerate valence bands (all-electron)

All-electron G₀W₀@PBE (GAPW, X2C) of BeTe and MgS on a Γ-centred 4x4x4 mesh, computed with a development version of CP2K without and with the change of the pull request. The table gives the largest splitting of levels that are degenerate in PBE, in the highest three occupied bands, over all k points.

| crystal | before (meV) | with the pull request (meV) |
|---|---:|---:|
| BeTe | 205 | 5 |
| MgS | 47 | 4 |

Inputs and bands: `runs/all_electron` (the all-electron basis sets are not published yet and not included); script: `splitting_of_degenerate_levels.py`.

## Run time and memory

Current CP2K master → pull request. Σ_c is the time of all steps of the correlation self-energy, the memory is the peak of one MPI process.

| crystal and mesh | cores (MPI ranks x threads) | run (s) | Σ_c (s) | memory (MiB) |
|---|---|---:|---:|---:|
| Si, 4x4x4, shifted | 1 (1 x 1) | 306 → 310 | 9.2 → 12.6 | 1039 → 1040 |
| Si, 4x4x4, shifted | 8 (1 x 8) | 66 → 69 | 2.6 → 3.4 | 1162 → 1190 |
| Si, 4x4x4, shifted | 8 (8 x 1) | 49 → 49 | 1.5 → 2.0 | 586 → 583 |
| Si, 4x4x4, Γ-centred | 1 (1 x 1) | 295 → 296 | 12.7 → 12.6 | 1040 → 1040 |
| Si, 4x4x4, Γ-centred | 8 (1 x 8) | 57 → 59 | 3.2 → 3.6 | 1170 → 1168 |
| Si, 4x4x4, Γ-centred | 8 (8 x 1) | 47 → 47 | 2.0 → 1.9 | 610 → 610 |
| GaAs, 6x6x6, Γ-centred | 192 (one node) | 1044 → 1058 | 7.7 → 7.5 | 2945 → 2995 |
| GaAs, 6x6x6, shifted | 192 (one node) | 1066 → 1038 | 7.7 → 7.7 | 2883 → 2877 |
| GaAs, 6x6x6, shifted | 768 (four nodes, 192 x 4) | 474 → 440 | 1.8 → 1.9 | 3046 → 3001 |

## Files

- `runs/fcc_crystals/<crystal>/<mesh>/{master,fixed}`, `runs/dense_mesh/<crystal>`, `runs/two_dimensional`, `runs/HSE06`, `runs/run_time`: input, output (`out.gz`) and bands of every run; `master` = CP2K master of 25 December 2026, `fixed` = with the pull request.
- `evaluate2.py`, `vs_dense.py`, `bands_equivalent.py`, `monolayers.py`, `table_all_cases.py`, `figure_pr.py`: evaluation, tables and figure.
- `fix.patch`: the change of the pull request.
