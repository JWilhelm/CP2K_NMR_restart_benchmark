#!/usr/bin/env python3
"""Sign change of a localized orbital whose weighted sum of coefficients, sum over mu of mu/nao*C_mu, is zero (review of the fix).

usage: sign_of_an_orbital_with_zero_sum.py geometry <cp2k.psmp>
       sign_of_an_orbital_with_zero_sum.py run <version> <cp2k.psmp>
       sign_of_an_orbital_with_zero_sum.py table <version> [<version> ...]

geometry: turns H2O, NH3 and CH2O about the axis (1,2,3) until this sum is zero for one localized orbital (zero_sum/geometries.json).
run:      for every molecule on 1, 2 and 4 MPI ranks: first_run writes wave function, localized orbitals and response functions; then
          the same calculation once with these localized orbitals and once with the sign of the zero-sum orbital changed in
          the file of the localized orbitals; each with RESTART F (reference) and RESTART T (restarted).
table:    writes table_sign_of_an_orbital_with_zero_sum.md."""
import glob
import json
import math
import os
import shutil
import struct
import subprocess
import sys

from make_inputs import CH2O, H2O, NH3, cp2k_input
from make_table import iterations, tensors

HERE = os.path.dirname(os.path.abspath(__file__))
ZERO = f"{HERE}/zero_sum"
MOLECULES = {"H2O": H2O[1:] + H2O[:1], "NH3": NH3[1:] + NH3[:1], "CH2O": CH2O}  # hydrogen first: only then the sum has a zero
RANKS = [1, 2, 4]
STEP = 15.0  # degrees between two geometries of the first scan
LARGEST_SUM = 1.0E-6  # the comparison of the reviewed commit allows a difference of SQRT(EPS) = 1E-5
OPTIONS = dict(read_localized=True)
TOLERANCE = 0.1  # ppm


def turned(atoms, angle):
    axis = [x / math.sqrt(14.0) for x in (1.0, 2.0, 3.0)]
    c, s = math.cos(math.radians(angle)), math.sin(math.radians(angle))
    out = []
    for el, *r in atoms:
        d = sum(a * x for a, x in zip(axis, r))
        cross = [axis[1] * r[2] - axis[2] * r[1], axis[2] * r[0] - axis[0] * r[2], axis[0] * r[1] - axis[1] * r[0]]
        out.append((el, *[c * x + s * y + (1.0 - c) * d * a for x, y, a in zip(r, cross, axis)]))
    return out


def with_all_digits(text, atoms):
    """make_inputs writes 8 decimals of the positions; the zero of the sum needs more."""
    head, tail = text.split("    &COORD\n")
    coord = "".join(f"      {el:2s} {x:18.14f} {y:18.14f} {z:18.14f}\n" for el, x, y, z in atoms)
    return head + "    &COORD\n" + coord + "    &END COORD\n" + tail.split("    &END COORD\n")[1]


