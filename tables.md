### G₀W₀@PBE, equivalent k points (x,x,x) and (x,0,0), Γ-centred 4x4x4 mesh

Largest difference in meV. Levels that CP2K marks as unreliable (analytic continuation) in one of the runs are left out of the G₀W₀ columns and counted in the last column.

| crystal | exchange, current CP2K master | exchange, pull request | G₀W₀, current CP2K master | G₀W₀, pull request | PBE | levels marked |
|---|---:|---:|---:|---:|---:|---:|
| AlAs_GTH_q3_q5 | 256 | 10 | 20 | 3 | 0 | 10 of 40 |
| AlP | 214 | 11 | 18 | 3 | 0 | 12 of 40 |
| AlSb_GTH_q3_q5 | 276 | 11 | 17 | 3 | 0 | 13 of 40 |
| BN_cubic | 274 | 22 | 46 | 6 | 0 | 11 of 40 |
| BP | 373 | 18 | 27 | 4 | 0 | 13 of 40 |
| C | 452 | 32 | 63 | 6 | 0 | 13 of 40 |
| CdS_zincblende_GTH_q20_q6 | 190 | 11 | 62 | 10 | 0 | 87 of 112 |
| CdTe_GTH_q20_q6 | 230 | 9 | 31 | 6 | 0 | 86 of 112 |
| GaAs_GTH_q21_q5 | 349 | 10 | 16 | 4 | 0 | 89 of 112 |
| GaP_GTH_q21_q5 | 303 | 10 | 12 | 1 | 0 | 84 of 112 |
| Ge | 431 | 14 | all marked | all marked | 0 | 40 of 40 |
| InP_GTH_q21_q5 | 282 | 8 | 32 | 1 | 0 | 88 of 112 |
| LiCl | 86 | 11 | 31 | 6 | 0 | 16 of 48 |
| LiF | 68 | 8 | 15 | 4 | 0 | 16 of 48 |
| MgO | 143 | 9 | 27 | 4 | 1 | 40 of 72 |
| NaCl | 60 | 9 | 22 | 5 | 0 | 40 of 72 |
| Si | 324 | 15 | 33 | 8 | 0 | 18 of 40 |
| SiC | 190 | 19 | 20 | 3 | 0 | 16 of 40 |
| ZnS_GTH_q20_q6 | 196 | 11 | 70 | 4 | 0 | 62 of 112 |
| ZnSe_GTH_q20_q6 | 234 | 12 | 26 | 3 | 0 | 85 of 112 |

### G₀W₀@PBE, equivalent k points (x,x,x) and (x,0,0), shifted 4x4x4 mesh

Largest difference in meV. Levels that CP2K marks as unreliable (analytic continuation) in one of the runs are left out of the G₀W₀ columns and counted in the last column.

| crystal | exchange, current CP2K master | exchange, pull request | G₀W₀, current CP2K master | G₀W₀, pull request | PBE | levels marked |
|---|---:|---:|---:|---:|---:|---:|
| AlAs_GTH_q3_q5 | 400 | 628 | 7 | 15 | 6 | 36 of 40 |
| AlP | 329 | 528 | 32 | 53 | 3 | 14 of 40 |
| AlSb_GTH_q3_q5 | 454 | 694 | 2 | 9 | 11 | 39 of 40 |
| BN_cubic | 226 | 413 | 42 | 71 | 4 | 10 of 40 |
| BP | 521 | 757 | 18 | 13 | 12 | 35 of 40 |
| C | 399 | 639 | 55 | 97 | 11 | 28 of 40 |
| CdS_zincblende_GTH_q20_q6 | 234 | 478 | 22 | 47 | 6 | 93 of 112 |
| CdTe_GTH_q20_q6 | 294 | 574 | 21 | 53 | 7 | 93 of 112 |
| GaAs_GTH_q21_q5 | 638 | 972 | all marked | all marked | 17 | 112 of 112 |
| GaP_GTH_q21_q5 | 479 | 737 | 36 | 58 | 15 | 88 of 112 |
| Ge | 873 | 1212 | all marked | all marked | 26 | 40 of 40 |
| InP_GTH_q21_q5 | 470 | 795 | all marked | all marked | 11 | 112 of 112 |
| LiCl | 35 | 108 | 7 | 32 | 2 | 16 of 48 |
| LiF | 28 | 56 | 14 | 22 | 1 | 16 of 48 |
| MgO | 100 | 218 | 27 | 65 | 2 | 40 of 72 |
| NaCl | 19 | 60 | 7 | 24 | 1 | 40 of 72 |
| Si | 584 | 847 | 1 | 9 | 15 | 39 of 40 |
| SiC | 381 | 559 | 38 | 63 | 5 | 21 of 40 |
| ZnS_GTH_q20_q6 | 227 | 426 | 18 | 47 | 4 | 95 of 112 |
| ZnSe_GTH_q20_q6 | 369 | 576 | 24 | 60 | 5 | 94 of 112 |

