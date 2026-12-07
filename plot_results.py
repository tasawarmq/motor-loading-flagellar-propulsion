"""Generate the two numerical figures for the PRE motor-loading Letter."""

import csv
from pathlib import Path

import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent


def read_table(name):
    with (HERE / name).open(newline="", encoding="utf-8") as stream:
        return [
            {key: float(value) for key, value in row.items()}
            for row in csv.DictReader(stream)
        ]


helix = sorted(read_table("helix_response.csv"), key=lambda row: row["kappa"])
swimmer = sorted(read_table("swimmer_response.csv"), key=lambda row: row["kappa"])
geometries = read_table("geometry_gap.csv")

kappa_h = [row["kappa"] for row in helix]
kappa_s = [row["kappa"] for row in swimmer]

# Figure 2: unequal resistance growth and opposite actuation responses.
fig, axes = plt.subplots(1, 2, figsize=(8.4, 3.2))
fig.subplots_adjust(left=0.12, right=0.88, bottom=0.19, top=0.93, wspace=0.42)

for key, label in [
    ("A_over_A0", r"$A/A_0$"),
    ("absB_over_absB0", r"$|B|/|B_0|$"),
    ("D_over_D0", r"$D/D_0$"),
]:
    axes[0].plot(kappa_h, [row[key] for row in helix], "o-", ms=3, label=label)

for key, label in [
    ("S", r"fixed rotation $S$"),
    ("K", r"motor resistance $K$"),
    ("T", r"fixed torque $S/K$"),
]:
    axes[1].plot(kappa_s, [row[key] for row in swimmer], "o-", ms=3, label=label)

for ax in axes:
    ax.set_xlabel(r"Screening $\kappa=\alpha\ell$")
    ax.axhline(1, ls="--", lw=0.7)
    ax.legend(frameon=False, fontsize=7)

axes[0].set_ylabel("Resistance ratio")
axes[1].set_ylabel("Swimming response ratio")
fig.savefig(HERE / "fig2_mechanism_response.pdf", bbox_inches="tight")
plt.close(fig)

# Figure 3: linear motor response and the geometry-dependent loading range.
fig = plt.figure(figsize=(6.2, 3.4))
ax = fig.add_axes([0.12, 0.18, 0.53, 0.73])
chi_values = [i * 0.03 for i in range(201)]

for kappa in (1, 3, 10):
    row = next(row for row in swimmer if row["kappa"] == kappa)
    response = [
        row["S"] * (1 + chi) / (1 + chi * row["K"])
        for chi in chi_values
    ]
    ax.plot(chi_values, response, "-", lw=1.3, label=rf"$\kappa={kappa:g}$")

ax.axhline(1, ls="--", lw=0.7)
ax.set_xlabel(r"Motor loading $\chi_0$")
ax.set_ylabel(r"$U(\kappa;\chi_0)/U(0;\chi_0)$")
ax.legend(loc="lower left", frameon=False, fontsize=8)

# Compact range panel placed beside the response curves rather than over them.
inset = fig.add_axes([0.73, 0.37, 0.21, 0.48])
for i, (key, label) in enumerate((
    ("chi_k3", r"$\kappa=3$"),
    ("chi_k10", r"$\kappa=10$"),
)):
    values = [row[key] for row in geometries]
    inset.plot([i, i], [min(values), max(values)], lw=1.2)
    inset.plot([i, i], [min(values), max(values)], "o", ms=3)
inset.set_xticks([0, 1], [r"$3$", r"$10$"])
inset.set_ylabel(r"Critical loading $\chi_c$", fontsize=8)
inset.tick_params(labelsize=8)
inset.set_xlim(-0.4, 1.4)

fig.savefig(HERE / "fig3_loading_boundary.pdf", bbox_inches="tight")
plt.close(fig)

print("Wrote fig2_mechanism_response.pdf and fig3_loading_boundary.pdf")
