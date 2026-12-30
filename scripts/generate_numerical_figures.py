#!/usr/bin/env python3
"""
Reproducible numerical figures for The Chronoferra Theory research portal.

All values are computed directly from exact SI constants and the equations
audited in Jayansh Jaiminee's research manuscript (Version 1.0, 30 Dec 2026).
No experimental data are fabricated; external benchmarks (CERN, NIST/JILA)
are explicitly cited and separated from hypothetical Chronoferra scales.
"""

from pathlib import Path
import textwrap
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

C_SI = 299_792_458.0          # m/s (exact SI definition, NIST SP 330)
G_STD = 9.80665               # m/s^2 (standard Earth surface gravity)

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
    "axes.titlesize": 13.2,
    "axes.titleweight": "bold",
    "savefig.facecolor": BG_DARK,
    "savefig.edgecolor": BG_DARK,
    "svg.fonttype": "none",
})


def add_footer(fig, text: str):
    wrapped = textwrap.fill(text, width=108)
    fig.text(
        0.5, -0.05, wrapped,
        ha="center", va="top", fontsize=8.2, color=TEXT_MUTED, linespacing=1.35
    )


def save_both(fig, rel_path_no_ext: str):
    out_svg = ROOT / f"{rel_path_no_ext}.svg"
    out_png = ROOT / f"{rel_path_no_ext}.png"
    out_svg.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_svg, bbox_inches="tight", pad_inches=0.30)
    fig.savefig(out_png, dpi=300, bbox_inches="tight", pad_inches=0.30)
    plt.close(fig)
    print(f"Saved {out_svg.name} and {out_png.name}")


