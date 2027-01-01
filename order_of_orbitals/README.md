# CP2K, NMR and EPR: order, signs and energies of the localized orbitals

Calculations for two pull requests to CP2K (`PROPERTIES%LINRES`). Names of the folders: `current_CP2K_master` = CP2K of 1 January 2027 (commit fce2e02e1c),
`restart_files` = with the pull request on the restart files, `preconditioner` = with the pull request on the preconditioner `FULL_ALL`, `both` = with both.

* **Restart files**: a restarted calculation gives the localized orbitals the order and signs of the calculation that wrote the files, so that the files can be used.
* **Preconditioner**: each localized orbital i gets its own energy <i|H|i> instead of the i-th eigenvalue of H.

## Systems

Quartz (72 atoms, NMR), liquid water (32 H2O, NMR), TEMPO radical (29 atoms, EPR), NO2 and NO (EPR); all electrons (GAPW), BLYP, `EPS 1.0E-6` in LINRES unless given. Inputs: `inputs`.

## Folders

* `timing`: run time of calculations without restart (`_first`) and restarted with the same input (`_restart`), all at the same time on one node of their own (two AMD EPYC
  7763), 16 cores each. Table: `table.md`. Figure: `restart.png`.
* `accuracy`: the same converged wavefunction, `EPS` of the solver from 1E-4 to 1E-11. Errors of the tensors against the number of iterations: `accuracy/table.md`.
  Figure: `preconditioner.png` (EPS 1E-6).
* `cases_34`: the 34 test cases of this repository (moved atoms, molecular dynamics, other functional, other cell, stopped runs, ...), each with the largest error and the number of
  iterations: `cases_34/table.md`. With the restart files alone three cases need more iterations than the current CP2K master, with both changes none.
* `half_cell`: two H2O whose distance changes from just below to just above half the cell between the two runs, so that the nearest periodic image of an orbital center changes.
* `other_preconditioners`: formaldehyde, `EPS 1.0E-10`, with three preconditioners, current CP2K master and the pull request on `FULL_ALL`. Only `FULL_ALL` changes.
* `restart_regtest`: the CP2K regtest `regtest-nmr-4/ch4-gapw-restart-1` with and without the pull request on the restart files. `RESTART_FILE_NAME` is once the full name
  (`ch4-gapw-1-RESTART-nmr_p.lr`) and once the beginning of the names (`ch4-gapw-1-`). Sum of the shifts ("CheckSum Shifts"): with the pull request 332.896 ppm for both;
  with the current CP2K master 358.904 ppm with the full name (no file is found) and 387.293 ppm with the beginning of the names.
* `localization_message`: what CP2K prints at the end of the localization, for every method, `MAX_ITER` 0, 2 and 5000, 1 and 3 MPI ranks (two H₂O molecules); `table.txt`.
  `first_commit_only` is the pull request without its second commit: the message is that of the current CP2K master.
* `regtests_run_time.txt`: run times of the changed regtests.
* `patch_of_Growl1234`: the patch `cp2k-linres-restart.patch` of Growl1234 (cp2k/cp2k#7282), without its regtests. Three molecules restarted with unchanged input, and the regtest
  `regtest-nmr-4/h2o-no2-states-1_rst` as it was before cp2k/cp2k#7604, in which six sets of random signs of the orbitals were set in the restarted run (`change_signs_for_the_test.diff`).
* `pressure_of_MP2`: the solver is also used for the forces and the stress of MP2, RPA and TDDFT; here the two regtests `H2O_dh_stress`, whose reference values change. Table: `table.md`.
* `forces_of_RPA_32_H2O`: forces of RPA with low scaling, 32 H2O, two values of `EPS_CONV`; both versions give the same forces.
* `quartz`: NMR of quartz (72 atoms), 1 and 4 nodes with 128 cores each. `restart_files_*_restart`: the localization stops at `MAX_ITER` without convergence, so the second run has other orbitals and the files are not used.
* `regtests_converged.txt`, `regtests_epr_converged.txt`: values of the CP2K regtests as they are (`asis`) and with a converged solver
  (`regtest-nmr-5/h2o-gapw-4` before its input was changed in cp2k/cp2k#7611).
* `table_and_figures.py` writes the tables and draws the figures; `scripts`: scripts of the runs.
