| test case | property | largest error, current_CP2K_master | largest error, pull_request | solver iterations (reference / restarted), current_CP2K_master | solver iterations (reference / restarted), pull_request |
|---|---|---|---|---|---|
| c2h2_gapw_center_atom_0.05A | NMR | **41.7443 ppm** | 0.0019 ppm | 180 / 63 | 180 / 185 |
| ch2o_gapw_0.05A | NMR | **442.4479 ppm** | 0.0166 ppm | 391 / 82 | 391 / 393 |
| ch4_gapw_0.05A | NMR | **2.8503 ppm** | 0.0010 ppm | 181 / 51 | 181 / 181 |
| ch4_gapw_gauge_atom_0.05A | NMR | **2.9121 ppm** | 0.0019 ppm | 182 / 50 | 182 / 181 |
| ch4_gapw_gauge_r_0.05A | NMR | **3.8156 ppm** | 0.0022 ppm | 182 / 51 | 182 / 182 |
| ch4_gapw_same_geometry | NMR | **3.1707 ppm** | 0.0018 ppm | 180 / 48 | 180 / 180 |
| ch4_gapw_same_geometry_localized_orbitals_read | NMR | 0.0000 ppm | 0.0000 ppm | 178 / 6 | 178 / 6 |
| ch4_gpw_polar_0.05A | POLAR | 0.0000 angstrom^3 | 0.0000 angstrom^3 | 25 / 25 | 25 / 25 |
| h2o_dimer_gapw_0.05A | NMR | **28.3966 ppm** | 0.0045 ppm | 422 / 73 | 422 / 427 |
| h2o_dimer_gapw_same_geometry | NMR | **20.7546 ppm** | 0.0048 ppm | 398 / 72 | 398 / 402 |
| h2o_dimer_gapw_same_geometry_localized_orbitals_read | NMR | 0.0086 ppm | 0.0086 ppm | 498 / 9 | 498 / 9 |
| h2o_dimer_gapw_stopped_in_dxp | NMR | **0.4249 ppm** | 0.0044 ppm | 498 / 115 | 498 / 391 |
| h2o_dimer_gapw_two_molecules_0.05A | NMR | **no result (54 / 0 values)** | 0.0049 ppm | 544 / 0 | 544 / 566 |
| h2o_gapw_0.01A | NMR | **13.6820 ppm** | 0.0064 ppm | 202 / 59 | 202 / 203 |
| h2o_gapw_0.05A | NMR | **10.1313 ppm** | 0.0069 ppm | 195 / 56 | 195 / 196 |
| h2o_gapw_0.10A | NMR | **9.2878 ppm** | 0.0033 ppm | 198 / 58 | 198 / 200 |
| h2o_gapw_blyp_to_pbe | NMR | **10.4562 ppm** | 0.0031 ppm | 183 / 59 | 183 / 188 |
| h2o_gapw_cell_6_to_7A | NMR | **12.7463 ppm** | 0.0037 ppm | 187 / 53 | 187 / 183 |
| h2o_gapw_center_common_0.05A | NMR | 0.0024 ppm | 0.0024 ppm | 57 / 58 | 57 / 58 |
| h2o_gapw_center_wannier_to_atom_localized_orbitals_read | NMR | **25.5160 ppm** | 0.0040 ppm | 130 / 29 | 130 / 102 |
| h2o_gapw_eps_1e-4_to_1e-10_localized_orbitals_read | NMR | **1.9758 ppm** | 0.0065 ppm | 185 / 42 | 185 / 170 |
| h2o_gapw_issc_0.05A | SPINSPIN | 0.0000 Hz | 0.0000 Hz | 177 / 177 | 177 / 177 |
| h2o_gapw_md | NMR | **25.3922 ppm** | 0.0052 ppm | 596 / 164 | 596 / 585 |
| h2o_gapw_polar_0.05A | POLAR | 0.0000 angstrom^3 | 0.0000 angstrom^3 | 23 / 23 | 23 / 23 |
| h2o_gapw_same_geometry | NMR | **10.4994 ppm** | 0.0028 ppm | 186 / 59 | 186 / 188 |
| h2o_gapw_same_geometry_localized_orbitals_read | NMR | 0.0001 ppm | 0.0001 ppm | 185 / 6 | 185 / 6 |
| h2o_gapw_stopped_after_rxp_0.05A | NMR | **12.4491 ppm** | 0.0051 ppm | 196 / 54 | 196 / 195 |
| h2o_gpw_0.01A | NMR | **18.6699 ppm** | 0.0030 ppm | 157 / 54 | 157 / 157 |
| h2o_gpw_0.05A | NMR | **15.1660 ppm** | 0.0028 ppm | 164 / 56 | 164 / 166 |
| h2o_gpw_0.10A | NMR | **18.1014 ppm** | 0.0050 ppm | 173 / 56 | 173 / 174 |
| hf_gapw_0.05A | NMR | **20.0166 ppm** | 0.0073 ppm | 188 / 56 | 188 / 192 |
| nh3_gapw_0.05A | NMR | **10.2222 ppm** | 0.0028 ppm | 189 / 56 | 189 / 192 |
| no_gapw_epr_0.05A | EPR | **31060.2160 ppm** | 0.0250 ppm | 497 / 111 | 497 / 505 |
| o2_gapw_uks_0.05A | NMR | **39.6303 ppm** | 0.0080 ppm | 425 / 83 | 425 / 426 |

current_CP2K_master: wrong in 27 of 34 cases

pull_request: wrong in 0 of 34 cases

