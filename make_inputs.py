#!/usr/bin/env python3
"""Writes all inputs of the test set for cp2k/cp2k#2425 (linear-response restart files read by a changed calculation).

Every case has three runs in cases/<case>/:
  first_run       writes the restart files (geometry 1)
  reference       the second calculation with RESTART F: it reads the wave function of first_run, but no response functions
  restarted       the second calculation, reading wave function and response functions of first_run
The case table CASES was fixed after a pilot run of three of its cases and before all other runs; it is the full test set;
the last two cases were added after a code review and before they were run.
"""
import os
import random

PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cases")

H2O = [("O", 0.0, 0.0, 0.0), ("H", 0.757, 0.586, 0.0), ("H", -0.757, 0.586, 0.0)]
CH4 = [("C", 0.0, 0.0, 0.0), ("H", 0.63, 0.63, 0.63), ("H", -0.63, -0.63, 0.63),
       ("H", -0.63, 0.63, -0.63), ("H", 0.63, -0.63, -0.63)]
CH2O = [("C", 0.0, 0.0, 0.0), ("O", 0.0, 0.0, 1.21), ("H", 0.94, 0.0, -0.59), ("H", -0.94, 0.0, -0.59)]
C2H2 = [("C", 0.0, 0.0, 0.60), ("C", 0.0, 0.0, -0.60), ("H", 0.0, 0.0, 1.66), ("H", 0.0, 0.0, -1.66)]
NH3 = [("N", 0.0, 0.0, 0.0), ("H", 0.94, 0.0, 0.38), ("H", -0.47, 0.81, 0.38), ("H", -0.47, -0.81, 0.38)]
HF = [("F", 0.0, 0.0, 0.0), ("H", 0.0, 0.0, 0.92)]
O2 = [("O", 0.0, 0.0, 0.60), ("O", 0.0, 0.0, -0.60)]
NO = [("N", 0.0, 0.0, -0.58), ("O", 0.0, 0.0, 0.58)]
W2 = [("O", 0.0, 0.0, 0.0), ("H", 0.757, 0.586, 0.0), ("H", -0.757, 0.586, 0.0),
      ("O", 0.0, 2.9, 0.4), ("H", 0.0, 3.5, 1.15), ("H", 0.0, 3.5, -0.35)]

