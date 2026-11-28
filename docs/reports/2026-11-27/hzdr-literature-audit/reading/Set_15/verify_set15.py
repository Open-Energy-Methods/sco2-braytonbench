"""Independent arithmetic and analytical checks from printed inputs. Python standard library only."""
import math,csv
from pathlib import Path
from collections import Counter
rows=[]
def check(src,anchor,item,value,reference=None,tol=None,unit='',note=''):
    status='derived diagnostic' if reference is None else ('agreement' if abs(value-reference)<=tol else 'discrepancy')
    rows.append(dict(publication=src,anchor=anchor,quantity=item,calculated=f'{value:.12g}',published='' if reference is None else reference,absolute_tolerance='' if tol is None else tol,unit=unit,status=status,note=note))
L='Lecompte 2015';D='Danieli 2019';C='Chen 2023'
# Lecompte, PDF p3 Eqs 4-10; use kelvin and normalize all work by full source sensible heat.
for hot,ref in [(100,.7),(200,3.3)]:
    H=hot+273.15; L0=298.15; opt=math.sqrt(H*L0)
    carn=lambda T: 1-L0/T
    cycle=lambda T:(H-T)/(H-L0)*carn(T)
    tlc=lambda T:1-L0*math.log(T/L0)/(T-L0)
    # Eq 6 optimum independently checked against grid and derivative.
    grid=max(cycle(L0+(H-L0)*i/10000) for i in range(10001))
    check(L,'p3 Eqs 6-7',f'{hot} C maximum cycle efficiency vs grid',cycle(opt),grid,1e-8,'fraction','Grid is independently evaluated, not a published number.')
    check(L,'p3 Eq 7',f'{hot} C derivative at optimum',(-1+H*L0/opt**2)/(H-L0),0,1e-12,'1/K','Analytical stationary point.')
    for k,v in [('optimum temperature C',opt-273.15),('Carnot thermal efficiency at optimum',carn(opt)),('maximum finite-source cycle efficiency',cycle(opt)),('ideal TLC efficiency at full source temperature',tlc(H)),('heat recovery fraction at optimum',(H-opt)/(H-L0))]:check(L,'p3 Eqs 4-10',f'{hot} C {k}',v)
    # Temperature where TLC efficiency equals maximum finite-source cycle efficiency (not Eq 8 thermal efficiency).
    lo=L0+1e-7; hi=H
    for _ in range(100):
        mid=(lo+hi)/2
        if tlc(mid)<cycle(opt):lo=mid
        else:hi=mid
    check(L,'p3 Fig 3 and text',f'{hot} C transition minus optimum',(lo+hi)/2-opt,ref,.15,'K','Interpret transition as equality of source-normalized efficiencies; text uses thermal-efficiency superscript.')
# Reported experimental examples are secondary, not repeated experiments.
check(L,'p12 ref 105','recuperated efficiency gain',100*(7.98/6.15-1),unit='%',note='Secondary experiment, relative gain')
check(L,'p12 ref 103','mixture 0.7/0.3 gain vs pure',100*(1.28/.88-1),unit='%')
check(L,'p12 ref 103','mixture 0.9/0.1 gain vs pure',100*(.92/.88-1),unit='%')
# Danieli Tables 2,4,5,6 (four architectures)
labels=['air','standard sCO2','sCO2+air PH','ORC']
small=[(183.9,.084,.772,.064),(321.8,.204,.892,.182),(473.3,.307,.531,.163),(359,.203,1,.203)]
medium=[(700,.140,.768,.108),(848.8,.224,.926,.207),(1184,.336,.522,.175),(832,.203,1,.203)]
for tab,data in [('2',small),('4',medium)]:
    for name,(w,e,phi,tot) in zip(labels,data):
        check(D,f'Table {tab} Eq 35-38',name+' efficiency identity',e*phi,tot,.001,'fraction','Tolerance accommodates three-digit rounding.')
        check(D,f'Table {tab}',name+' absorbed heat',w/e,unit='kW')
        check(D,f'Table {tab}',name+' available heat',w/(e*phi),unit='kW')
for table,energy in [('5',[(251315.6,18213.9,.725),(155822.9,25832.3,.166),(256133.6,37734.4,.147),(155822.9,29234.7,.188)]),('6',[(583404.1,69395.3,.119),(361041.6,68094.1,.189),(597559.9,94396.3,.158),(361041.6,67824.6,.188)])]:
    for name,(q,w,eta) in zip(labels,energy):check(D,f'Table {table}',name+' lifetime electricity/available heat',w/q,eta,.0006,'fraction','Printed Table 5 air row suspected decimal error.')
