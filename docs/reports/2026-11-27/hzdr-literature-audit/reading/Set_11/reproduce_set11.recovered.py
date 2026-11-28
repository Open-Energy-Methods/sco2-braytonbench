from pathlib import Path
import csv,math,collections
out=Path(__file__).parent
rows=[]
def add(s,p,q,f,v,pub='',u='',st='derived diagnostic',note=''):
 rows.append(dict(source=s,page=p,quantity=q,formula=f,calculated=f'{v:.10g}',published=pub,unit=u,status=st,note=note))
k='B2-13';l='B2-02';m='B1R-06'
# Table 1: relative difference with source result as denominator; printed precision varies.
for name,ref,calc,pub in [('Shao pressure',7.74,7.81,.9),('Yadong temperature',746.84,744.92,-.26),('Yadong pressure',7.94,7.91,-.38),('Yadong efficiency',90.45,90.88,.48),('Vilim compressor temperature',596.97,601.24,.71),('Vilim compressor pressure',11.94,11.81,-1.1),('Vilim compressor efficiency',66.5,67.7,1.7),('Vilim expander temperature',749.15,752.65,.47),('Vilim expander pressure',7.89,7.94,.63),('Vilim expander efficiency',85,83.9,-1.3),('Kus compressor temperature',338.98,339.71,.22),('Kus compressor pressure',15.32,15.4,.52),('Kus compressor efficiency',85,84.1,-1.06),('Kus expander temperature',859.85,853.12,-.78),('Kus expander pressure',8.82,8.75,-.79),('Kus expander efficiency',89.44,90.01,.64)]:
 v=100*(calc/ref-1);st='agreement' if abs(v-pub)<=.055 else 'comparison discrepancy';add(k,7,name,f'100*({calc}/{ref}-1)',v,pub,'%',st,'Table 1, tolerance 0.055 pp (rounding-aware); not new component validation')
for name,ref,calc,pub in [('system pressure ratio',2.42,2.45,1.24),('system cycle efficiency',44.35,45.08,1.65),('system net power',50,50.52,1.04)]:
 v=100*(calc/ref-1);add(k,9,name,f'100*({calc}/{ref}-1)',v,pub,'%', 'agreement' if abs(v-pub)<.01 else 'comparison discrepancy','Table 3, numerical reference comparison')
for b,a,idx in [(40.32,41.51,1),(37.95,39.21,2),(36.76,37.42,3)]:
 add(k,21,f'case {idx} absolute efficiency gain',f'{a}-{b}',a-b,'','percentage points');add(k,21,f'case {idx} relative efficiency gain',f'100*({a}/{b}-1)',100*(a/b-1),'','%')
add(k,21,'minimum absolute gain','37.42-36.76',37.42-36.76,.66,'pp','agreement','Abstract range refers to percentage points')
add(k,21,'maximum absolute gain','39.21-37.95',39.21-37.95,1.26,'pp','agreement')
add(k,9,'main compressor flow','150*0.7',150*.7,105,'kg/s','agreement','p.17')
add(k,9,'recompressor flow','150*(1-0.7)',150*(1-.7),45,'kg/s','agreement','p.17')
add(k,9,'implied heat input','13.68/0.4435',13.68/.4435,'','MW')
add(k,9,'implied heat rejected (closed cycle)','13.68/0.4435-13.68',13.68/.4435-13.68,'','MW','derived diagnostic','Ignoring external parasitics and other heat losses')
add(k,17,'settling time relative increase','100*(61/31-1)',100*(61/31-1),'','%')
add(k,17,'wall thickness ratio','150/50',3,'','ratio')
add(k,17,'TIT ramp duration','(873.15-773.15)/10',10,10,'s','agreement')
add(k,17,'primary heater loss at 50%','0.15*0.5',.075,'','MPa')
add(k,17,'primary heater loss at 150%','0.15*1.5',.225,'','MPa')
add(k,8,'hydraulic diameter semicircle d=2mm','pi*2/(pi+2)',math.pi*2/(math.pi+2),'','mm')
add(k,8,'wetted perimeter semicircle d=2mm','(pi+2)*2/2',(math.pi+2)*2/2,'','mm','derived diagnostic','Printed expression uses (pi+2)/pi rather than /2')
add(k,8,'flow area semicircle d=2mm','pi*2**2/8',math.pi*4/8,'','mm2','derived diagnostic','Printed expression lacks squared diameter; dimensionally invalid')
for re in (1000,2300,5000,10000):
 f=15.78/re if re<=2300 else (1.82*math.log10(re)-1.64)**-2/4
 add(k,8,f'Fanning factor Re={re}','15.78/Re or (1.82*log10(Re)-1.64)^(-2)/4',f,'','dimensionless','derived diagnostic','Eq.16 is Fanning pressure-drop form')
