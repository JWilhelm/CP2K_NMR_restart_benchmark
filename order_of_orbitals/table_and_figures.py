#!/usr/bin/env python3
"""Iterations of the linear response solver and run times from timing/*/*/run.out.gz and accuracy/*/*/*/run.out.gz; draws the two figures."""
import glob
import gzip
import os
import re

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator

HERE = os.path.dirname(os.path.abspath(__file__))
plt.rcParams.update({"font.family": "Liberation Sans", "font.size": 9})
LEGEND = dict(frameon=True, fancybox=False, edgecolor="black", facecolor="white", framealpha=1, fontsize=8)


def read(run):
    text = gzip.open(os.path.join(HERE, "timing", run, "run.out.gz"), "rt", errors="replace").read()
    steps = [int(n) for n in re.findall(r"solver converged in\s+(\d+) iterations", text)]
    total = re.findall(r"^ CP2K  .*\s(\S+)$", text, re.M)
    checksum = re.findall(r"CheckSum Shifts\s*=?\s*(\S+)|TOT:checksum\s+(\S+)", text)
    return len(steps), sum(steps), float(total[-1]), next((x for x in checksum[-1] if x), "") if checksum else ""


def steps_of_all_equations(system, version, eps):
    """iterations of every linear equation in the folder accuracy"""
    text = gzip.open(os.path.join(HERE, "accuracy", system, version, "EPS_" + eps, "run.out.gz"), "rt", errors="replace").read()
    return [int(n) for n in re.findall(r"solver converged in\s+(\d+) iterations", text)]


def iterations(system, version, eps):
    steps = steps_of_all_equations(system, version, eps)
    return sum(steps) / len(steps)


def total_iterations(system, version, eps):
    return sum(steps_of_all_equations(system, version, eps))


def tensor(system, version, eps):
    """all elements of the shielding tensors (NMR) or of the g tensor (EPR) in ppm"""
    path, = glob.glob(os.path.join(HERE, "accuracy", system, version, "EPS_" + eps, "*.data"))
    text = open(path).read()
    if "SIGMA TOTAL" in text:
        blocks = re.findall(r"SIGMA TOTAL\n((?:.*\n){3})", text)
        return [float(x) for block in blocks for x in re.findall(r"=\s*(-?[\d.]+)", block)]
    block = text.split("gtensor_total")[1].split("delta_g")[0]
    return [1e6 * float(x) for x in re.findall(r"=\s*(-?[\d.]+)", block)]


def bars(ax, groups, series, colors, unit, step, top, digits=0):
    width = 0.8 / len(series)
    for i, (label, values) in enumerate(series):
        x = [k + (i - (len(series) - 1) / 2) * width for k in range(len(groups))]
        ax.bar(x, values, width * 0.95, color=colors[i], label=label, zorder=3)
        for a, b in zip(x, values):
            ax.text(a, b + 0.015 * top, f"{b:.{digits}f}", ha="center", va="bottom", fontsize=7,
                    bbox=dict(facecolor="white", edgecolor="none", pad=0.6), zorder=4)
    ax.set_xticks(range(len(groups)), groups)
    ax.set(ylabel=unit, ylim=(0, top))
    ax.yaxis.set_major_locator(MultipleLocator(step))
    ax.grid(True, color="0.85", linewidth=0.5)
    ax.set_axisbelow(True)