# name, atoms, displacement of every atom in Angstrom (random direction), options
CASES = [
    # shielding tensors, changed atomic positions
    ("h2o_gpw_0.01A", H2O, 0.01, dict(method="GPW")),
    ("h2o_gpw_0.05A", H2O, 0.05, dict(method="GPW")),
    ("h2o_gpw_0.10A", H2O, 0.10, dict(method="GPW")),
    ("h2o_gapw_0.01A", H2O, 0.01, {}),
    ("h2o_gapw_0.05A", H2O, 0.05, {}),
    ("h2o_gapw_0.10A", H2O, 0.10, {}),
    ("ch4_gapw_0.05A", CH4, 0.05, {}),
    ("ch4_gapw_gauge_r_0.05A", CH4, 0.05, dict(gauge="R")),
    ("ch4_gapw_gauge_atom_0.05A", CH4, 0.05, dict(gauge="ATOM")),
    ("nh3_gapw_0.05A", NH3, 0.05, {}),
    ("hf_gapw_0.05A", HF, 0.05, {}),
    ("ch2o_gapw_0.05A", CH2O, 0.05, {}),
    ("c2h2_gapw_center_atom_0.05A", C2H2, 0.05, dict(center="ATOM")),
    ("h2o_dimer_gapw_0.05A", W2, 0.05, {}),
    ("h2o_dimer_gapw_two_molecules_0.05A", W2, 0.05, dict(selected=True)),
    ("o2_gapw_uks_0.05A", O2, 0.05, dict(uks=3)),
    ("h2o_gapw_center_common_0.05A", H2O, 0.05, dict(center="COMMON")),
    # something else than the positions changes
    ("h2o_gapw_blyp_to_pbe", H2O, 0.0, dict(functional2="PBE")),
    ("h2o_gapw_cell_6_to_7A", H2O, 0.0, dict(cell2=7.0)),
    # molecular dynamics with RESTART T: every step reads the files of the step before
    ("h2o_gapw_md", H2O, 0.0, dict(md=2)),
    # second run stopped after the responses to p and r x p, then started again
    ("h2o_gapw_stopped_after_rxp_0.05A", H2O, 0.05, dict(stopped_after_rxp=True)),
    # nothing changes: the restarted run must give the same numbers and be cheap
    ("h2o_gapw_same_geometry", H2O, 0.0, {}),
    ("ch4_gapw_same_geometry", CH4, 0.0, {}),
    ("h2o_dimer_gapw_same_geometry", W2, 0.0, {}),
    # nothing changes and the localized orbitals are read as well (LOCALIZE%RESTART T)
    ("h2o_gapw_same_geometry_localized_orbitals_read", H2O, 0.0, dict(read_localized=True)),
    ("ch4_gapw_same_geometry_localized_orbitals_read", CH4, 0.0, dict(read_localized=True)),
    ("h2o_dimer_gapw_same_geometry_localized_orbitals_read", W2, 0.0, dict(read_localized=True)),
    # first run stopped by WALLTIME while the responses to (dk-dl) x p are solved, then started again, nothing changes
    ("h2o_dimer_gapw_stopped_in_dxp", W2, 0.0, dict(read_localized=True)),
    # other properties that read the files
    ("no_gapw_epr_0.05A", NO, 0.05, dict(uks=2, prop="EPR")),
    ("h2o_gapw_polar_0.05A", H2O, 0.05, dict(prop="POLAR")),
    ("ch4_gpw_polar_0.05A", CH4, 0.05, dict(method="GPW", prop="POLAR")),
    # does not read the files
    ("h2o_gapw_issc_0.05A", H2O, 0.05, dict(prop="SPINSPIN")),
    # same localized orbitals, but other centres or a smaller EPS: the files must not be used (added after a code review)
    ("h2o_gapw_center_wannier_to_atom_localized_orbitals_read", H2O, 0.0, dict(read_localized=True, center2="ATOM")),
    ("h2o_gapw_eps_1e-4_to_1e-10_localized_orbitals_read", H2O, 0.0, dict(read_localized=True, eps1="1.0E-4")),
]


def displaced(atoms, d, seed):
    rnd = random.Random(seed)
    out = []
    for el, *r in atoms:
        v = [rnd.gauss(0, 1) for _ in range(3)]
        n = sum(x * x for x in v)**0.5
        out.append((el, *[a + d * x / n for a, x in zip(r, v)]))
    return out


