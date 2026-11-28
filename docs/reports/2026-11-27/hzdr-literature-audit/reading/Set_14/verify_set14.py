"""Recalculate published tabular identities, not Aspen/EES plant simulations."""
import csv, math
from pathlib import Path
from collections import Counter
root=Path(__file__).parent
rows=[]
def add(src,anchor,case,qty,calc,ref=None,tol=None,unit='',note=''):
 status='derived diagnostic' if ref is None else ('agreement' if abs(calc-ref)<=tol+1e-12 else 'discrepancy')
 rows.append(dict(source=src,anchor=anchor,case=case,quantity=qty,calculated=f'{calc:.10g}',published=ref,absolute_tolerance=tol,unit=unit,status=status,note=note))
# Yu: columns Rs, RL, predictor, Q, mass. All 57 tabulated rows; published precision 0.01.
tables=[(2,100,85,'R227EA 60.07 61.20 -40.09 99.08 .82;R236FA 61.71 100.17 -41.92 80.80 .50;R236EA 60.24 116.35 -42.41 75.89 .43;R600A 120.93 243.27 -42.51 74.86 .21;R600 119.90 284.91 -42.90 71.04 .18;R245FA 63.52 148.31 -42.86 71.41 .34;R245CA 63.85 163.38 -43.05 69.54 .31;R601A 111.43 291.78 -43.09 69.09 .17;R601 112.82 316.25 -43.22 67.84 .16'),(3,100,75,'R227EA 45.37 73.60 -25.75 242.46 2.04;R236FA 47.24 110.03 -28.56 214.40 1.36;R236EA 46.34 124.26 -29.41 205.94 1.21;R600A 92.43 261.33 -29.69 203.05 .57;R600 91.94 300.46 -30.41 195.90 .50;R245FA 48.87 156.53 -30.32 196.83 .96;R245CA 49.19 170.61 -30.67 193.25 .88;R601A 85.62 302.12 -30.75 192.51 .50;R601 86.80 325.99 -31.01 189.94 .46'),(4,100,70,'R218 44.88 20.17 14.50 500 7.69;R227EA 38.43 78.79 -20.24 297.55 2.54;R236FA 40.20 114.47 -22.98 270.24 1.75;R236EA 39.51 127.95 -23.82 261.76 1.56;R600A 78.58 269.59 -24.17 258.29 .74;R600 78.28 307.70 -24.91 250.88 .65;R245FA 41.67 160.41 -24.80 251.96 1.25;R245CA 41.97 174.05 -25.18 248.23 1.15;R601A 72.95 307.03 -25.25 247.52 .65;R601 74.01 330.62 -25.52 244.77 .60'),(5,190,175,'R601A 385.76 126.72 -119.78 202.21 .39;R601 391.84 161.23 -122.85 171.52 .31'),(6,190,170,'R245CA 217.87 34.86 -67.51 724.91 2.87;R601A 366.59 144.78 -104.68 353.20 .69;R601 372.22 177.18 -108.99 310.08 .56'),(7,190,160,'R245CA 190.32 73.17 -67.98 720.23 2.73;R601A 331.18 173.54 -81.83 581.68 1.15;R601 335.70 203.93 -87.08 529.24 .98'),(8,190,150,'R600 352.02 72.73 35.20 1400 3.30;R245FA 177.95 49.29 -1.70 1383.01 6.09;R245CA 170.02 93.52 -55.46 845.42 3.21;R601A 298.13 196.62 -64.51 754.88 1.53;R601 301.74 225.93 -69.93 700.66 1.33')]
for num,hot,data in [(9,190,'146 167.66 63.64 -16.43 1235.65 5.34;147 170.04 60.54 -14.32 1256.82 5.45;148 172.52 57.17 -11.44 1285.58 5.60;149 175.14 53.47 -7.45 1325.50 5.80;150 177.95 49.29 -1.70 1383.01 6.09;151 181.04 44.45 7.12 1400 6.21;152 184.60 38.48 22.31 1400 6.28;153 189.18 30.16 56.35 1400 6.38'),(10,170,'146 167.66 63.64 -69.12 508.80 2.20;147 170.04 60.54 -70.49 495.11 2.15;148 172.52 57.17 -71.79 482.09 2.10;149 175.14 53.47 -72.97 470.34 2.06;150 177.95 49.29 -73.90 461.00 2.03;151 181.04 44.45 -74.34 456.59 2.02;152 184.60 38.48 -73.63 463.74 2.08;153 189.18 30.16 -69.09 509.05 2.32')]:
 for line in data.split(';'):
  temp,*vals=line.split();tables.append((num,hot,float(temp),'R245FA '+' '.join(vals)))