def cp2k(folder, text, binary, ranks):
    os.makedirs(folder, exist_ok=True)
    with open(f"{folder}/run.inp", "w", encoding="utf-8") as f:
        f.write(text)
    env = os.environ | dict(OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1")
    with open(f"{folder}/run.stdout", "w", encoding="utf-8") as f:
        subprocess.run(["nice", "-n", "10", "mpirun", "--bind-to", "none", "-n", str(ranks), binary, "-i", "run.inp", "-o", "run.out"],
                       cwd=folder, env=env, stdout=f, stderr=f, check=False)


def records(path):
    data, i, out = open(path, "rb").read(), 0, []
    while i < len(data):
        n = struct.unpack("<i", data[i:i + 4])[0]
        out.append(data[i + 4:i + 4 + n])
        i += n + 8
    return out


def orbitals(path):
    """The last nmo records of the file of the localized orbitals: one orbital each."""
    r = records(path)
    n = len(r[-1])
    out = []
    while len(r[-1]) == n:
        out.insert(0, struct.unpack(f"<{n // 8}d", r.pop()))
    return out


def weighted_sum(c):
    return sum((i + 1) / len(c) * x for i, x in enumerate(c))


def change_sign(path, j):
    r = records(path)
    k = len(r) - len(orbitals(path)) + j
    r[k] = struct.pack(f"<{len(r[k]) // 8}d", *[-x for x in struct.unpack(f"<{len(r[k]) // 8}d", r[k])])
    with open(path, "wb") as f:
        for x in r:
            f.write(struct.pack("<i", len(x)) + x + struct.pack("<i", len(x)))


def localized(folder):
    return max(glob.glob(f"{folder}/response-LOC_HOMO*.wfn"), key=os.path.getmtime)


def same_orbital(c, candidates):
    """The candidate that is most similar to c, with the sign of c."""
    dot = [sum(a * b for a, b in zip(c, d)) for d in candidates]
    cosine = [x / math.sqrt(sum(b * b for b in d)) for x, d in zip(dot, candidates)]
    j = max(range(len(dot)), key=lambda i: abs(cosine[i]))
    return j, [math.copysign(1.0, dot[j]) * x for x in candidates[j]]


def geometry(binary):
    found = {}
    for name, atoms in MOLECULES.items():
        def at(angle):
            folder = f"{ZERO}/scan"
            shutil.rmtree(folder, ignore_errors=True)
            a = turned(atoms, angle)
            text = with_all_digits(cp2k_input(a, False, False, opt=OPTIONS), a)
            cp2k(folder, text.replace("MAX_ITER 100\n", "MAX_ITER 1\n"), binary, 2)
            return orbitals(localized(folder))
        old = at(0.0)
        brackets = []
        for k in range(1, int(180.0 / STEP) + 1):
            new = [same_orbital(c, o) for o in [at(k * STEP)] for c in old]
            for c, (_, d) in zip(old, new):
                if weighted_sum(c) * weighted_sum(d) < 0:
                    brackets.append((min(abs(weighted_sum(c)), abs(weighted_sum(d))), (k - 1) * STEP, k * STEP, c, d))
            old = [d for _, d in new]
        _, a, b, ca, cb = max(brackets)  # the clearest change of sign
        fa, fb = weighted_sum(ca), weighted_sum(cb)
        for _ in range(40):
            m = (a * fb - b * fa) / (fb - fa)
            j, cm = same_orbital(ca, at(m))
            fm = weighted_sum(cm)
            print(name, f"angle {m:.10f} orbital {j + 1} sum {fm:.3e}", flush=True)
            if abs(fm) < LARGEST_SUM:
                break
            if fm * fb < 0:
                a, fa = b, fb
            else:
                fa *= 0.5
            b, fb = m, fm
        else:
            sys.exit(f"no zero found for {name}")
        found[name] = dict(angle=m, orbital=j)
    shutil.rmtree(f"{ZERO}/scan")
    with open(f"{ZERO}/geometries.json", "w", encoding="utf-8") as f:
        json.dump(found, f, indent=1)


def run(version, binary):
    with open(f"{ZERO}/geometries.json", encoding="utf-8") as f:
        found = json.load(f)
    for name, g in found.items():
        atoms = turned(MOLECULES[name], g["angle"])
        for ranks in RANKS:
            case = f"{ZERO}/runs/{version}/{name}_{ranks}_ranks"
            shutil.rmtree(case, ignore_errors=True)
            first = f"{case}/first_run"
            cp2k(first, with_all_digits(cp2k_input(atoms, False, False, opt=OPTIONS), atoms), binary, ranks)
            c = orbitals(localized(first))[g["orbital"]]
            info = dict(orbital=g["orbital"] + 1, sum=weighted_sum(c), largest_coefficient=max(abs(x) for x in c))
            # columns of the response to (dk-dl) x p are the first nao-long records after the header and nmo
            info["largest_response"] = max(max(abs(x) for x in struct.unpack(f"<{len(c)}d", records(p)[2 + g["orbital"]]))
                                           for p in glob.glob(f"{first}/response-RESTART-nmr_dxp-?.lr"))
            for sign in ("same_sign", "changed_sign"):
                for r in ("reference", "restarted"):
                    folder = f"{case}/{sign}/{r}"
                    os.makedirs(folder)
                    for p in glob.glob(f"{first}/response*"):
                        if not p.endswith(".data") and ".bak" not in p and (r == "restarted" or not p.endswith(".lr")):
                            shutil.copy(p, folder)
                    if sign == "changed_sign":
                        change_sign(localized(folder), g["orbital"])
                    cp2k(folder, with_all_digits(cp2k_input(atoms, r == "restarted", True, opt=OPTIONS), atoms), binary, ranks)
                    used = orbitals(localized(folder))[g["orbital"]]
                    info[f"{sign}_{r}_used_sign"] = math.copysign(1.0, sum(a * b for a, b in zip(c, used)))
            with open(f"{case}/orbital.json", "w", encoding="utf-8") as f:
                json.dump(info, f, indent=1)
            for p in glob.glob(f"{case}/**/response*", recursive=True):
                if not p.endswith(".data"):
                    os.remove(p)
            print(version, name, ranks, "done", flush=True)


def table(versions):
    lines = ["| molecule | MPI ranks | orbital | weighted sum | its largest coefficient | its largest response coefficient | sign | "
             + " | ".join(f"largest error (ppm), {v} | iterations (reference / restarted), {v}" for v in versions) + " |",
             "|" + "---|" * (7 + 2 * len(versions))]
    wrong = {v: 0 for v in versions}
    n = 0
    for name in MOLECULES:
        for ranks in RANKS:
            for sign, factor in (("same_sign", 1.0), ("changed_sign", -1.0)):
                n += 1
                cells = []
                for v in versions:
                    case = f"{ZERO}/runs/{v}/{name}_{ranks}_ranks"
                    with open(f"{case}/orbital.json", encoding="utf-8") as f:
                        info = json.load(f)
                    assert info[f"{sign}_reference_used_sign"] == info[f"{sign}_restarted_used_sign"] == factor
                    a, b = (tensors(f"{case}/{sign}/{r}", "NMR") for r in ("reference", "restarted"))
                    if a and len(a) == len(b):
                        e = max(abs(x - y) for x, y in zip(a, b))
                        text = f"{e:.4f}"
                    else:
                        e, text = float("inf"), f"no result ({len(a)} / {len(b)} values)"
                    if e > TOLERANCE:
                        wrong[v] += 1
                        text = f"**{text}**"
                    cells += [text, " / ".join(str(iterations(f"{case}/{sign}/{r}")) for r in ("reference", "restarted"))]
                lines.append(f"| {name} | {ranks} | {info['orbital']} | {info['sum']:.1e} | {info['largest_coefficient']:.2f} | "
                             f"{info['largest_response']:.2f} | {sign.replace('_', ' ')} | " + " | ".join(cells) + " |")
    text = "\n".join(lines) + "\n\n" + "".join(f"{v}: wrong in {wrong[v]} of {n} cases\n\n" for v in versions)
    with open(f"{HERE}/table_sign_of_an_orbital_with_zero_sum.md", "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    if sys.argv[1] == "geometry":
        geometry(sys.argv[2])
    elif sys.argv[1] == "run":
        run(sys.argv[2], sys.argv[3])
    else:
        table(sys.argv[2:])