def plot_annihilation_energy_mass():
    masses = np.logspace(-21, 2.3, 600)
    energies = masses * (C_SI ** 2)

    m_cern = 6.0e-20
    e_cern = m_cern * (C_SI ** 2)

    m_20g = 0.02
    e_20g = m_20g * (C_SI ** 2)

    e_claim = 1.8e18
    m_for_claim = e_claim / (C_SI ** 2)

    m_trav = 70.0
    e_trav = m_trav * (C_SI ** 2)

    fig, ax = plt.subplots(figsize=(10.5, 6.2))
    ax.loglog(
        masses, energies, color=BLUE, linewidth=2.6,
        label=r"Ideal conversion: $E = m_{\mathrm{pair}} c^2$ ($c = 299,792,458\ \mathrm{m/s}$)"
    )

    # Marker 1: CERN 1-year idealized pair (bottom-left -> annotate above-right)
    ax.scatter([m_cern], [e_cern], color=EMERALD, marker="o", s=95, zorder=5, edgecolor=BG_DARK, lw=1.2)
    ax.annotate(
        f"CERN 1-yr idealized pair\n(6.00×10⁻²⁰ kg → {e_cern:.2e} J)",
        xy=(m_cern, e_cern), xytext=(m_cern * 1e2, e_cern * 1e3),
        fontsize=8.8, color=TEXT_PRIMARY,
        bbox=dict(boxstyle="round,pad=0.38", facecolor="#111A2E", edgecolor=EMERALD, alpha=0.96, lw=1.1),
        arrowprops=dict(arrowstyle="->", color=EMERALD, lw=1.2), zorder=6,
    )

    # Marker 2: Corrected 20 g pair (0.02 kg -> 1.80e15 J) -> place box far left-bottom at (1e-8, 1e11)
    ax.scatter([m_20g], [e_20g], color=GOLD, marker="D", s=95, zorder=5, edgecolor=BG_DARK, lw=1.2)
    ax.annotate(
        f"Corrected 20 g pair (0.02 kg)\n→ {e_20g:.2e} J (not 1.80×10¹⁸ J)",
        xy=(m_20g, e_20g), xytext=(1e-11, 2e13),
        fontsize=8.8, color=TEXT_PRIMARY,
        bbox=dict(boxstyle="round,pad=0.38", facecolor="#111A2E", edgecolor=GOLD, alpha=0.96, lw=1.1),
        arrowprops=dict(arrowstyle="->", color=GOLD, lw=1.2), zorder=6,
    )

    # Highlight 1000x discrepancy at m = 0.02 kg -> place text neatly to the left of vertical dashed line
    ax.plot([m_20g, m_20g], [e_20g, e_claim], linestyle="--", color=CORAL, alpha=0.85, lw=1.5)
    ax.scatter([m_20g], [e_claim], color="none", edgecolor=CORAL, s=115, lw=1.8, zorder=5)
    ax.annotate(
        "1,000× original\narithmetic error\n(claimed 1.8×10¹⁸ J at 20 g)",
        xy=(m_20g, 6e16), xytext=(1e-9, 5e16),
        fontsize=8.5, color=CORAL,
        bbox=dict(boxstyle="round,pad=0.35", facecolor="#111A2E", edgecolor=CORAL, alpha=0.92, lw=1.0),
        arrowprops=dict(arrowstyle="->", color=CORAL, lw=1.1), zorder=6,
    )

    # Marker 3: Mass for 1.80e18 J (20.03 kg) -> place box below-left at (1e-4, 3e8)
    ax.scatter([m_for_claim], [e_claim], color=CORAL, marker="s", s=90, zorder=5, edgecolor=BG_DARK, lw=1.2)
    ax.annotate(
        f"Mass required for 1.80×10¹⁸ J\n→ {m_for_claim:.2f} kg total (~10.01 kg/side)",
        xy=(m_for_claim, e_claim), xytext=(1e-5, 2e9),
        fontsize=8.8, color=TEXT_PRIMARY,
        bbox=dict(boxstyle="round,pad=0.38", facecolor="#111A2E", edgecolor=CORAL, alpha=0.96, lw=1.1),
        arrowprops=dict(arrowstyle="->", color=CORAL, lw=1.2), zorder=6,
    )

    # Marker 4: 70 kg rest-mass equivalent -> place box well below-right at (1e-3, 1e4)
    ax.scatter([m_trav], [e_trav], color=VIOLET, marker="^", s=100, zorder=5, edgecolor=BG_DARK, lw=1.2)
    ax.annotate(
        f"70 kg traveler rest-mass energy\n→ {e_trav:.2e} J (reference scale)",
        xy=(m_trav, e_trav), xytext=(5e-4, 5e4),
        fontsize=8.8, color=TEXT_PRIMARY,
        bbox=dict(boxstyle="round,pad=0.38", facecolor="#111A2E", edgecolor=VIOLET, alpha=0.96, lw=1.1),
        arrowprops=dict(arrowstyle="->", color=VIOLET, lw=1.2), zorder=6,
    )

    ax.set_title("Ideal Annihilation Energy vs. Total Combined Rest Mass", pad=14)
    ax.set_xlabel(r"Total combined annihilating rest mass, $m_{\mathrm{pair}} = m_m + m_a$ (kg)", labelpad=8)
    ax.set_ylabel(r"Ideal total rest-mass energy, $E_{\mathrm{ann}}$ (J)", labelpad=8)
    ax.set_xlim(1e-21, 5e2)
    ax.set_ylim(1e-4, 1e20)
    ax.grid(True, which="major", color=GRID_LINE, linestyle="-", linewidth=0.8)
    ax.grid(True, which="minor", color=GRID_LINE, linestyle=":", linewidth=0.45, alpha=0.6)
    ax.legend(loc="upper left", frameon=True, facecolor="#111A2E", edgecolor="#334155", fontsize=9.2)

    add_footer(
        fig,
        "CALCULATED FROM ESTABLISHED PHYSICAL RELATIONSHIP: E = m_pair·c² (exact SI c = 299,792,458 m/s, NIST SP 330 [2]). "
        "CERN 1-year antihydrogen estimate (~3×10⁻²⁰ kg, doubled for equal-mass pair) [1]. Assumes 100% conversion; does not model Crack formation."
    )
    save_both(fig, "assets/figures/energy-mass/annihilation-energy-mass")