for i,name in enumerate(labels):
    check(D,'Tables 2,4; p14',name+' power increase medium vs small',100*(medium[i][0]/small[i][0]-1),[280,None,None,132][i],2,'%', 'p14 gives a range for the two CO2 cycles, not named individual values.' if i in (1,2) else 'Relative growth, not final percent of baseline.')
# More precise ranking vs the swapped percentages in conclusion.
for i,ref_p10,ref_p14 in [(1,47,32),(3,32,47),(0,157,157)]:
    v=100*(small[2][0]/small[i][0]-1)
    check(D,'p10 Tables 2 comparison',labels[i]+' PH power gain',v,ref_p10,1,'%', 'Relative difference.')
    check(D,'p14 conclusion',labels[i]+' PH power gain',v,ref_p14,1,'%', 'Conclusion swaps ORC and standard sCO2.')
for i,ref in [(3,29),(1,46),(0,107)]:
    w=[18213.9,25832.3,37734.4,29234.7];check(D,'p11 Table 5',labels[i]+' PH lifetime electricity gain',100*(w[2]/w[i]-1),ref,1,'%')
for i,ref in [(1,2),(3,2.3)]:
    w=[69395.3,68094.1,94396.3,67824.6];check(D,'p12 Table 6',labels[i]+' air lifetime electricity gain',100*(w[0]/w[i]-1),ref,.2,'%')
check(D,'p10','turbine inlet / compressor inlet pressure',200/76.3,2.62,.005,'ratio')
check(D,'p10-11','air medium/small final power percent',100*700/183.9,380,1,'%','As percent of baseline, not growth.')
check(D,'p10','air medium/small growth as printed +380%',100*(700/183.9-1),380,2,'%')
check(D,'p10','standard sCO2 medium/small final percent',100*848.8/321.8,250,2,'%','Text assigns 250% to standard, 263% to PH; table suggests labels reversed.')
check(D,'p11','sCO2+PH medium/small final percent',100*1184/473.3,263,2,'%')
# Figure 3 age trend: 5 K/year, reported years 7-10 air trace jumps by 20 K.
for year,printed in enumerate([621,626,631,636,641,646,671,676,681,686],1):check(D,'p4 Fig 3',f'air temperature year {year} linear trend',621+5*(year-1),printed,.01,'C','Compare with stated linear 45 K rise across 10 years; not correction of source.')
check(D,'p4 Fig 3','flue gas flow growth',100*(5.649/4.695-1),20,1,'%')
for name,slices in [('air',[17,23,45,15]),('standard min',[5,22,40,5,14,14]),('standard max',[8,27,34,4,12,15]),('PH min',[3,17,45,5,11,4,15]),('PH max',[5,25,38,4,9,4,15]),('ORC',[1,60,7,7,10,15])]:check(D,'p13 Fig 9',name+' cost shares sum',sum(slices),100,1,'%','Checks percentage normalization, not cost model.')
# Table 8: incentives should not lengthen the printed discounted payback.
for name,smallrow,medrow in [('air',(9.9,8.4,10.5,8.9),(5,4.2,5.4,4.5)),('standard min',(8.5,7.2,8.2,6.9),(6.1,5.1,5.7,4.8)),('standard max',(9.5,8,9.2,7.8),(6.8,5.7,6.4,5.4)),('PH min',(7.3,6.1,6.9,5.9),(5.7,4.8,5.4,4.5)),('PH max',(8,6.8,7.7,6.5),(6.2,5.2,5.9,4.9)),('ORC',(7.5,6.4,7.2,6.1),(5.9,5,5.5,4.7))]:
    for size,r in [('small',smallrow),('medium',medrow)]:
        for product,i in [('air',0),('electricity',2)]:check(D,'p13 Table 8',f'{name} {size} {product} incentive payback reduction',r[i]-r[i+1],unit='yr',note='Derived from published payback, no cashflow data reconstructed.')
