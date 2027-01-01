# CP2K: response functions from the restart files of other orbitals

Benchmark for a fix of [cp2k/cp2k#2425](https://github.com/cp2k/cp2k/issues/2425) (`PROPERTIES%LINRES%RESTART T`).

Newer calculations on the order, signs and energies of the localized orbitals: [order_of_orbitals](order_of_orbitals).

## The error

An NMR or EPR calculation solves the linear response of the occupied orbitals to three kinds of operators: the momentum
p, the angular momentum r x p, and (dk-dl) x p, where dk and dl are the centres of the localized orbitals k and l. The
last kind is solved once for every centre k. Three groups of restart files are written: `*-RESTART-nmr_p.lr`,
`*-RESTART-nmr_rxp.lr` and `*-RESTART-nmr_dxp-1.lr`, `-2.lr`, `-3.lr`. The dxp files also hold the number of centres done.

With `RESTART T` the responses to p and r x p are used as a start and are solved again: they are right. The responses to
(dk-dl) x p are taken from the file **without any check** for all centres the file marks as done. They belong to the
orbitals of the calculation that wrote the file. They are wrong

* when the atoms, the functional or the cell have changed,
* for every step of a molecular dynamics run after the first one,
* **also when nothing has changed**: the localisation starts again and gives the localized orbitals in another order or with
  another sign. Only `LOCALIZE%RESTART T` keeps them.

Two smaller errors are in the same files: a centre whose response had not converged (run stopped by `WALLTIME`) was marked
as done, and a calculation with selected states (`SELECTED_STATES_ON_ATOM_LIST`) stopped with "nmo not consistent"
because the number of columns in the file was compared with the number of all occupied orbitals.

## The fix

A file of (dk-dl) x p holds only the states of centre k of each response function, so its residual cannot be computed and it cannot
be solved again. The files now also contain `EPS`, all coefficients of the orbitals, their centres and the order in which the centres
are solved. A file is used only if these numbers agree with the present calculation and its `EPS` was not larger. Files of older versions
lack them and are not used.

## Test set

34 cases (`make_inputs.py`). 32 were fixed after a pilot run of three of them and before all others: H2O, CH4, NH3, HF, CH2O, C2H2, O2
(triplet), NO (doublet) and the H2O dimer; atoms moved by 0.01, 0.05 or 0.10 Angstrom in random directions (fixed seed); GPW and
GAPW; gauges R, R_AND_STEP_FUNCTION, ATOM; orbital centres WANNIER, ATOM, COMMON; changed functional; changed cell; molecular
dynamics; stopped runs; unchanged geometry; and the properties NMR, EPR, polarisability and spin-spin coupling. Two were added after a
code review and before they were run: other orbital centres and a smaller `EPS` with the same localized orbitals.

Every case has three runs: `first_run` writes the files; `reference` is the second calculation with `RESTART F`; `restarted` is the
same calculation with `RESTART T`. A case is wrong if one tensor element differs by more than 0.1 (ppm, angstrom^3 or Hz) from the
reference or if the run stops.

## Result

| | wrong |
|---|---|
| the current CP2K master | 27 of 34 |
| with the fix | 0 of 34 |

All cases: [table_all_cases.md](table_all_cases.md). The seven cases that were right before: the three with localized orbitals read
from file, `ORBITAL_CENTER COMMON` (no response to (dk-dl) x p), the two polarisabilities (solved again) and the spin-spin coupling
(does not read a file).

## Sign change of one orbital (added after the review of the pull request)

The first version of the fix stored for every orbital, in addition to its centre, only one number: the sum over mu of mu/nao*C_mu. A
reviewer pointed out that this number is zero for some orbitals, and then does not tell C from -C. `sign_of_an_orbital_with_zero_sum.py`
turns H2O, NH3 and CH2O until the sum is zero for one localized orbital (below 1E-8), changes the sign of this orbital in the file of
the localized orbitals (`LOCALIZE%RESTART T`) and compares the restarted calculation with a calculation without response files, on 1, 2
and 4 MPI ranks. In nine of the 18 cases the sign is not changed: there the files must be used.

| | wrong | files used where the sign is the same |
|---|---|---|
| the current CP2K master | 9 of 18 (6 to 20 ppm) | 9 of 9 |
| first version of the fix (one number per orbital) | 9 of 18 (6 to 20 ppm) | 9 of 9 |
| with the fix (all coefficients) | 0 of 18 (at most 0.013 ppm) | 9 of 9 |

All cases: [table_sign_of_an_orbital_with_zero_sum.md](table_sign_of_an_orbital_with_zero_sum.md), files in `zero_sum/`. Rejecting the
files whenever the sum is nearly zero would also have been right, but would have refused the nine valid files.

## What changed while the benchmark was made

* In the first version the reference started from atomic densities instead of the wave function of `first_run`. Shieldings and g
  tensors gave the same verdict, but the two polarisabilities and the spin-spin coupling differed between two runs *without* any
  response restart file. This is another error, not solved here: with orbital transformation, `LOCALIZE` and `PRECONDITIONER FULL_ALL`
  the preconditioner overwrites the localized orbitals, and polarisability and spin-spin coupling then depend on the start orbitals
  (CH4 polarisability in a.u.: 13.93, 12.90, 13.30 on the diagonal, it must be isotropic; 12.15 three times with
  `FULL_SINGLE_INVERSE`). All runs were repeated with the reference that reads the wave function, so that both runs start equally.
* A first version of the fix tested the residual of the response to p_x read from the file. It was right in the first 32 cases, but
  it would accept files written with other orbital centres. It was replaced by the comparison described above and all cases
  were run again; a third time after the order of the centres was added to the comparison; a fourth time, for all 34 cases, after
  the weighted sum was replaced by all coefficients (these are the runs in `runs/pull_request`).
* `h2o_gapw_stopped_after_rxp_0.05A` first copied files of another run into the folder; now the calculation is really stopped after
  the responses to r x p are written.

## How to run

```
python3 make_inputs.py
./run_all.sh <cp2k.psmp> current_CP2K_master 2     # 2 cases at the same time, 2 MPI ranks each
./run_all.sh <cp2k.psmp of the pull request> pull_request 2
python3 make_table.py current_CP2K_master pull_request
python3 sign_of_an_orbital_with_zero_sum.py geometry <cp2k.psmp>
python3 sign_of_an_orbital_with_zero_sum.py run <version> <cp2k.psmp>     # for every version
python3 sign_of_an_orbital_with_zero_sum.py table current_CP2K_master first_commit pull_request
```

Versions: CP2K master of 22 December 2026 (45d27ec), pull request built on aba92eb (no change of the response code between the
two), gfortran 14.3, OpenMPI. Restart and wave function files are not included.

The account name and the scratch path of the cluster in all files are replaced by `user` and `/scratch/...` (`neutral_paths.py`).