for tab,hot,ev,data in tables:
 for line in data.split(';'):
  fluid,*vals=line.split(); rs,rl,pub,q,m=map(float,vals); pred=(hot-ev-10)*rs/rl-(ev-40); qmax=10*(hot-50); mass=min(qmax/(rs+rl),10*(hot-ev-10)/rl); heat=mass*(rs+rl);case=f'{fluid} at {ev} C, source {hot} C'
  # Tolerance from rounding printed Rs/RL by +/-0.005; include rounding of outputs.
  corners=[(hot-ev-10)*a/b-(ev-40) for a in (rs-.005,rs+.005) for b in (rl-.005,rl+.005)]; pt=max(abs(v-pred) for v in corners)+.005001
  mc=[min(qmax/(a+b),10*(hot-ev-10)/b) for a in (rs-.005,rs+.005) for b in (rl-.005,rl+.005)];qc=[min(qmax,10*(hot-ev-10)*(1+a/b)) for a in (rs-.005,rs+.005) for b in (rl-.005,rl+.005)]
  add('Yu',f'Table {tab}; Eq 16',case,'PREDICTOR',pred,pub,pt,'K','Input rounding interval plus output rounding')
  add('Yu',f'Table {tab}; Eqs 2,9',case,'mass flow',mass,m,max(abs(x-mass) for x in mc)+.005001,'kg/s')
  add('Yu',f'Table {tab}; Eqs 7,15',case,'recovered heat',heat,q,max(abs(x-heat) for x in qc)+.005001,'kW')
  if tab==10: add('Yu','p10 Table 10 narrative',case,'PPP indicator (1 PPP, 0 VPP)',int(pred>=0),1,0,'','Text says PPP but negative predictor means VPP; repeated rows share one underlying issue')
for hot,ref in [(100,500),(190,1400),(170,1200)]:add('Yu','Eq 15',f'{hot} C','maximum heat',10*(hot-50),ref,0,'kW')
for name,q,w in [('R227EA 85',99.08,8.41),('R227EA 75',242.46,17.18),('R218 70',500,31.86),('R600 150',1400,215.94),('R245FA 150',1383.01,210.36)]:add('Yu','Tables 2-4,8',name,'implied efficiency',100*w/q,unit='%')
# Vivian: all printed efficiency triples in Tables 4.1-4.3, 5, 6.1-6.3; rounding allowance 0.02 percentage points.
data={ '4.1': '3.77 76.8 2.90;6.73 76.8 5.17;7.38 76.8 5.67;8.37 76.8 6.43;8.44 76.8 6.48;9.08 60.6 5.50;8.84 58 5.13;7.61 71 5.40;8.87 55.5 4.92;8.94 55.9 5;8.43 58.2 4.91;7.36 68.7 5.06;8.81 54.7 4.82;8.06 60.6 4.88;8.81 53.9 4.75;8.79 53.5 4.70;8.17 57.8 4.72', '4.2':'3.79 70.2 2.66;6.73 52.5 3.53;7.24 50.1 3.63;6.92 50.6 3.50;6.58 52.9 3.48;6.61 49.3 3.26;6.36 52.9 3.36;6.62 48.9 3.24;6.57 47.3 3.11;6.09 54 3.29;6.75 46 3.11;6.80 46.2 3.14;6.55 47.6 3.12;5.94 54.3 3.23;6.76 45.7 3.09;6.37 49.3 3.14', '4.3':'6.73 80.7 5.43;7.38 80.7 5.96;8.37 80.7 6.75;8.44 80.7 6.81;9.80 80.7 7.91;10.72 80.7 8.65;9.02 80.7 7.28;11.16 65 7.25;11.10 66 7.33;10.14 69.3 7.03;8.62 80.7 6.96;10.66 63.7 6.79;9.46 71.9 6.80;10.67 62.3 6.65;10.56 61.4 6.48;9.67 68 6.58', '5 simple':'8.44 66.7 5.63;9.02 66.7 6.02;11.16 65 7.25;11.10 66 7.33;10.49 66.7 7;9.51 66.7 6.34;10.66 63.7 6.79;10.04 66.7 6.70;10.67 62.3 6.65;10.56 61.4 6.48','5 regenerative':'9.30 66.7 6.20;12.19 66.7 8.13;11.95 60.7 7.26;11.82 62 7.33;12.11 57.9 7.02;11.19 62.7 7.02;11.87 57.2 6.78;11.73 57.8 6.78;11.82 56.2 6.64;11.84 54.7 6.47','6.1':'5.64 65.7 3.71','6.2':'8.09 71.7 5.80;8.47 68 5.75;8.50 70.5 5.99;8.36 73.5 6.15;9.23 64.5 5.95;8.89 71.1 6.32;10.3 44.6 4.59','6.3':'9.72 76.1 7.40;10.27 73.6 7.56;10.53 75 7.90;9.56 77.6 7.42;10.46 76.4 8;9.69 79 7.65;10.71 77.9 8.34;10.91 76.1 8.30;12.61 49.4 6.23;12.83 42.9 5.50'}
for tab,vals in data.items():
 for i,line in enumerate(vals.split(';'),1):
  a,b,c=map(float,line.split());add('Vivian',f'Table {tab} Eq 4',f'row {i}','system efficiency',a*b/100,c,.02,'percentage points','Conservative allowance for rounding cycle and recovery factors')
