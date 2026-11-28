"""Independent arithmetic checks using printed table data, not a plant reproduction."""
import csv, math
from pathlib import Path
out=Path(__file__).parent; rows=[]
def add(src,anchor,quantity,calc,reported=None,tol=None,unit='',note=''):
 status='derived diagnostic' if reported is None else ('agreement within stated tolerance' if abs(calc-reported)<=tol+1e-12 else 'comparison discrepancy')
 rows.append([src,anchor,quantity,format(calc,'.10g'),reported,tol,unit,status,note])
# Hou Table 9: exergy (kW), unit cost ($/GJ), cost rate ($/s).
streams=[(1,0,0,0),(2,36523,9.51,.3473),(3,43658,9.39,.4101),(4,104485,7.24,.7564),(5,30677,7.24,.2221),(6,22476,7.24,.1627),(7,5375,7.24,.0389),(8,1166,7.24,.0084),(9,86174,4,.3447),(10,20240,13.66,.2764),(11,23571,14.6,.3431),(12,29044,15.3,.4457),(13,44545,13.66,.6083),(14,29124,13.66,.3977),(15,21804,13.66,.2978),(16,20881,13.66,.2852),(17,6,15.23,.000098),(18,29,29.38,.0009),(19,722,20.69,.0149),(20,3189,15.23,.0486),(21,525,15.23,.0080),(22,145,0,0),(23,271,45.39,.0123),(24,146,0,0),(25,274,35.2,.0096),('WC1',40011,8.37,.3350),('WGT',71151,8.37,.5958),('WC2',4014,15.95,.0640),('WT1',13832,15.95,.2206),('Wpu',30,19.40,.0006),('WT2',2178,19.40,.0423)]
for i,e,c,cost in streams:
 # 0.005 $/GJ and 0.5 kW for 2-decimal and integer inputs; allow extra for displayed one-decimal prices and 4 $/GJ (assumed exact fuel input).
 dc=.05 if i in [11,12,25] else .005
 tol=(abs(e)*dc+abs(c)*.5+dc*.5)/1e6+(.0000005 if i==17 else .00005)
 add('Hou 2018','p7 Table 9',f'stream {i} cost flow',e*c/1e6,cost,tol,'$/s','Rounded displayed inputs and cost rate; fuel/cooling zero rates are table assumptions.')
# Table 10 component balances and ratios. Overall sums include internal flows.
components=[('C1',40011,36523,3488,91.28,105.15,44.07,149.21,29.53),('RE1',8201,7136,1066,87.01,27.77,12.57,40.34,31.16),('CC',129832,104485,25348,80.48,530.53,5.67,536.20,1.06),('GT1',73808,71151,2657,96.40,69.23,221.28,290.51,76.17),('H1',17100,15501,1599,90.65,41.69,139.63,181.32,77.01),('H2',4209,2466,1742,58.60,45.41,11.36,56.77,20.01),('T1',15421,13832,1589,89.69,78.13,36.14,114.27,31.63),('RE2',7320,5473,1847,74.77,90.79,9.55,100.34,9.52),('H3',923,693,230,75.08,11.31,5.34,16.65,32.06),('Cooler1',641,126,515,19.68,25.30,12.79,38.10,33.59),('C2',4014,3331,684,82.97,39.27,9.64,48.91,19.71),('T2',2664,2178,486,81.77,26.63,6.05,32.68,18.50),('Cooler2',518,127,391,24.55,21.44,6.21,27.65,22.45),('Pump',30,23,7,76.51,.49,.66,1.14,57.43),('Overall',304692,263044,41648,86.33,1113.13,520.96,1634.09,31.88)]
for name,ef,ep,ed,eta,cd,z,total,f in components:
 add('Hou 2018','p7 Table 10',name+' exergy destruction',ef-ep,ed,1.5,'kW','Three integer rounded inputs.')
 val=100*ep/ef; lo=100*(ep-.5)/(ef+.5); hi=100*(ep+.5)/(ef-.5)
 add('Hou 2018','p7 Table 10',name+' product/fuel ratio',val,eta,max(val-lo,hi-val)+.005,'%','Component boundary; overall table sums internal flows, not net cycle efficiency.')
 add('Hou 2018','p7 Table 10',name+' total cost',cd+z,total,.015,'$/h','Two decimal inputs and output.')
 val=100*z/(z+cd); lo=100*(z-.005)/(z+cd); hi=100*(z+.005)/(z+cd)
 add('Hou 2018','p7 Table 10',name+' exergoeconomic factor',val,f,max(val-lo,hi-val)+.005,'%','Rounded Z and CD; denominator recomputed.')