def plot_cern_scale_comparison():
    labels = [
        "CERN 1-Year Idealized\nAntihydrogen Pair\n(6.00 × 10⁻²⁰ kg)",
        "Corrected 20 g\nHypothetical Pair\n(0.02 kg)",
        "Mass Equivalent of\n1.80 × 10¹⁸ J Benchmark\n(20.03 kg)",
        "70 kg Traveler\nRest-Mass Energy\n(Reference Scale)",
    ]
    values = [
        6.0e-20 * C_SI**2,
        0.02 * C_SI**2,
        1.8e18,
        70.0 * C_SI**2,
    ]
    colors = [EMERALD, GOLD, CORAL, BLUE]

    fig, ax = plt.subplots(figsize=(10.5, 6.0))
    x = np.arange(len(labels))
    bars = ax.bar(x, values, width=0.50, color=colors, edgecolor="#0F172A", linewidth=1.2, zorder=3)
    ax.set_yscale("log")
    ax.set_ylim(1e-4, 5e20)

    for bar, val in zip(bars, values):
        ax.text(
            bar.get_x() + bar.get_width() / 2.0, val * 2.0,
            f"{val:.2e} J", ha="center", va="bottom",
            fontsize=9.5, fontweight="bold", color=TEXT_PRIMARY
        )

    ax.annotate(
        "", xy=(0.82, 1.8e15), xytext=(0.18, 5.4e-3),
        arrowprops=dict(arrowstyle="<->", color="#94A3B8", lw=1.3, linestyle="--")
    )
    ax.text(
        0.46, 3.0e6,
        "Mass & energy gap:\n~3.33 × 10¹⁷ ×\n(~3.3×10¹⁷ yr at\nCERN 1-yr rate)",
        ha="center", va="center", fontsize=8.8, color=GOLD,
        bbox=dict(boxstyle="round,pad=0.38", facecolor="#111A2E", edgecolor=GOLD, alpha=0.95)
    )

    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=9.2)
    ax.set_title("Empirical Scale Gap: CERN Antimatter Benchmark vs. Hypothetical Macroscopic Masses", pad=14)
    ax.set_ylabel("Ideal Rest-Mass Energy (Joules, logarithmic scale)", labelpad=8)
    ax.grid(True, axis="y", which="major", color=GRID_LINE, linewidth=0.8, zorder=0)
    ax.grid(True, axis="y", which="minor", color=GRID_LINE, linestyle=":", linewidth=0.45, alpha=0.6, zorder=0)

    add_footer(
        fig,
        "SOURCES & CALCULATION: CERN public antimatter estimate (~3×10⁻²⁰ kg/yr antihydrogen; 'a few thousandths of a joule') [1]; "
        "exact SI c = 299,792,458 m/s [2]. Scale comparison only — CERN estimate ignores production energy & trapping losses."
    )
    save_both(fig, "assets/figures/energy-mass/cern-scale-comparison")


def plot_weak_field_clock_scaling():
    heights = np.logspace(-3, 5, 400)
    df_over_f = (G_STD * heights) / (C_SI ** 2)

    h_jila = 1e-3
    df_jila = (G_STD * h_jila) / (C_SI ** 2)

    h_plane = 1e4
    df_plane = (G_STD * h_plane) / (C_SI ** 2)

    fig, ax = plt.subplots(figsize=(10.5, 6.0))
    ax.loglog(heights, df_over_f, color=BLUE, linewidth=2.6, label=r"Weak-field GR approximation: $\Delta f / f \approx g h / c^2$")

    ax.scatter([h_jila], [df_jila], color=EMERALD, s=110, zorder=5, edgecolor=BG_DARK, lw=1.2)
    ax.annotate(
        f"NIST / JILA 1 mm regime (Feb 2022)\nh = 10⁻³ m → Δf/f ≈ {df_jila:.2e}",
        xy=(h_jila, df_jila), xytext=(3e-3, 1.5e-18),
        fontsize=9.0, color=TEXT_PRIMARY,
        bbox=dict(boxstyle="round,pad=0.38", facecolor="#111A2E", edgecolor=EMERALD, lw=1.1),
        arrowprops=dict(arrowstyle="->", color=EMERALD, lw=1.2)
    )

    ax.scatter([h_plane], [df_plane], color=GOLD, s=90, zorder=5, edgecolor=BG_DARK, lw=1.2)
    ax.annotate(
        f"10 km altitude reference\nΔf/f ≈ {df_plane:.2e}",
        xy=(h_plane, df_plane), xytext=(1.2e2, 4e-13),
        fontsize=8.8, color=TEXT_PRIMARY,
        bbox=dict(boxstyle="round,pad=0.38", facecolor="#111A2E", edgecolor=GOLD, lw=1.0),
        arrowprops=dict(arrowstyle="->", color=GOLD, lw=1.1)
    )

    ax.axhspan(1e-19, 3e-19, color=EMERALD, alpha=0.08)
    ax.text(
        1.5e2, 1.5e-19,
        r"Sub-mm clock sensitivity floor (~$10^{-19}$)" + "\n" + r"Proposed null test: any non-GR $\mathcal{J}$-term clock shift must exceed GR baseline",
        fontsize=8.4, color=EMERALD
    )

    ax.set_title("Weak-Field Gravitational Redshift Scaling Near Earth (GR Baseline for Clock Tests)", pad=14)
    ax.set_xlabel("Vertical height separation near Earth surface, h (m)", labelpad=8)
    ax.set_ylabel(r"Approximate fractional clock-rate difference, $\Delta f / f \approx g h / c^2$", labelpad=8)
    ax.set_xlim(5e-4, 2e5)
    ax.set_ylim(5e-20, 3e-11)
    ax.grid(True, which="major", color=GRID_LINE, linewidth=0.8)
    ax.grid(True, which="minor", color=GRID_LINE, linestyle=":", linewidth=0.45, alpha=0.6)
    ax.legend(loc="upper left", frameon=True, facecolor="#111A2E", edgecolor="#334155", fontsize=9.2)

    add_footer(
        fig,
        "CALCULATED FROM ESTABLISHED WEAK-FIELD GR: Δf/f ≈ gh/c² (g = 9.80665 m/s², c = 299,792,458 m/s). "
        "Contextualizes NIST/JILA Feb 2022 1 mm optical-lattice clock measurement [6]; this curve shows weak-field scaling, not raw JILA experimental data."
    )
    save_both(fig, "assets/figures/energy-mass/weak-field-clock-scaling")