### G₀W₀@PBE on 4x4x4 meshes against a Γ-centred 8x8x8 mesh

Mean absolute difference in meV over the occupied and the lowest empty band along the band path, levels not marked by CP2K. The 8x8x8 mesh was computed with the pull request.

| crystal | mesh | exchange, current CP2K master | exchange, pull request | G₀W₀, current CP2K master | G₀W₀, pull request | gap, current CP2K master (eV) | gap, pull request (eV) | gap, 8x8x8 (eV) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| AlAs_GTH_q3_q5 | Γ-centred | 89 | 104 | 32 | 29 | 2.026 | 2.026 | 2.062 |
| AlAs_GTH_q3_q5 | shifted | 150 | 150 | 86 | 44 | 1.862 | 1.942 | 2.062 |
| AlP | Γ-centred | 68 | 81 | 31 | 28 | 2.243 | 2.243 | 2.282 |
| AlP | shifted | 131 | 124 | 81 | 30 | 2.087 | 2.178 | 2.282 |
| AlSb_GTH_q3_q5 | Γ-centred | 97 | 115 | 29 | 27 | 1.649 | 1.650 | 1.663 |
| AlSb_GTH_q3_q5 | shifted | 158 | 162 | 73 | 41 | 1.499 | 1.556 | 1.663 |
| BN_cubic | Γ-centred | 53 | 47 | 45 | 39 | 6.231 | 6.232 | 6.295 |
| BN_cubic | shifted | 140 | 104 | 125 | 29 | 6.012 | 6.167 | 6.295 |
| BP | Γ-centred | 94 | 103 | 35 | 33 | 2.147 | 2.155 | 2.179 |
| BP | shifted | 194 | 179 | 86 | 40 | 1.965 | 2.041 | 2.179 |
| C | Γ-centred | 86 | 72 | 55 | 47 | 5.517 | 5.519 | 5.578 |
| C | shifted | 196 | 154 | 125 | 38 | 5.294 | 5.412 | 5.578 |
| CdS_zincblende_GTH_q20_q6 | Γ-centred | 23 | 22 | 81 | 84 | 1.834 | 1.834 | 1.933 |
| CdS_zincblende_GTH_q20_q6 | shifted | 41 | 37 | 63 | 16 | 1.799 | 1.830 | 1.933 |
| CdTe_GTH_q20_q6 | Γ-centred | 31 | 32 | 54 | 54 | 1.426 | 1.426 | 1.490 |
| CdTe_GTH_q20_q6 | shifted | 46 | 44 | 56 | 16 | 1.388 | 1.402 | 1.490 |
| GaAs_GTH_q21_q5 | Γ-centred | 52 | 58 | 50 | 51 | 1.135 | 1.135 | 1.201 |
| GaAs_GTH_q21_q5 | shifted | 72 | 80 | all marked | all marked | 1.032 | 1.053 | 1.201 |
| GaP_GTH_q21_q5 | Γ-centred | 40 | 45 | 43 | 41 | 2.125 | 2.125 | 2.180 |
| GaP_GTH_q21_q5 | shifted | 65 | 66 | 74 | 34 | 2.007 | 2.062 | 2.180 |
| Ge | Γ-centred | 179 | 199 | all marked | all marked | 0.599 | 0.599 | 0.496 |
| Ge | shifted | 234 | 269 | all marked | all marked | 0.402 | 0.439 | 0.496 |
| InP_GTH_q21_q5 | Γ-centred | 38 | 42 | 61 | 62 | 1.134 | 1.134 | 1.152 |
| InP_GTH_q21_q5 | shifted | 58 | 62 | 57 | 18 | 1.078 | 1.102 | 1.152 |
| LiCl | Γ-centred | 19 | 13 | 16 | 13 | 8.494 | 8.495 | 8.501 |
| LiCl | shifted | 40 | 24 | 69 | 11 | 8.321 | 8.439 | 8.501 |
| LiF | Γ-centred | 11 | 8 | 8 | 7 | 14.317 | 14.317 | 14.314 |
| LiF | shifted | 24 | 15 | 48 | 8 | 14.213 | 14.264 | 14.314 |
| MgO | Γ-centred | 17 | 14 | 31 | 27 | 7.619 | 7.619 | 7.635 |
| MgO | shifted | 42 | 30 | 93 | 21 | 7.388 | 7.501 | 7.635 |
| NaCl | Γ-centred | 9 | 5 | 12 | 9 | 7.648 | 7.648 | 7.654 |
| NaCl | shifted | 17 | 11 | 52 | 7 | 7.518 | 7.605 | 7.654 |
| Si | Γ-centred | 110 | 130 | 32 | 31 | 1.122 | 1.128 | 1.142 |
| Si | shifted | 193 | 194 | 72 | 37 | 0.966 | 1.033 | 1.142 |
| SiC | Γ-centred | 68 | 80 | 53 | 50 | 2.247 | 2.247 | 2.320 |
| SiC | shifted | 139 | 135 | 98 | 37 | 2.099 | 2.192 | 2.320 |
| ZnS_GTH_q20_q6 | Γ-centred | 105 | 104 | 36 | 34 | 3.307 | 3.307 | 3.342 |
| ZnS_GTH_q20_q6 | shifted | 43 | 38 | 81 | 25 | 3.166 | 3.226 | 3.342 |
| ZnSe_GTH_q20_q6 | Γ-centred | 36 | 36 | 64 | 62 | 2.149 | 2.149 | 2.217 |
| ZnSe_GTH_q20_q6 | shifted | 51 | 48 | 76 | 24 | 2.056 | 2.099 | 2.217 |

### HSE06, equivalent lines of the band path

Largest difference in meV, occupied and two lowest empty bands, Γ-centred meshes.

| material | current CP2K master | pull request |
|---|---:|---:|
| AlN | 2.3 | 0.1 |
| C | 16.2 | 0.7 |
| GaAs | 9.8 | 0.4 |
| Kr | 0.9 | 0.1 |
| MgO | 18.2 | 18.2 |
| MoS2 | not computed | not computed |
| NaCl | 10.0 | 10.0 |
| Si | 9.9 | 0.1 |
| WSe2 | not computed | not computed |
| ZnO | 6.9 | 0.3 |

### G₀W₀@PBE of monolayers (periodic in x and y), equivalent lines of the band path, 6x6 mesh

Largest difference in meV, occupied and lowest empty band. Levels that CP2K marks as unreliable are left out of the G₀W₀ columns.

| monolayer | exchange, current CP2K master | exchange, pull request | G₀W₀, current CP2K master | G₀W₀, pull request | PBE | levels marked (pull request) |
|---|---:|---:|---:|---:|---:|---:|
| MoS2 | 43 | 7 | 16 | 16 | 0 | 197 of 336 |
| WSe2 | 54 | 8 | 29 | 26 | 0 | 198 of 336 |