for col,label,unit in [(1,'EF','kW'),(2,'EP','kW'),(3,'ED','kW'),(5,'CD','$/h'),(6,'Z','$/h'),(7,'total cost','$/h')]:
 add('Hou 2018','p7 Table 10','sum of components '+label,sum(c[col] for c in components[:-1]),components[-1][col],7.5 if col<4 else .075,unit,'14 rounded rows plus total.')
add('Hou 2018','p5 Eq 8, p7 Table 9','WHR net power',13832+2178-4014-30,unit='kW',note='Table 9 baseline, not optimized case.')
add('Hou 2018','p5 Eq 9, p7 Table 9','whole net power',71151+13832+2178-40011-4014-30,unit='kW',note='Table 9 baseline.')
add('Hou 2018','p5 Eq 12, p7 Table 9','WHR exergy efficiency',(13832+2178-4014-30)/22476*100,unit='%',note='Exhaust at state 6; baseline.')
add('Hou 2018','p5 Eq 13, p7 Table 9','whole net/fuel exergy',(71151+13832+2178-40011-4014-30)/86174*100,unit='%',note='Assumes fuel stream 9 as input; not Table 10 internal sum.')
add('Hou 2018','p5 Eq 17, p6','capital recovery factor',.1*1.1**20/(1.1**20-1),unit='1/year',note='10% and 20 years.')
add('Hou 2018','p4 Eq 6','CEPCI escalation 2001 to 2017',623.5/394,unit='ratio')
add('Hou 2018','p10, p12','cost point B versus conclusion',3.95,3.98,.01,'cent/kWh','Conflicting source statements; not resolved.')
add('Hou 2018','p10','optimal compressor ratio fraction of upper bound',4.19/4.2*100,unit='%')
add('Hou 2018','p10','GT-only exergy efficiency implied by relative gain',62.23/1.1728,unit='%',note='Conditional on gain being relative, not percentage points.')
# Quoilin Table 6 (percent). Rounding propagated for products.
for name,a,b,c in [('80C',7.83,69.29,5.42),('100C',9.98,64,6.40),('120C',10.50,56.76,5.97),('optimal',10.61,61.93,6.57),('correlated pump',9.88,64.71,6.40)]:
 add('Quoilin 2011','p5 Eqs 24-26; p7 Table 6',name+' overall efficiency',a*b/100,c,(a+b)*.005/100+.005001,'%', 'Product of printed cycle and heat-recovery efficiency; two-decimal rounding.')
add('Quoilin 2011','p7 Table 6','optimal versus 100C absolute improvement',6.57-6.40,unit='percentage points')
add('Quoilin 2011','p7 Table 6','optimal versus 100C relative improvement',(6.57/6.40-1)*100,unit='%')
add('Quoilin 2011','p7 Eq 30','filter response at one time constant',1-math.exp(-1),unit='fraction')
add('Quoilin 2011','p7 Eq 30','filter 95% response time',-2*math.log(.05),unit='s')
add('Quoilin 2011','p7 Eq 30','filter cutoff frequency',1/(2*math.pi*2),unit='Hz')
# Desideri Table 1 expanded uncertainties (k=2) expressed as engineering units.
for label,fs,pct,unit in [('mass flow',1.8,.09,'kg/s'),('electrical power',34.6,.1,'kW'),('heat sink flow',31.5,.9,'m3/h'),('heat source flow',18,.8,'m3/h')]:
 v=fs*pct/100
 add('Desideri 2016','p6 Table 1',label+' expanded uncertainty',v,unit=unit,note='Percent of full scale, not percent of reading; upper endpoint used for heat sink full scale.')
 add('Desideri 2016','p6 Table 1',label+' standard uncertainty',v/2,unit=unit,note='Assuming stated k=2 expansion.')
add('Desideri 2016','p6 Table 1','RTD standard uncertainty',.2/2,unit='K')
add('Desideri 2016','p6 Table 1','pressure standard uncertainty',.016/2,unit='bar')
add('Desideri 2016','p6 Table 1','relative power uncertainty at 5.5 kW',.0346/5.5*100,unit='%',note='Expanded, excludes pump and other errors.')
add('Desideri 2016','p6 Table 1','relative power uncertainty at 0.55 kW',.0346/.55*100,unit='%',note='Illustrative 90% power reduction; expanded uncertainty.')
add('Desideri 2016','p11 Eq 28','real-time factor at PCE 100%',100/100,unit='ratio')
add('Desideri 2016','p11 Eq 28','real-time factor at PCE 110%',110/100,unit='ratio',note='Illustrative approximate Fig. 6c 90-CV value, not digitized.')
with (out/'numerical_checks_set13.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['source','anchor','quantity','calculated','published','absolute_tolerance','unit','status','note']);w.writerows(rows)
from collections import Counter
print(len(rows),Counter(r[7] for r in rows))
for r in rows:
 if r[7]=='comparison discrepancy': print(r)
