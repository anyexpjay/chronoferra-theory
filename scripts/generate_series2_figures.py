#!/usr/bin/env python3
"""
Generate Series 2 numerical parametric figures for The Chronoferra Theory.

All plots use exact SI constants (c = 299,792,458 m/s) and equations
from Jayansh Jaiminee's Version 1.0 manuscript (30 December 2026).
Hypothetical / parametric calculations are explicitly labeled.
"""

from pathlib import Path
import textwrap
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

C_SI = 299_792_458.0
ROOT = Path(__file__).resolve().parent.parent

BG_DARK = "#070B14"
PANEL_DARK = "#0D1424"
GRID_LINE = "#1E293B"
TEXT_PRIMARY = "#F1F5F9"
TEXT_MUTED = "#94A3B8"
GOLD = "#E5C158"
BLUE = "#38BDF8"
CORAL = "#F87171"
EMERALD = "#34D399"
VIOLET = "#A78BFA"

plt.rcParams.update({
    "figure.facecolor": BG_DARK,
    "axes.facecolor": PANEL_DARK,
    "axes.edgecolor": "#334155",
    "axes.labelcolor": TEXT_PRIMARY,
    "xtick.color": TEXT_MUTED,
    "ytick.color": TEXT_MUTED,
    "text.color": TEXT_PRIMARY,
    "font.family": "DejaVu Sans",
    "font.size": 10.5,
    "axes.titlesize": 13.0,
    "axes.titleweight": "bold",
    "savefig.facecolor": BG_DARK,
    "savefig.edgecolor": BG_DARK,
    "svg.fonttype": "none",
})


def add_footer(fig, text: str):
    wrapped = textwrap.fill(text, width=106)
    fig.text(0.5, -0.05, wrapped, ha="center", va="top", fontsize=8.2, color=TEXT_MUTED, linespacing=1.35)


def save_both(fig, rel_no_ext: str):
    svg = ROOT / f"{rel_no_ext}.svg"
    png = ROOT / f"{rel_no_ext}.png"
    svg.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(svg, bbox_inches="tight", pad_inches=0.30)
    fig.savefig(png, dpi=300, bbox_inches="tight", pad_inches=0.30)
    plt.close(fig)
    print(f"Saved {svg.name} and {png.name}")


def plot_jay_temporal_dimensional_scaling():
    dT = np.logspace(-3, 3, 300)  # 1 ms to 1000 s
    e_20g = 0.02 * (C_SI ** 2)
    e_20kg = 1.8e18
    e_cern = 6.0e-20 * (C_SI ** 2)

    fig, ax = plt.subplots(figsize=(10.5, 6.0))
    ax.loglog(dT, e_20kg / (3.0 * dT), color=CORAL, lw=2.2, linestyle="--", label=r"20.03 kg benchmark ($1.80\times 10^{18}\ \mathrm{J}$, $\Delta D = 3$)")
    ax.loglog(dT, e_20g / (3.0 * dT), color=GOLD, lw=2.7, label=r"Audited 20 g pair ($1.80\times 10^{15}\ \mathrm{J}$, $\Delta D = 3$)")
    ax.loglog(dT, e_20g / (1.0 * dT), color=BLUE, lw=2.0, linestyle=":", label=r"Audited 20 g pair ($\Delta D = 1$ reference)")
    ax.loglog(dT, e_cern / (3.0 * dT), color=EMERALD, lw=2.4, label=r"CERN 1-yr idealized pair ($5.39\times 10^{-3}\ \mathrm{J}$, $\Delta D = 3$)")

    # Highlight audited point at dT=1 s, dD=3
    jt_20g = e_20g / 3.0
    ax.axvline(1.0, color="#64748B", linestyle=":", lw=1.1)
    ax.scatter([1.0], [jt_20g], color=GOLD, s=90, zorder=5, edgecolor=BG_DARK)
    ax.annotate(
        r"Audited 20 g point ($\Delta D=3, \Delta T=1\ \mathrm{s}$):" + "\n" + r"$\mathcal{J}_t = 5.99 \times 10^{14}\ \mathrm{W}$",
        xy=(1.0, jt_20g), xytext=(3.5e-3, 1e10),
        fontsize=8.8, color=GOLD,
        bbox=dict(boxstyle="round,pad=0.38", facecolor="#111A2E", edgecolor=GOLD, lw=1.1),
        arrowprops=dict(arrowstyle="->", color=GOLD, lw=1.2), zorder=6
    )

    jt_cern = e_cern / 3.0
    ax.scatter([1.0], [jt_cern], color=EMERALD, s=80, zorder=5, edgecolor=BG_DARK)
    ax.annotate(
        f"CERN 1-yr scale at 1 s:\n{jt_cern:.2e} W",
        xy=(1.0, jt_cern), xytext=(4.0, 8e0),
        fontsize=8.6, color=EMERALD,
        bbox=dict(boxstyle="round,pad=0.35", facecolor="#111A2E", edgecolor=EMERALD, lw=1.0),
        arrowprops=dict(arrowstyle="->", color=EMERALD, lw=1.1), zorder=6
    )

    ax.set_title(r"Parametric Scaling of Dimensional-Temporal $\mathcal{J}_t = E / (\Delta D \cdot \Delta T)$", pad=14)
    ax.set_xlabel(r"Proposed temporal disconnection interval, $\Delta T$ ($\mathrm{s}$)", labelpad=8)
    ax.set_ylabel(r"Proposed $\mathcal{J}_t$ ($\mathrm{W} = \mathrm{J\cdot s^{-1}}$)", labelpad=8)
    ax.set_xlim(1e-3, 1e3)
    ax.set_ylim(1e-7, 1e23)
    ax.grid(True, which="major", color=GRID_LINE, lw=0.8)
    ax.grid(True, which="minor", color=GRID_LINE, linestyle=":", lw=0.45, alpha=0.6)
    ax.legend(loc="upper right", frameon=True, facecolor="#111A2E", edgecolor="#334155", fontsize=8.6)

    add_footer(
        fig,
        "CALCULATED PARAMETRIC SCALING — NOT EXPERIMENTAL DATA: Evaluates J_t = E/(ΔD·ΔT) using exact SI c = 299,792,458 m/s [2] and CERN 1-year idealized pair mass [1]. "
        "Illustrates that J_t scales inversely with chosen ΔD and ΔT unless fixed by an independent calibration protocol."
    )
    save_both(fig, "assets/figures/series-2/jay-temporal-dimensional-scaling")


