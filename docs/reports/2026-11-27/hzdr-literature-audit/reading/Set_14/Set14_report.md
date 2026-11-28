# HZDR literature audit — Set 14

## Scope and status

Set 14 | 28 November 2026. Original PDFs from Literature Review.zip: Yu (2015), Energy 90:36-46, DOI 10.1016/j.energy.2015.02.059; Vivian (2015), Applied Energy 156:727-746, DOI 10.1016/j.apenergy.2015.07.005; Quoilin (2013), RSER 22:168-186, DOI 10.1016/j.rser.2013.01.028. All 50 page images rendered at 144 dpi, opened separately and visually reviewed. The page register provides page-specific observations and source/image hashes. Embedded figure quality limits exact digitization; none claimed.

## Yu: pinch and source utilization

For a constant heat-capacity source and piecewise-linear preheat/vaporization model, the allowable mass flow is the minimum of the cold-end and vaporization-pinch bounds. Recalculated PREDICTOR, recovered heat and mass flow for all 57 rows in Tables 2-10: all 171 arithmetic checks agree within propagated rounding tolerance. Three maximum-heat checks also agree. Table 10 narrative labels all eight negative predictors PPP, inconsistent with Eq 16 (VPP). R218 at 70 C gives 500 kW heat and 31.86 kW power in the 100 C source example. R600 at 150 C gives 1400 kW and 215.94 kW in the 190 C case. Power values are Aspen outputs; efficiencies derived from them are not independent power predictions. The search is discrete and uses approximate ranking; no global optimality or economic proof.

## Vivian: cycle versus system efficiency

The product of cycle efficiency and heat recovery effectiveness equals system efficiency. All 87 tabulated efficiency triples in Tables 4.1-4.3, 5 and 6.1-6.3 agree within 0.02 percentage points. R227ea supercritical vs subcritical at 150 C gives 8.47% relative gain (reported 8.5%). Table 5 best regenerative FC87 8.13% vs best simple R245fa 7.33% gives 10.91% rather than approximately 9%. Table 6.3 lists butane 6.23%, isobutane 8.30%, R236fa 8.34%; narrative claims butane 8.40%. Figure 13 R134a power contour appears to have an efficiency-scale legend. Do not digitize it. Heat-source boundary and 15-segment supercritical pinch sampling require sensitivity tests. Critical gap guidelines (about 35 K subcritical; 35-55 K supercritical) are conditional.

## Quoilin: component and technology evidence

Historical survey. Six arithmetic comparisons agree, including CHP 70+18+12=100%, useful output 88%, and the expander energy-balance example: 0.7 kW shaft output plus 0.5 kW heat loss divided by 1 kW isentropic output gives 120% enthalpy ratio but 70% shaft efficiency. A synthetic 4 m liquid head at density 1000 kg/m3 gives 39.23 kPa. NPSH inequalities use pressure units, not metres of head. Survey cost and market data are historical; component maxima are heterogeneous. Direct heating versus intermediate loop matters for transient controllability. Review contains reversed direction in the toluene critical-temperature example and enthalpy unit error in nomenclature.

## Cross-source conflicts and research actions

Yu Table 1 versus Vivian Table 1: R218 critical pressure 26.80 vs 45.2 bar; RC318 27.78 vs 46.0 bar. Do not select a value without checking an authoritative property reference. Vivian p4 safety prose reverses usual A/B toxicity meanings; verify authoritative classification before engineering use. Define heat availability reference explicitly: Yu pinch-limited source outlet versus Vivian ambient reference. For sCO2-BraytonBench, report net work, source utilization, exergy and auxiliary boundaries separately; resolve local pinch with adaptive spatial/property refinement; test constrained recuperation and heat-source buffering dynamically. ORC condensation and cavitation criteria do not directly transfer to single-phase sCO2 compression.

## Executed checks and qualification

293 executed checks: 268 agreements, 15 derived diagnostics, 10 discrepancy rows (eight reflect one shared Yu narrative error; two Vivian numerical claims). These are tabulated identities and simple diagnostic calculations, not independent Aspen Plus or EES reproduction, experimental validation or new CFD. Historical checkpoint 501/1166 pages, 33/57 publications; updated 551/1166, 36/57, leaving 615 pages and 21 publications. Earlier checkpoints inherited, not re-audited. No repository change in this pass. Source-page images are private research artifacts and are excluded from the public-ready documentation archive.