# The following review-derived calculations are not independent experiments.
add(l,14,'Tang efficiency absolute gain','87.72-82.26',87.72-82.26,'','pp')
add(l,14,'Tang efficiency relative gain','100*(87.72/82.26-1)',100*(87.72/82.26-1),'','%')
for name,p,pr in [('SNL',7.687,1.818),('KAERI',7.94,1.75),('KAIST',7.6,1.9),('SRI',8.517,1.91),('CAS',8,2.5),('SMDERI',8.3,1.45),('XTPRI',8.3,1.99)]:
 add(l,14,f'{name} implied discharge pressure',f'{p}*{pr}',p*pr,'','MPa','derived diagnostic','Table 2 design values, not necessarily measured')
for name,n,d in [('SNL',75000,37.36),('CAS',40000,96),('SRI',27409,116)]:
 add(l,15,f'{name} implied impeller tip speed',f'pi*{d}/1000*{n}/60',math.pi*d/1000*n/60,'','m/s','derived diagnostic','Tables 2-3 design data')
# Historical Marchionni screening and component tables
add(m,3,'high-temperature theoretical heat','918*0.30',918*.30,275,'TWh','agreement','Approximate rounded numerical match to abstract, but >270 vs >300 C threshold differs')
add(m,3,'high-temperature Carnot potential','279*0.55',279*.55,154,'TWh','rounding caution','Rounded percentages and approximate narrative')
add(m,3,'industrial share total final energy','12350*0.259',12350*.259,3196,'TWh','rounding caution','Percentages rounded')
add(m,3,'Carnot share total waste heat','100*279/918',100*279/918,'','%')
add(m,3,'industrial exhaust share implied','100*918/3196',100*918/3196,29,'%', 'agreement','Nearest whole percent')
add(m,4,'output implied by source capacity and efficiency','300*0.2',60,50,'kW','comparison discrepancy','If 300 kW is supplied heat and 20% is system efficiency, output is 60 kW; recovery/parasitic basis not specified')
add(m,4,'source duty implied by 50 kW and efficiency','50/0.2',250,300,'kW','comparison discrepancy','Same inconsistency as preceding check; not a separate independent defect')
add(m,4,'implied efficiency of 50 kW on 300 kW','100*50/300',100*50/300,20,'%','comparison discrepancy','Same statement; possibly approximate sizing')
add(m,6,'upper end pressure ratio','300/75',4,4,'ratio','agreement')
add(m,6,'lower end pressure ratio','250/75',250/75,'','ratio')
for name,w,q in [('Echogen',8000,33000),('SNL',300,780),('KAPL',100,835),('KAIST/KAERI',300,1300),('KIER',80,611),('TIT/IAE',10,160),('BUL',50,700)]:
 add(m,9,f'{name} ratio of listed ratings',f'100*{w}/{q}',100*w/q,'','%','derived diagnostic','Not thermal efficiency: source capacity and net-power ratings need not be simultaneous or on same boundary')
with (out/'new_numerical_checks.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
print(len(rows),collections.Counter(r['status'] for r in rows))
