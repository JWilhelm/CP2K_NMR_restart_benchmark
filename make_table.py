#!/usr/bin/env python3
"""Compares the restarted run of every case with its reference and writes table_all_cases.md.

Compared are all numbers of the property files (shielding tensor in ppm, g tensor, polarisability, spin-spin coupling);
a case is wrong when one tensor element differs by more than TOLERANCE from the reference, or when the run stops."""
import glob
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TOLERANCE = {"NMR": 0.1, "EPR": 0.1, "POLAR": 0.1, "SPINSPIN": 0.1}
UNIT = {"NMR": "ppm", "EPR": "ppm", "POLAR": "angstrom^3", "SPINSPIN": "Hz"}


def prop_of(case):
    return "EPR" if "epr" in case else "POLAR" if "polar" in case else "SPINSPIN" if "issc" in case else "NMR"


def tensors(run, prop):
    """All tensor elements of all atoms (MD: of all steps)."""
    if prop == "NMR":
        text = "".join(open(f, encoding="utf-8").read() for f in sorted(glob.glob(f"{run}/response-SHIFT-*.data")))
        blocks = text.split("SIGMA TOTAL")[1:]
        return [float(x) for b in blocks for x in re.findall(r"[XYZ][XYZ] =\s*(-?\d+\.\d+|\*+)", b.split("ISOTROPY")[0])]
    out = open(f"{run}/run.out", encoding="utf-8").read() if os.path.exists(f"{run}/run.out") else ""
    if prop == "POLAR":
        return [float(x) for line in re.findall(r"POLAR\| [xyz][xyz],[xyz][xyz],[xyz][xyz]\s+(.*)", out) for x in line.split()][-9:]
    values = []
    for f in sorted(glob.glob(f"{run}/response-*.data")):
        values += [float(x) for x in re.findall(r"-?\d+\.\d+(?:E[-+]\d+)?", open(f, encoding="utf-8").read())]
    return values


def iterations(run):
    p = f"{run}/run.out"
    return sum(int(x) for x in re.findall(r"linear solver converged in\s+(\d+)", open(p, encoding="utf-8").read())) if os.path.exists(p) else 0


def main():
    versions = sys.argv[1:] or ["current_CP2K_master", "pull_request"]
    lines = ["| test case | property | " + " | ".join(f"largest error, {v}" for v in versions) + " | "
             + " | ".join(f"solver iterations (reference / restarted), {v}" for v in versions) + " |",
             "|" + "---|" * (2 + 2 * len(versions))]
    wrong = {v: [] for v in versions}
    cases = sorted(os.listdir(f"{HERE}/cases"))
    for c in cases:
        prop, errs, its = prop_of(c), [], []
        for v in versions:
            d = f"{HERE}/runs/{v}/{c}"
            a, b = tensors(f"{d}/reference", prop), tensors(f"{d}/restarted", prop)
            if a and len(a) == len(b):
                e = max(abs(x - y) for x, y in zip(a, b))
                errs.append(f"{e:.4f} {UNIT[prop]}")
                if e > TOLERANCE[prop]:
                    wrong[v].append(c)
                    errs[-1] = f"**{errs[-1]}**"
            else:
                errs.append(f"**no result ({len(a)} / {len(b)} values)**")
                wrong[v].append(c)
            its.append(f"{iterations(d + '/reference')} / {iterations(d + '/restarted')}")
        lines.append(f"| {c} | {prop} | " + " | ".join(errs + its) + " |")
    text = "\n".join(lines) + "\n\n" + "".join(f"{v}: wrong in {len(wrong[v])} of {len(cases)} cases\n\n" for v in versions)
    open(f"{HERE}/table_all_cases.md", "w", encoding="utf-8").write(text)
    print(text)


if __name__ == "__main__":
    main()
