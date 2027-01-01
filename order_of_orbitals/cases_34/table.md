| test case | property | largest error, current CP2K master | largest error, restart files | largest error, both pull requests | solver iterations (reference / restarted), current CP2K master | solver iterations (reference / restarted), restart files | solver iterations (reference / restarted), both pull requests |
|---|---|---|---|---|---|---|---|
| c2h2_gapw_center_atom_0.05A | NMR | 0.0021 ppm | 0.0038 ppm | 0.0023 ppm | 180 / 182 | 180 / 194 | 153 / 151 |
| ch2o_gapw_0.05A | NMR | 0.0072 ppm | 0.0153 ppm | 0.0066 ppm | 374 / 382 | 374 / 429 | 324 / 316 |
| ch4_gapw_0.05A | NMR | 0.0007 ppm | 0.0019 ppm | 0.0014 ppm | 181 / 181 | 181 / 172 | 142 / 135 |
| ch4_gapw_gauge_atom_0.05A | NMR | 0.0019 ppm | 0.0018 ppm | 0.0009 ppm | 182 / 181 | 182 / 171 | 142 / 135 |
| ch4_gapw_gauge_r_0.05A | NMR | 0.0018 ppm | 0.0017 ppm | 0.0015 ppm | 182 / 182 | 182 / 171 | 143 / 136 |
| ch4_gapw_same_geometry | NMR | 0.0017 ppm | 0.0021 ppm | 0.0001 ppm | 180 / 183 | 180 / 6 | 132 / 6 |
| ch4_gapw_same_geometry_localized_orbitals_read | NMR | 0.0000 ppm | 0.0000 ppm | 0.0000 ppm | 178 / 6 | 178 / 6 | 132 / 6 |
| ch4_gpw_polar_0.05A | POLAR | 0.0000 angstrom^3 | 0.0000 angstrom^3 | 0.0000 angstrom^3 | 27 / 27 | 27 / 27 | 24 / 24 |
| h2o_dimer_gapw_0.05A | NMR | 0.0037 ppm | 0.0055 ppm | 0.0043 ppm | 387 / 391 | 387 / 476 | 357 / 347 |
| h2o_dimer_gapw_same_geometry | NMR | 0.0040 ppm | 0.0083 ppm | 0.0004 ppm | 373 / 379 | 373 / 6 | 319 / 6 |
| h2o_dimer_gapw_same_geometry_localized_orbitals_read | NMR | 0.0000 ppm | 0.0000 ppm | 0.0000 ppm | 466 / 6 | 466 / 6 | 319 / 6 |
| h2o_dimer_gapw_stopped_in_dxp | NMR | 0.0000 ppm | 0.0057 ppm | 0.0001 ppm | 466 / 392 | 466 / 168 | 319 / 125 |
| h2o_dimer_gapw_two_molecules_0.05A | NMR | 0.0048 ppm | 0.0051 ppm | 0.0051 ppm | 545 / 567 | 545 / 530 | 545 / 530 |
| h2o_gapw_0.01A | NMR | 0.0096 ppm | 0.0061 ppm | 0.0020 ppm | 198 / 200 | 198 / 182 | 166 / 158 |
| h2o_gapw_0.05A | NMR | 0.0038 ppm | 0.0060 ppm | 0.0054 ppm | 194 / 196 | 194 / 187 | 171 / 165 |
| h2o_gapw_0.10A | NMR | 0.0100 ppm | 0.0106 ppm | 0.0039 ppm | 197 / 201 | 197 / 191 | 176 / 170 |
| h2o_gapw_blyp_to_pbe | NMR | 0.0040 ppm | 0.0034 ppm | 0.0009 ppm | 178 / 182 | 178 / 162 | 147 / 135 |
| h2o_gapw_cell_6_to_7A | NMR | 0.0030 ppm | 0.0023 ppm | 0.0054 ppm | 181 / 184 | 181 / 159 | 150 / 136 |
| h2o_gapw_center_common_0.05A | NMR | 0.0027 ppm | 0.0038 ppm | 0.0106 ppm | 55 / 58 | 55 / 49 | 51 / 45 |
| h2o_gapw_center_wannier_to_atom_localized_orbitals_read | NMR | 0.0032 ppm | 0.0032 ppm | 0.0042 ppm | 122 / 96 | 122 / 96 | 108 / 89 |
| h2o_gapw_eps_1e-4_to_1e-10_localized_orbitals_read | NMR | 0.0031 ppm | 0.0031 ppm | 0.0019 ppm | 179 / 162 | 179 / 162 | 149 / 138 |
| h2o_gapw_issc_0.05A | SPINSPIN | 0.0000 Hz | 0.0000 Hz | 0.0000 Hz | 401 / 401 | 401 / 401 | 360 / 360 |
| h2o_gapw_md | NMR | 0.0050 ppm | 0.0078 ppm | 0.0043 ppm | 585 / 591 | 585 / 557 | 510 / 494 |
| h2o_gapw_polar_0.05A | POLAR | 0.0000 angstrom^3 | 0.0000 angstrom^3 | 0.0000 angstrom^3 | 32 / 32 | 32 / 32 | 28 / 28 |
| h2o_gapw_same_geometry | NMR | 0.0062 ppm | 0.0050 ppm | 0.0000 ppm | 180 / 179 | 180 / 6 | 149 / 6 |
| h2o_gapw_same_geometry_localized_orbitals_read | NMR | 0.0000 ppm | 0.0000 ppm | 0.0000 ppm | 179 / 6 | 179 / 6 | 149 / 6 |
| h2o_gapw_stopped_after_rxp_0.05A | NMR | 0.0049 ppm | 0.0050 ppm | 0.0039 ppm | 194 / 193 | 194 / 102 | 171 / 100 |
| h2o_gpw_0.01A | NMR | 0.0041 ppm | 0.0043 ppm | 0.0110 ppm | 157 / 154 | 157 / 143 | 130 / 119 |
| h2o_gpw_0.05A | NMR | 0.0035 ppm | 0.0038 ppm | 0.0089 ppm | 164 / 166 | 164 / 153 | 138 / 133 |
| h2o_gpw_0.10A | NMR | 0.0046 ppm | 0.0059 ppm | 0.0017 ppm | 173 / 173 | 173 / 168 | 142 / 141 |
| hf_gapw_0.05A | NMR | 0.0051 ppm | 0.0040 ppm | 0.0098 ppm | 188 / 193 | 188 / 178 | 167 / 161 |
| nh3_gapw_0.05A | NMR | 0.0033 ppm | 0.0055 ppm | 0.0026 ppm | 189 / 191 | 189 / 176 | 163 / 159 |
| no_gapw_epr_0.05A | EPR | 0.0180 ppm | 0.0290 ppm | 0.0540 ppm | 470 / 470 | 470 / 454 | 322 / 323 |
| o2_gapw_uks_0.05A | NMR | 0.0084 ppm | 0.0121 ppm | 0.0044 ppm | 415 / 422 | 415 / 409 | 303 / 295 |

m0: wrong in 0 of 34 cases

p1: wrong in 0 of 34 cases

p12: wrong in 0 of 34 cases