add('Vivian','Table 5; p12,p19','best regenerative vs best simple','relative gain',100*(8.13/7.33-1),9,.5,'%','Printed approximately 9%; table gives ~10.9%')
add('Vivian','Table 6.3; p15','butane','system efficiency',6.23,8.40,.02,'%','Narrative inconsistent with table; isobutane row 8.30')
add('Vivian','Table 6.1','R218','relative gain',100*(3.71/2.66-1),unit='%')
add('Vivian','Table 6.2','R227ea','relative gain',100*(6.15/5.67-1),8.5,.1,'%')
add('Vivian','Eq 9 p11','10 K pinch, 50% effectiveness','minimum ideal temperature span',10/(1-.5),unit='K')
for hot,ref in [(120,70.2),(150,76.8),(180,80.7)]:add('Vivian','Tables 4.1-4.3; constant cp approximation',f'{hot} C','heat recovery ceiling',100*(hot-45)/(hot-15),None,None,'%','Assume 35 C cold inlet + 10 K pinch; water cp not exactly constant')
# Quoilin: explicit example and independent dimensional diagnostics; historical secondary evidence.
add('Quoilin','Fig 2 p4','CHP','energy balance',70+18+12,100,0,'%')
add('Quoilin','Fig 2 p4','CHP','useful heat plus electricity',70+18,88,0,'%')
add('Quoilin','Fig 6 p7','market mix','sum',57+20+22+1,100,0,'%')
add('Quoilin','Eq 4 p12','expander example','shaft efficiency',100*.7/1,70,0,'%')
add('Quoilin','Eq 4 p12','expander example','enthalpy-drop ratio',100*(.7+.5)/1,120,0,'%')
add('Quoilin','p6 Honda secondary report','engine efficiency','combined efficiency',28.9*(19.2+2.5)/19.2,32.7,.2,'%','Assume same fuel input; reported values rounded')
for label,bwr in [('steam',.004),('toluene low',.02),('toluene high',.03),('R134a example',.1)]:add('Quoilin','Eq 7 p15; p8',label,'net fraction of gross ignoring other auxiliaries',100*(1-bwr),unit='%')
add('Quoilin','Eq 9 p16','synthetic density 1000 kg/m3, 4 m','static pressure head',1000*9.80665*4/1000,unit='kPa',note='Synthetic, not installation measurement')
with (root/'numerical_checks.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
print(len(rows),Counter(r['status'] for r in rows));print(Counter((r['source'],r['status']) for r in rows))
for r in rows:
 if r['status']=='discrepancy':print(r['source'],r['anchor'],r['case'],r['quantity'],r['calculated'],r['published'],r['absolute_tolerance'])