def plot_cue_traveler_mass_sensitivity():
    # Shows how non-canceling C.U.E. shift |(T_target - T_current)| = (m_trav * c^2 / E_ann) * dD * dT
    # depends on annihilating mass m_pair when traveler mass m_trav = 70 kg vs idealized m_trav = m_pair
    m_pair = np.logspace(-2, 2.3, 400)  # 0.01 kg to 200 kg
    e_ann = m_pair * (C_SI ** 2)
    m_trav = 70.0
    e_trav = m_trav * (C_SI ** 2)
    dD_dT = 3.0  # e.g. dD=3, dT=1 s

    # Non-canceling ratio: (m_trav * c^2 / E_ann) * dD * dT = (m_trav / m_pair) * 3 s
    shift_general = (e_trav / e_ann) * dD_dT
    shift_identity = np.full_like(m_pair, dD_dT)

    fig, ax = plt.subplots(figsize=(10.5, 6.0))
    ax.loglog(m_pair, shift_general, color=BLUE, lw=2.7, label=r"Audited non-canceling form ($m_{\mathrm{trav}}=70\ \mathrm{kg}$): $\left|\Delta T_{\mathrm{CUE}}\right| = (m_{\mathrm{trav}}/m_{\mathrm{pair}})\,\Delta D\,\Delta T$")
    ax.loglog(m_pair, shift_identity, color=GOLD, lw=2.3, linestyle="--", label=r"Simplified C.U.E. identity ($m_{\mathrm{trav}} = m_{\mathrm{pair}}$): $\Delta D \cdot \Delta T = 3\ \mathrm{s}$")

    # Point at m_pair = 0.02 kg -> ratio = 3500 -> shift = 10,500 s
    s_20g = (70.0 / 0.02) * 3.0
    ax.scatter([0.02], [s_20g], color=CORAL, s=95, zorder=5, edgecolor=BG_DARK)
    ax.annotate(
        f"0.02 kg pair with 70 kg traveler:\nRatio m_trav/m_pair = 3,500 → {s_20g:,.0f} s\n(cancellation fails unless masses match)",
        xy=(0.02, s_20g), xytext=(0.035, 6e1),
        fontsize=8.6, color=CORAL,
        bbox=dict(boxstyle="round,pad=0.38", facecolor="#111A2E", edgecolor=CORAL, lw=1.1),
        arrowprops=dict(arrowstyle="->", color=CORAL, lw=1.2), zorder=6
    )

    # Point where m_pair = 70 kg -> curves intersect
    ax.scatter([70.0], [3.0], color=EMERALD, s=100, zorder=6, edgecolor=BG_DARK)
    ax.annotate(
        "Intersection at m_pair = m_trav = 70 kg:\nOnly here does mc²/E = 1 cancel to 3 s",
        xy=(70.0, 3.0), xytext=(1.2, 0.25),
        fontsize=8.6, color=EMERALD,
        bbox=dict(boxstyle="round,pad=0.38", facecolor="#111A2E", edgecolor=EMERALD, lw=1.1),
        arrowprops=dict(arrowstyle="->", color=EMERALD, lw=1.2), zorder=6
    )

    ax.set_title(r"C.U.E. Mass-Disambiguation Audit: $m_{\mathrm{trav}}$ vs. $m_{\mathrm{pair}}$ ($\Delta D=3, \Delta T=1\ \mathrm{s}$)", pad=14)
    ax.set_xlabel(r"Total annihilating pair mass, $m_{\mathrm{pair}}$ ($\mathrm{kg}$)", labelpad=8)
    ax.set_ylabel(r"Computed algebraic C.U.E. shift magnitude ($\mathrm{s}$)", labelpad=8)
    ax.set_xlim(1e-2, 2.2e2)
    ax.set_ylim(1e-1, 5e4)
    ax.grid(True, which="major", color=GRID_LINE, lw=0.8)
    ax.grid(True, which="minor", color=GRID_LINE, linestyle=":", lw=0.45, alpha=0.6)
    ax.legend(loc="upper right", frameon=True, facecolor="#111A2E", edgecolor="#334155", fontsize=8.6)

    add_footer(
        fig,
        "CALCULATED ALGEBRAIC AUDIT — NOT EXPERIMENTAL DATA: Demonstrates Section 22–23 of the manuscript. "
        "Because T_target = T_current - (m_trav c² / E_ann)·ΔD·ΔT, C.U.E. reduces to ΔD·ΔT only when annihilating mass equals traveler mass."
    )
    save_both(fig, "assets/figures/series-2/cue-traveler-mass-sensitivity")


if __name__ == "__main__":
    plot_jay_temporal_dimensional_scaling()
    plot_cue_traveler_mass_sensitivity()
    print("Series 2 numerical figures generated cleanly.")