# Chen design error table.
for name,a,b,ref in [('simple',43.63,43.34,-.66),('recompression',49.4,48.78,-1.25),('reheat',38.52,37.72,-2.07)]:check(C,'p11 Table 5',name+' relative efficiency error',100*(b/a-1),ref,.02,'%')
# Figures 7-8 printed labels, not digitized curves.
sets=[('simple CIT',[.476,.4701,.4627,.4529,.4415],[.4762,.4681,.4622,.4557,.444]),('simple TIT',[.36,.4,.4302,.4531,.476],[.3713,.4053,.4328,.4565,.4762]),('recomp CIT',[.494,.4755,.4531,.425,.398],[.4935,.4671,.4527,.4348,.4054]),('recomp TIT',[.381,.4215,.4508,.4739,.494],[.3955,.4296,.455,.4766,.4935])]
for name,a,b in sets:
    vals=[]
    for idx,(x,y) in enumerate(zip(a,b)):
        err=100*(y/x-1);vals.append(abs(err));check(C,'p12 Figs 7-8',f'{name} point {idx+1} relative error',err,unit='%')
    if 'TIT' in name:check(C,'p11 text; p12 Figs 7-8',name+' max absolute relative error',max(vals),3.14 if name.startswith('simple') else 3.81,.02,'%')
# p10 exergy, ambient inferred rather than assumed from unprinted source.
mg=63.5;cp=1.149;Tin=578+273.15
ex=lambda T0: mg*cp*(Tin-T0-T0*math.log(Tin/T0))/1000
check(C,'p10 Eq 1.34','source exergy at assumed ambient 25 C',ex(298.15),17.521,.01,'MW','Ambient assumption explicitly made; printed excerpt does not specify T0.')
lo,hi=250.,350.
for _ in range(100):
    mid=(lo+hi)/2
    if ex(mid)>17.521:lo=mid
    else:hi=mid
check(C,'p10 Eq 1.34','ambient inferred from reported exergy',(lo+hi)/2-273.15,unit='C')
for name,w,eta,cost,rat1,rat2 in [('simple',5.964,.340,2.989,130.9,182.3),('recomp',5.822,.332,3.894,134.9,163.2),('intercool',7.116,.406,2.724,131.6,242.8),('reheat',5.093,.291,2.930,129.7,159.5)]:
    check(C,'p13 Table 11 Eq 1.36',name+' exergy efficiency',w/17.521,eta,.0006,'fraction')
    check(C,'p15-17',name+' cost at 478 C',cost*rat1/100,unit='$/GJ')
    check(C,'p16-17',name+' cost at half gas flow',cost*rat2/100,6.614 if name=='intercool' else None,.004 if name=='intercool' else None,'$/GJ')
    check(C,'p13 Fig 9',name+' product-exergy cost unit conversion',cost*3.6,unit='$/MWh',note='Dimensional conversion, not a claim of LCOE.')
# Design normalization and correlation checks
phi=.02971
ratio=(-.7069+168.6*phi-8089*phi**2+1.828e5*phi**3-1.638e6*phi**4)/.6778
check(C,'p8 Eq 1.19','compressor map normalization at design',ratio,1,.002,'ratio')
v=.7476;check(C,'p8 Eq 1.24','turbine map normalization at design',1.0626*v**4-3.0874*v**3+1.3668*v**2+1.3567*v+.17992,1,.002,'ratio')
f=.0225;check(C,'p8 Eq 1.20','head coefficient continuity at surge join',.04049+54.6*f-2505*f*f+5.322e4*f**3-4.987e5*f**4,.4815,.002,'ratio')
for r in [.5,.55,.7,.85,1]:
    check(C,'p9 Eq 1.26','equal hot/cold flow scale '+str(r),r**.8,unit='UA/UA_design')
    check(C,'p9 Eq 1.27','pressure drop scale '+str(r),r**1.75,unit='dp/dp_design')
for cr in [.2,.5,.9]:
    for eps in [.2,.4,.6]:
        # For Cmin mixed / Cmax unmixed, literal Eq 1.13 has no minus sign.
        val=math.log(cr*math.log(1-eps)+1)/cr
        check(C,'p8 Eq 1.13 lower branch',f'Cr={cr}, eps={eps} printed NTU',val,unit='dimensionless',note='Negative NTU is nonphysical; missing leading minus sign suspected.')
        check(C,'p8 Eq 1.13 lower branch',f'Cr={cr}, eps={eps} sign-corrected NTU',-val,unit='dimensionless',note='Proposed correction, not source reproduction.')
check(C,'p11 Eq 1.43','capital recovery factor',.12*1.12**20/(1.12**20-1),unit='1/yr')
check(C,'p16-17','55% gas mass flow threshold',.55*63.5,unit='kg/s')
check(C,'p16','50% gas mass flow',.5*63.5,31.75,0,'kg/s')
with (Path(__file__).parent/'numerical_checks.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
print(len(rows),Counter(r['status'] for r in rows));print(Counter((r['publication'],r['status']) for r in rows))
for r in rows:
    if r['status']=='discrepancy':print(r['publication'],r['quantity'],r['calculated'],r['published'])