def main():
    with open(os.path.join(HERE, "table.md"), "w") as f:
        f.write("| run | linear equations | iterations | total time (s) | sum of the tensors |\n|---|---|---|---|---|\n")
        for path in sorted(glob.glob(os.path.join(HERE, "timing", "*", "*", "run.out.gz"))):
            run = os.path.relpath(os.path.dirname(path), os.path.join(HERE, "timing"))
            f.write(f"| {run} | " + " | ".join(str(x) for x in read(run)) + " |\n")

    systems = [("water32", "Liquid water\n(NMR, 32 H$_2$O)"), ("tempo_epr", "TEMPO radical\n(EPR, 29 atoms)")]
    runs = [("Without restart files", "{}/current_CP2K_master_first"),
            ("Restarted, current CP2K master", "{}/current_CP2K_master_restart"),
            ("Restarted, this pull request", "{}/restart_files_restart")]
    colors = ["#7f8c8d", "#c0392b", "#1e8449"]
    fig, axes = plt.subplots(1, 2, figsize=(6.6, 3.0), constrained_layout=True)
    for ax, column, unit, step, top, title in ((axes[0], 1, "Iterations of the linear response solver", 2000, 8000, "(a) Iterations"),
                                               (axes[1], 2, "Total run time on 16 cores (s)", 50, 150, "(b) Run time")):
        bars(ax, [s[1] for s in systems], [(label, [read(r.format(s[0]))[column] for s in systems]) for label, r in runs],
             colors, unit, step, top)
        ax.set_title(title, loc="left", fontsize=9)
    axes[0].legend(loc="upper right", **LEGEND)
    fig.savefig(os.path.join(HERE, "restart.png"), dpi=200)

    with open(os.path.join(HERE, "accuracy", "table.md"), "w") as f:
        f.write("Largest error of a tensor element against the iterations of the solver\n\n| system | EPS | iterations, current CP2K master | error (ppm) "
                "| iterations, preconditioner | error (ppm) |\n|---|---|---|---|---|---|\n")
        for system in ("quartz72", "water32", "tempo_epr", "no2_epr", "no_epr"):
            folders = [os.path.basename(x)[4:] for x in glob.glob(os.path.join(HERE, "accuracy", system, "preconditioner", "EPS_*"))]
            folders.sort(key=float, reverse=True)
            exact = tensor(system, "preconditioner", folders[-1])
            for eps in folders:
                f.write(f"| {system} | {eps} |")
                for version in ("current_CP2K_master", "preconditioner"):
                    error = max(abs(a - b) for a, b in zip(tensor(system, version, eps), exact))
                    f.write(f" {total_iterations(system, version, eps)} | {error:.3f} |")
                f.write("\n")

    systems = [("quartz72", "Quartz\n(NMR)"), ("water32", "Water\n(NMR)"), ("tempo_epr", "TEMPO\n(EPR)"), ("no2_epr", "NO$_2$\n(EPR)"),
               ("no_epr", "NO\n(EPR)")]
    tight = {"quartz72": "1E-9", "water32": "1E-10"}
    fig, axes = plt.subplots(1, 3, figsize=(9.0, 3.0), constrained_layout=True, width_ratios=[5, 5, 2.6])
    data = {}
    for system, _ in systems:
        exact = tensor(system, "preconditioner", tight.get(system, "1E-11"))
        for version in ("current_CP2K_master", "preconditioner"):
            error = max(abs(a - b) for a, b in zip(tensor(system, version, "1E-6"), exact))
            data[system, version] = iterations(system, version, "1E-6"), error
            print(system, version, *data[system, version])
    times = [("quartz72", "Quartz\n(128 cores)", "accuracy/quartz72/{}/EPS_1E-6"), ("water32", "Water\n(16 cores)", "timing/water32/{}_first")]
    for system, _, folder in times:
        for version in ("current_CP2K_master", "preconditioner"):
            text = gzip.open(os.path.join(HERE, folder.format(version), "run.out.gz"), "rt", errors="replace").read()
            data[system, version] += (float(re.findall(r"^ CP2K  .*\s(\S+)$", text, re.M)[-1]),)
            print(system, version, *data[system, version])
    for k, (ax, groups, unit, step, top, digits, title) in enumerate(
            ((axes[0], systems, "Solver iterations per linear equation", 10, 40, 1, "(a) Iterations"),
             (axes[1], systems, "Largest error of a tensor element (ppm)", 20, 100, 1, "(b) Error"),
             (axes[2], [t[:2] for t in times], "Total run time (s)", 200, 1000, 0, "(c) Run time"))):
        bars(ax, [s[1] for s in groups],
             [(label, [data[s[0], version][k] for s in groups])
              for label, version in (("Current CP2K master", "current_CP2K_master"), ("This pull request", "preconditioner"))],
             ["#c0392b", "#1e8449"], unit, step, top, digits=digits)
        ax.tick_params(axis="x", labelsize=7.5)
        ax.set_title(title, loc="left", fontsize=9)
    axes[0].legend(loc="upper right", **LEGEND)
    fig.savefig(os.path.join(HERE, "preconditioner.png"), dpi=200)


if __name__ == "__main__":
    main()
