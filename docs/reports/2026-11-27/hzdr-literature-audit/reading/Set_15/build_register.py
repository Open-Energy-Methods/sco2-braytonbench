from pathlib import Path
import csv,hashlib
p=Path(__file__).parent
notes={
'Lecompte':[
('Title, abstract, contents','Review of architectural alternatives; explicitly identifies heterogeneous boundary conditions, sparse experiments and economic uncertainty. No new integrated system test.'),
('Fig 1, sections 1-2','Basic ORC state path and finite source/sink; 100-130 C acid dew point cited as typical, not universal. Net power rather than cycle efficiency is target for WHR.'),
('Figs 2-3, Eqs 1-10','Absolute-temperature ideal finite-source optimum and TLC derivations. Distinguish thermal from source-normalized efficiency; transition text notation appears inconsistent, numerical transition reproduced using source-normalized optimum.'),
('Fig 4, Eqs 11-19','Flow exergy and utilization/internal/external boundaries. Eq 14 prints working-fluid mass flow for source exergy; should use source mass flow. Reference temperature and lower source cooling limit must be explicit.'),
('Table 1, section 3','Literature boundary conditions span efficiencies, pinch assumptions, temperatures and applications; no direct ranking without harmonization. Footnotes distinguish saturation or expander temperature from heat-carrier temperature.'),
('Figs 5-6, sections 3.1-3.2','Recuperation and turbine bleeding raise cycle efficiency but may decrease external heat uptake; pressure drop and extra cost omitted in cited comparisons. Benefit conditional on source cooling limit.'),
('Figs 7-8, section 3.3','Flash tanks separate liquid/vapour; throttling loss limits work despite higher recovered heat. Claimed 5-20% and 2-4% increases are from cited cases, not direct experiments.'),
('Figs 9-10, section 3.4','TLC requires efficient two-phase expansion; liquid heating improves match. Water volume ratio and outlet volumetric flow are major practical constraints; reported benefits conditional.'),
('Sections 3.5-3.6','Mixture temperature glide can reduce irreversibility; heat-transfer degradation, composition shift, pressure and property closure remain risks. Wording of supercritical evaporation/condensation is imprecise: no equilibrium phase change above critical pressure.'),
('Fig 11, Table 2, section 3.7','Transcritical loop retains condenser; multi-pressure evaporators improve heat-source matching at cost of area/complexity. Thermoeconomic results depend on fluid and conditions.'),
('Fig 12, Table 3, sections 3.8-4','Multiple evaporation pressures and extra expander/pump; injector, reheating and cascade not uniformly beneficial. Table 3 groups practical research gaps; historic lack of experiments.'),
('Tables 4-5, section 4','Commercial/prototype examples not identical validation evidence; secondary reported experimental thermal efficiency 7.98 vs 6.15%, mixtures 0.88/0.92/1.28%. Mixture correlation degradation up to 46% in cited study.'),
('Conclusion and references 1-42','Ten configurations identified; literature comparisons limited by boundary mismatch and lack of system-level validation. References provide provenance, not independently certified studies.'),
('References 43-108','Source trail for exergy, two-phase expansion, zeotropic mixtures, transcritical heat transfer and commercial installations; not separately audited.')],
'Danieli':[
('Title, abstract','Glass-furnace waste heat 1.2-4 MWth around 450 C; compare air Brayton, two sCO2 configurations and ORC. Design and off-design simulations using real source information; not integrated measured plant results.'),
('Section 2, source definition','Regenerative furnace chamber alternates every 20 min. Air-preheat configuration changes upstream heat source. ORC oil-loop safety/material constraints are site-specific.'),
('Figs 1-2','Source topology A/B and preheating feedback; source temperature varies about 30 C in each switch, buffered by exchanger inertia per authors. Weighted mean used; 45 K ageing trend and ~20% flow increase assumed.'),
('Figs 3-4','Air cycle Fig 3 temperature years 7-10 jumps by 20 K above stated linear trend, unlike other traces. Figure 4 air compressor/turbine arrangement can generate compressed air or power, not necessarily both at peak.'),
('Figs 5-6, Eqs 1-2','Compare standard vs air preheated sCO2; inlet 32 C and 76.3 bar. Eq 2 multiplies enthalpy-drop magnitude by mechanical efficiency, compressor shaft input convention requires division; Eq 34 later divides for air compression. Text misreferences Fig 5 for preheated 648 C.'),
('Fig 7, Eqs 3-8','Cyclopentane indirect oil loop, pressure losses and constant area off-design; reduced-flow polynomial ORC turbine map and fixed-speed assumption. Supplementary map details not included in supplied PDF.'),
('Fig 8, Eqs 9-17','Modular gas-to-fluid exchanger; resistance network and empirical convection/friction correlations, fixed geometry after design. Film-property approximation not universal near critical region.'),
('Eqs 18-31','UA and pressure-drop flow scaling, cooling auxiliaries and gas composition balances; affine fan expression becomes negative near zero load, so domain guard needed. Water-consumption Eq 23 printed inverse heat rate; cannot infer applicability beyond fitted range.'),
('Eqs 32-40, Table 1','Thermal efficiency vs source-normalized efficiency with 180 C floor. Eq 38 surrounding text says phi is product though identity is eta_tot = phi*eta_th. Power quantities use mechanical-equivalent auxiliary accounting.'),
('Tables 2-3','Design-point identities checked; PH 473.3 kW, 321.8 standard, 359 ORC, 183.9 air. Text correctly labels +47/+32/+157% power gains; medium-size description conflates percent of baseline and increase.'),
('Tables 4-5, section 4.2','Medium 700/848.8/1184/832 kW. Table 5 air heat recovery efficiency 0.725 is incompatible with energy ratio 0.07247. Twenty quasi-steady off-design runs per HRS; years 6-10 excess heat discarded; assumed downtime 5/3/1%.'),
('Tables 6-7, Eq 41','Lifetime generation comparison arithmetic; discounted payback in years labelled ROI; 2018 Italian incentives and tariffs not current. Cost brackets and complete self-consumption are assumptions; supplementary capital inputs unavailable.'),
('Fig 9, Table 8','All six cost pies sum to 100%; PH charts have unlabeled dark slice (15%). Payback minima depend on product, incentives, scale and turbomachinery cost. No independent economic model reproduction.'),
('Conclusions, nomenclature','Conclusion swaps +32/+47% comparison labels versus Table 2. Correct air growth +280.64%, not +380%. Specific enthalpy units include erroneous inverse kelvin. Supplement cited but not supplied.'),
('References and symbols','Source trail for empirical maps, furnace regeneration, exchanger correlations and historical economics; not independently reproduced.')],
'Chen':[
('Title, abstract','Four layouts under source-temperature or mass-flow departures. 55% recommendation refers to fixed-speed modeled boundary conditions, not general transient switching threshold.'),
('Nomenclature and intro','C capacity rate listed J/C rather than W/K; Eq 1.10 includes mass flow and therefore is W/K. Cost rates require explicit seconds/hours and GJ/J conversion. Hou 3.95 cents/kWh cited, not independent verification.'),
('Fig 1 a-c','Simple regenerative, recompression and intercooling layouts and T-s diagrams; split fraction and separate shafts change degrees of freedom.'),
('Fig 1d and intro','Reheat uses two heaters/turbines; review highlights design versus off-design and fixed component sizing. No new dynamic model.'),
('Fig 2, section 2, Eqs 1.1-1.2','LM2500 gas 63.5 kg/s at 578 C, 22 MW GT. Explicit steady-state, no leakage/heat loss, neglect kinetic/potential energy. Compressor work uses enthalpy rise.'),
('Figs 3-4, Table 1, Eqs 1.3-1.8','Straight-channel PCHE and herringbone precooler; discretized exchanger and LMTD. Correlations geometry-specific; nonuniform properties and local pinch matter.'),
('Fig 5, Eqs 1.9-1.11','Nested design solution iterates pressure loss and temperature; C=m dh/dT is effective capacity rate not constant cp. Flowchart residual criterion 0.1 K; not spatial convergence demonstration.'),
('Eqs 1.12-1.25','Crossflow NTU lower branch Eq 1.13 has missing leading minus sign (negative NTU). Compressor polynomial normalization and surge join small residuals; turbine design normalization agrees. Map extrapolation must enforce feasible domain.'),
('Fig 6, Eqs 1.26-1.29','Nested steady off-design mass flow and UA matching. Fixed geometry scaled by mass flow; precooler property-sensitive scaling. No wall storage or dynamic inventory equations.'),
('Tables 2-4, Eqs 1.30-1.40','Flow exergy and ideal-gas sensible exergy denominator; Eq 1.34 neglects pressure term from Eq 1.33 (equal pressure assumed). 17.521 MW matched within 0.01 MW with 25 C assumed. Free source exergy cost and component cost balances.'),
('Tables 5-7, Eqs 1.41-1.45','Design relative errors rechecked. Off-design comparison against Dyreby simulations, not experiment. CRF 12%/20yr; annual 8000h and 6% O&M. Eq 1.45 numerator appears to sum exergy flow rather than fuel cost rate; dimensional ambiguity; annual hours require 3600 conversion for $/s.'),
('Figs 7-8, Tables 8-9','20 labeled literature/model comparison points transcribed and relative errors recalculated. Optimization bounds 520-530 C, PR 2.5-3.5, split 0.2-0.5 and intermediate pressure 10-18 MPa. Equal TOPSIS weights.'),
('Fig 9, Tables 10-11','Selected design points: intercool 7.116 MW / 0.406 / 2.724 $/GJ; recompression 5.822 MW / 0.332 / 3.894 $/GJ. Recompression split and reheat PR/pressure at imposed bounds; constrained selected compromise, not universal optimum.'),
('Figs 10-14','At constant source flow and shaft speed, decreasing source temperature reduces TIT/power and increases exergy efficiency because denominator falls faster. Density plotted 600-700 K, not near-critical inlet region.'),
('Figs 15-18','Small turbomachinery efficiency drops in temperature sweep; mass-flow sweep causes nonlinear TIT decline. For both sweeps CIP and speed fixed; not actual control response.'),
('Figs 19-22','At 50% gas flow, intercooling cost rises to 242.8% design; reheat lowest cost in low flow, recompression best thermodynamics at/below 55% according to text. Figure 20 threshold approximate and metric-dependent.'),
('Conclusion, data availability','Dynamic response/control explicitly future work; data confidential. Wording simple reheating vs simple regenerative in cost sequence is apparent typo. Do not claim dynamic validation or general switching threshold.'),
('References 24-42','Source trail for exchanger correlations, Sandia map, exergoeconomics and comparison cases; no new validation evidence.')]
}
manifest=list(csv.DictReader((p/'render_manifest.csv').open()))
assert len(manifest)==47
with (p/'page_audit_set15.csv').open('w',newline='') as f:
 fields=['publication_id','publication','pdf_page','anchor','inspection_status','scientific_note','source_sha256','image_sha256']
 w=csv.DictWriter(f,fieldnames=fields);w.writeheader()
 for r in manifest:
  k=r['publication'];i=int(r['pdf_page']);a,n=notes[k][i-1];assert hashlib.sha256((p/r['image_path']).read_bytes()).hexdigest()==r['image_sha256']
  w.writerow(dict(publication_id={'Lecompte':'B3-13','Danieli':'B1R-09','Chen':'B3-15'}[k],publication=k,pdf_page=i,anchor=a,inspection_status='individual 144 dpi render displayed and reviewed',scientific_note=n,source_sha256=r['source_sha256'],image_sha256=r['image_sha256']))