def plot_jay_power_density_scaling():
    volumes = np.logspace(-6, 3, 300)
    dt = 1.0
    e_20g = 0.02 * (C_SI ** 2)
    e_1e18 = 1.8e18
    e_cern = 6.0e-20 * (C_SI ** 2)

    jv_20g = e_20g / (volumes * dt)
    jv_1e18 = e_1e18 / (volumes * dt)
    jv_cern = e_cern / (volumes * dt)

    fig, ax = plt.subplots(figsize=(10.5, 6.0))
    ax.loglog(volumes, jv_1e18, color=CORAL, lw=2.2, linestyle="--", label=r"Original claim scale ($E = 1.80\times 10^{18}\ \mathrm{J}$, 20.03 kg pair)")
    ax.loglog(volumes, jv_20g, color=GOLD, lw=2.6, label=r"Corrected 20 g pair ($E = 1.80\times 10^{15}\ \mathrm{J}$, 0.02 kg pair)")
    ax.loglog(volumes, jv_cern, color=EMERALD, lw=2.4, label=r"CERN 1-yr idealized pair ($E = 5.39\times 10^{-3}\ \mathrm{J}$, $6\times 10^{-20}\ \mathrm{kg}$)")

    ax.axvline(1.0, color="#64748B", linestyle=":", lw=1.2)
    ax.scatter([1.0, 1.0, 1.0], [e_1e18, e_20g, e_cern], color=[CORAL, GOLD, EMERALD], s=80, zorder=5, edgecolor=BG_DARK)

    ax.annotate(
        r"At $V = 1\ \mathrm{m^3},\ \Delta t = 1\ \mathrm{s}$:" + "\n" + r"$\mathcal{J}_v = 1.80 \times 10^{15}\ \mathrm{W/m^3}$",
        xy=(1.0, e_20g), xytext=(1e-3, 1e9),
        fontsize=8.8, color=GOLD,
        bbox=dict(boxstyle="round,pad=0.38", facecolor="#111A2E", edgecolor=GOLD, alpha=0.96, lw=1.1),
        arrowprops=dict(arrowstyle="->", color=GOLD, lw=1.2), zorder=6,
    )
    ax.annotate(
        f"CERN scale at 1 m³:\n{e_cern:.2e} W/m³",
        xy=(1.0, e_cern), xytext=(3.0, 5e1),
        fontsize=8.6, color=EMERALD,
        bbox=dict(boxstyle="round,pad=0.35", facecolor="#111A2E", edgecolor=EMERALD, alpha=0.96, lw=1.0),
        arrowprops=dict(arrowstyle="->", color=EMERALD, lw=1.1), zorder=6,
    )

    ax.set_title(r"Parametric Scaling of Proposed Volumetric Power-Density $\mathcal{J}_v = E_a / (V \Delta t)$ ($\Delta t = 1\ \mathrm{s}$)", pad=14)
    ax.set_xlabel(r"Sustained region volume, $V$ ($\mathrm{m^3}$)", labelpad=8)
    ax.set_ylabel(r"Proposed $\mathcal{J}_v$ ($\mathrm{W/m^3} = \mathrm{J \cdot m^{-3} \cdot s^{-1}}$)", labelpad=8)
    ax.set_xlim(1e-6, 1e3)
    ax.set_ylim(1e-7, 1e26)
    ax.grid(True, which="major", color=GRID_LINE, linewidth=0.8)
    ax.grid(True, which="minor", color=GRID_LINE, linestyle=":", linewidth=0.45, alpha=0.6)
    ax.legend(loc="upper right", frameon=True, facecolor="#111A2E", edgecolor="#334155", fontsize=8.8)

    add_footer(
        fig,
        "CALCULATED PARAMETRIC SCALING — NOT EXPERIMENTAL DATA: Evaluates the author's proposed definition J_v = E_a/(V·Δt) at Δt = 1 s. "
        "Shows J_v depends explicitly on geometry (V) and duration (Δt), functioning as an operational power-density parameter rather than a universal constant."
    )
    save_both(fig, "assets/figures/jay-constant/jay-power-density-scaling")


if __name__ == "__main__":
    plot_annihilation_energy_mass()
    plot_cern_scale_comparison()
    plot_weak_field_clock_scaling()
    plot_jay_power_density_scaling()
    print("All numerical figures regenerated cleanly.")
