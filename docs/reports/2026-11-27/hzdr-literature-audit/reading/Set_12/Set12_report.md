# HZDR literature audit — Set 12 (partial visual qualification)
27 November 2026 | Research preparation | sCO2-BraytonBench

## Scope and qualification
Exact canonical sources identified: Wang et al. (2021), DOI 10.1016/j.egyai.2021.100078 (28 PDF pages); Celik et al. (2008), DOI 10.1115/1.2960953 (4 pages); Moffat (1988), Experimental Thermal and Fluid Science 1:3–17 (15 pages). All 47 page records have been reviewed from extracted text; three Wang pages contain only figure captions. All 15 Moffat page images were inspected at the available viewer resolution, not independently verified at 144 dpi. Wang and Celik original images and raw bytes were inaccessible; alternate Celik PDF screenshot requests failed. No page-image hashes or full-resolution archive were produced. Do not increment the strict previous 420/1,166 full-resolution pages or 27/57 publications until the visual gate is met. The projected checkpoint remains 467/1,166 and 30/57.

## Wang — dynamic modeling and control
The paper is a review, not a single integrated plant validation. Finite-volume heat-exchanger equations, empirical turbomachinery maps, tanks, pipes and valves define alternative modeling fidelity. Section 2.2, Eq. 41 uses experimental temperature excursion as denominator, so the reported 15% and 10% errors cannot be directly compared with errors normalized by absolute temperature. Section 4 cites a simulated WHR pressure excursion to 40 MPa; do not treat this as a measured plant event. Section 5 compares inventory, turbine bypass, speed and source controls: fast response trades against efficiency and thermal stress. The reported 0.19 K vs 2.16 K DRL/PID example is from ORC research; the 91.2% relative reduction is a secondary arithmetic diagnostic, not sCO2 proof. The review prints two different critical temperatures (31.1 and 31.3 C); do not use the latter as a reference property.

## Celik — numerical uncertainty
The three Table 1 cases were reproduced by fixed-point solution of the apparent-order equation. Fine-grid GCI: 2.1689%, 1.0675%, 0.4721%, consistent with 2.2%, 1.1%, 0.5%. One extrapolated relative error is 0.84676% versus printed 0.9%, just outside a 0.05 percentage-point tolerance; rounding of the tabulated inputs is a plausible explanation, not proof of a source error. Grid convergence cannot establish correctness of closure laws or measurement agreement. Record refinement ratios, iteration error, temporal convergence, and input sensitivity separately. The source's r > 1.3 is desirable rather than a mandatory theoretical cutoff. Use absolute uncertainty for near-zero quantities.

## Moffat — experimental uncertainty
Define the intended measurand before selecting an instrument. Local thermocouple temperature need not equal mass-flow-weighted bulk temperature. RSS sensitivity propagation assumes independent contributions. Common calibration and reference errors require covariance treatment as an explicit extension. Table 1 was compared with exact two-sided chi-square bounds using n as degrees of freedom; tolerance is documented in the ledger. For large independent samples the two-sided 95% Student t factor tends to 1.96, so the paper's claim that it always exceeds 2 is not mathematically exact. A synthetic 10 K temperature difference with two independent 0.2 K standard uncertainties gives 0.283 K standard uncertainty; positive correlation reduces uncertainty in their difference. These are illustrative inputs, not CARBOSOLA measurements.

## Engineering actions
1. Add signed, excursion-normalized and engineering-scale residual metrics to validation protocols, including absolute units and time synchronization.
2. Distinguish CO2 inventory and shaft dynamics from the present thermal-only benchmark. Define admissible operating constraints and actuator limits before control comparisons.
3. Extend spatial and temporal refinement checks to thermal storage, net power, peak temperatures, settling time and conservation residuals. Report GCI only when the assumptions and convergence pattern support it.
4. Build an uncertainty budget using calibrated sensor chains, pressure/temperature covariance and correlated time samples. Keep experimental, discretization, model-form and parameter uncertainties separate.
5. Recover all original page images at the required resolution, verify the outstanding figures, and only then certify Set 12.

## Executed arithmetic
59 checks: 33 agreements within stated tolerances, 25 derived diagnostics, one rounding-sensitive comparison discrepancy. The checks do not recreate any CFD, plant dynamic model, experiment, source regression or independently digitized transient curves. See numerical_checks.csv and verify_set12.py. Page-level observations: page_audit_set12.csv.