def cp2k_input(atoms, restart, wfn_restart, functional="BLYP", cell=6.0, opt=None):
    o = opt or {}
    method = o.get("method", "GAPW")
    prop = o.get("prop", "NMR")
    gauge = o.get("gauge", "R_AND_STEP_FUNCTION")
    center = o.get("center", "WANNIER")
    uks = o.get("uks")
    rst = "T" if restart else "F"
    s = f"""&GLOBAL
  PRINT_LEVEL LOW
  PROJECT response
  RUN_TYPE {'MD' if o.get('md') else 'LINEAR_RESPONSE'}
&END GLOBAL

&FORCE_EVAL
  METHOD QS
  &DFT
    BASIS_SET_FILE_NAME {'GTH_BASIS_SETS' if method == 'GPW' else 'EMSL_BASIS_SETS'}
    POTENTIAL_FILE_NAME {'GTH_POTENTIALS' if method == 'GPW' else 'POTENTIAL'}
"""
    if uks:
        s += f"    LSD\n    MULTIPLICITY {uks}\n"
    s += f"""    &MGRID
      CUTOFF 250
    &END MGRID
    &QS
      EPS_DEFAULT 1.0E-12
      METHOD {method}
    &END QS
    &SCF
      EPS_SCF 1.0E-7
      MAX_SCF 60
      SCF_GUESS {'RESTART' if wfn_restart else 'ATOMIC'}
      &OT
        MINIMIZER DIIS
        PRECONDITIONER FULL_ALL
      &END OT
      &OUTER_SCF
        EPS_SCF 1.0E-7
        MAX_SCF 5
      &END OUTER_SCF
    &END SCF
    &XC
      &XC_FUNCTIONAL {functional}
      &END XC_FUNCTIONAL
    &END XC
  &END DFT
  &PROPERTIES
    &LINRES
      EPS 1.0E-10
      MAX_ITER 100
      PRECONDITIONER FULL_ALL
      RESTART {rst}
"""
    if o.get("selected"):
        s = s.replace("PRECONDITIONER FULL_ALL\n      RESTART", "PRECONDITIONER FULL_SINGLE_INVERSE\n      RESTART")
    if prop in ("NMR", "EPR"):
        s += f"""      &CURRENT
        GAUGE {gauge}
        ORBITAL_CENTER {center}
"""
        if o.get("selected"):
            s += "        SELECTED_STATES_ATOM_RADIUS 1.0\n        SELECTED_STATES_ON_ATOM_LIST 1 2 3\n"
        s += "      &END CURRENT\n"
    s += "      &LOCALIZE\n        EPS_LOCALIZATION 1.0E-8\n        MAX_ITER 1000\n"
    if o.get("read_localized"):
        s += f"        RESTART {'T' if wfn_restart else 'F'}\n        &PRINT\n          &LOC_RESTART\n          &END LOC_RESTART\n        &END PRINT\n"
    s += "      &END LOCALIZE\n"
    if prop == "NMR":
        s += "      &NMR\n        INTERPOLATE_SHIFT F\n        &PRINT\n          &SHIELDING_TENSOR\n          &END SHIELDING_TENSOR\n        &END PRINT\n      &END NMR\n"
    elif prop == "EPR":
        s += "      &EPR\n        &PRINT\n          &G_TENSOR\n            &XC\n              &XC_FUNCTIONAL BLYP\n              &END XC_FUNCTIONAL\n            &END XC\n          &END G_TENSOR\n        &END PRINT\n      &END EPR\n"
    elif prop == "POLAR":
        s += "      &POLAR\n        DO_RAMAN T\n        &PRINT\n          &POLAR_MATRIX\n          &END POLAR_MATRIX\n        &END PRINT\n      &END POLAR\n"
    elif prop == "SPINSPIN":
        s += "      &SPINSPIN\n        &PRINT\n          &K_MATRIX\n          &END K_MATRIX\n        &END PRINT\n      &END SPINSPIN\n"
    s += """      &PRINT
        &RESTART
        &END RESTART
      &END PRINT
    &END LINRES
  &END PROPERTIES
"""
    s += f"""  &SUBSYS
    &CELL
      ABC {cell} {cell} {cell}
    &END CELL
    &COORD
"""
    for el, x, y, z in atoms:
        s += f"      {el:2s} {x:12.8f} {y:12.8f} {z:12.8f}\n"
    s += "    &END COORD\n"
    for el in sorted({a[0] for a in atoms}):
        if method == "GPW":
            q = dict(H=1, C=4, O=6)[el]
            s += f"    &KIND {el}\n      BASIS_SET DZVP-GTH\n      POTENTIAL GTH-BLYP-q{q}\n    &END KIND\n"
        else:
            s += f"    &KIND {el}\n      BASIS_SET 6-31Gx\n      LEBEDEV_GRID 50\n      POTENTIAL ALL\n      RADIAL_GRID 50\n    &END KIND\n"
    s += "  &END SUBSYS\n&END FORCE_EVAL\n"
    if o.get("md"):
        s += f"""
&MOTION
  &MD
    ENSEMBLE NVE
    STEPS {o['md']}
    TEMPERATURE 1000
    TIMESTEP 1.0
  &END MD
&END MOTION
"""
    return s


def main():
    for i, (name, atoms, d, o) in enumerate(CASES):
        second = displaced(atoms, d, 2425 + i)
        o2 = o | dict(center=o.get("center2", o.get("center", "WANNIER")))
        f2, c2 = o.get("functional2", "BLYP"), o.get("cell2", 6.0)
        runs = dict(first_run=cp2k_input(atoms, False, False, opt=o),
                    reference=cp2k_input(second, False, True, f2, c2, o2),
                    restarted=cp2k_input(second, True, True, f2, c2, o2))
        runs["first_run"] = runs["first_run"].replace("EPS 1.0E-10", f"EPS {o.get('eps1', '1.0E-10')}")
        for run, text in runs.items():
            os.makedirs(f"{PATH}/{name}/{run}", exist_ok=True)
            with open(f"{PATH}/{name}/{run}/run.inp", "w", encoding="utf-8") as f:
                f.write(text)


if __name__ == "__main__":
    main()
