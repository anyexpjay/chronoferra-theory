/**
 * The Chronoferra Theory — Research Portal Interactive Modules
 * Designed to degrade gracefully if external libraries are unavailable.
 */

(function () {
  "use strict";

  const C_SI = 299792458; // exact SI m/s
  const CERN_ANNUAL_PAIR_MASS = 6e-20; // kg (2 * 3e-20 kg antihydrogen estimate)

  // 1. Mobile Navigation Drawer
  const navToggle = document.getElementById("nav-toggle");
  const navLinks = document.getElementById("nav-links");
  if (navToggle && navLinks) {
    navToggle.addEventListener("click", () => {
      const open = navLinks.classList.toggle("open");
      navToggle.setAttribute("aria-expanded", String(open));
    });
    navLinks.querySelectorAll("a").forEach((a) => {
      a.addEventListener("click", () => {
        navLinks.classList.remove("open");
        navToggle.setAttribute("aria-expanded", "false");
      });
    });
  }

  // 2. Back to top control
  const backTop = document.getElementById("back-to-top");
  if (backTop) {
    window.addEventListener("scroll", () => {
      backTop.classList.toggle("visible", window.scrollY > 520);
    }, { passive: true });
    backTop.addEventListener("click", () => {
      window.scrollTo({ top: 0, behavior: "smooth" });
    });
  }

  // 3. Generic Accessible Tab Switchers (Dimensional Layers & Thread Inspector)
  document.querySelectorAll("[data-tab-group]").forEach((group) => {
    const buttons = group.querySelectorAll("[role='tab']");
    const panels = group.querySelectorAll("[role='tabpanel']");
    buttons.forEach((btn) => {
      btn.addEventListener("click", () => {
        const targetId = btn.getAttribute("data-target");
        buttons.forEach((b) => b.setAttribute("aria-selected", String(b === btn)));
        panels.forEach((p) => {
          p.classList.toggle("active", p.id === targetId);
        });
      });
    });
  });

  // 4. Interactive Annihilation & Parameter Audit Calculator
  const mInput = document.getElementById("calc-mass");
  const vInput = document.getElementById("calc-vol");
  const dtInput = document.getElementById("calc-dt");
  const dDInput = document.getElementById("calc-dd");
  const dTInput = document.getElementById("calc-dT");

  const outE = document.getElementById("out-energy");
  const outJv = document.getElementById("out-jv");
  const outJt = document.getElementById("out-jt");
  const outRatio = document.getElementById("out-cern-ratio");

  function fmtSci(val, unit) {
    if (!Number.isFinite(val) || val < 0) return "Invalid input";
    if (val === 0) return `0 ${unit}`;
    return `${val.toExponential(3)} ${unit}`;
  }

  function updateAuditCalc() {
    if (!mInput || !outE) return;
    const m = parseFloat(mInput.value);
    const v = parseFloat(vInput.value);
    const dt = parseFloat(dtInput.value);
    const dD = parseFloat(dDInput.value);
    const dT = parseFloat(dTInput.value);

    const eAnn = m > 0 ? m * C_SI * C_SI : NaN;
    const jv = (eAnn > 0 && v > 0 && dt > 0) ? eAnn / (v * dt) : NaN;
    const jt = (eAnn > 0 && dD > 0 && dT > 0) ? eAnn / (dD * dT) : NaN;
    const ratio = m > 0 ? m / CERN_ANNUAL_PAIR_MASS : NaN;

    outE.textContent = fmtSci(eAnn, "J");
    outJv.textContent = fmtSci(jv, "W/m³");
    outJt.textContent = fmtSci(jt, "W");
    outRatio.textContent = Number.isFinite(ratio) ? `${ratio.toExponential(2)}×` : "Invalid";
  }

  [mInput, vInput, dtInput, dDInput, dTInput].forEach((el) => {
    if (el) el.addEventListener("input", updateAuditCalc);
  });
  updateAuditCalc();

  // Preset buttons for quick audited case exploration
  document.querySelectorAll("[data-preset]").forEach((btn) => {
    btn.addEventListener("click", () => {
      const preset = btn.getAttribute("data-preset");
      if (preset === "20g") {
        mInput.value = "0.02";
        vInput.value = "1";
        dtInput.value = "1";
        dDInput.value = "3";
        dTInput.value = "1";
      } else if (preset === "20kg") {
        mInput.value = "20.0277";
        vInput.value = "1";
        dtInput.value = "1";
        dDInput.value = "3";
        dTInput.value = "1";
      } else if (preset === "cern") {
        mInput.value = "6e-20";
        vInput.value = "1";
        dtInput.value = "1";
        dDInput.value = "3";
        dTInput.value = "1";
      }
      updateAuditCalc();
    });
  });

  // 5. Copy Citation Control
  document.querySelectorAll("[data-copy-target]").forEach((btn) => {
    btn.addEventListener("click", async () => {
      const target = document.getElementById(btn.getAttribute("data-copy-target"));
      if (!target) return;
      const orig = btn.textContent;
      try {
        await navigator.clipboard.writeText(target.textContent.trim());
        btn.textContent = "Copied to clipboard";
        setTimeout(() => { btn.textContent = orig; }, 1800);
      } catch {
        btn.textContent = "Select & copy above";
        setTimeout(() => { btn.textContent = orig; }, 1800);
      }
    });
  });

  // 6. KaTeX Auto-Render invocation as soon as available
  function tryRenderMath() {
    if (typeof window.renderMathInElement === "function") {
      window.renderMathInElement(document.body, {
        delimiters: [
          { left: "$$", right: "$$", display: true },
          { left: "$", right: "$", display: false }
        ],
        throwOnError: false
      });
      return true;
    }
    return false;
  }

  if (!tryRenderMath()) {
    document.addEventListener("DOMContentLoaded", () => {
      if (!tryRenderMath()) {
        window.addEventListener("load", tryRenderMath);
      }
    });
    window.addEventListener("load", tryRenderMath);
  }
})();
