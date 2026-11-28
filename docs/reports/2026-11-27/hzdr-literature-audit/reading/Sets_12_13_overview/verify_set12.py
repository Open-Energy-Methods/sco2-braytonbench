"""Set 12 independent arithmetic checks. No plant model or experiment is executed."""
import csv, math
from pathlib import Path
from scipy.stats import chi2, t
out=Path(__file__).parent
rows=[]
def check(src,anchor,name,calc,reported=None,tol=None,unit='',note=''):
    status='derived diagnostic' if reported is None else ('agreement within stated tolerance' if abs(calc-reported)<=tol else 'comparison discrepancy')
    rows.append(dict(source=src,anchor=anchor,quantity=name,calculated=f'{calc:.10g}',published='' if reported is None else reported,absolute_tolerance='' if tol is None else tol,unit=unit,status=status,note=note))
def gci(v,r21,r32):
    f1,f2,f3=v; d21=f2-f1; d32=f3-f2; s=math.copysign(1,d32/d21); p=abs(math.log(abs(d32/d21)))/math.log(r21)
    for _ in range(10000):
        q=math.log((r21**p-s)/(r32**p-s)); pn=abs(math.log(abs(d32/d21))+q)/math.log(r21)
        if abs(pn-p)<1e-12: p=pn; break
        p=pn
    else: raise RuntimeError('No convergence')
    ext=(r21**p*f1-f2)/(r21**p-1); ea=abs((f1-f2)/f1)*100; ee=abs((ext-f1)/ext)*100; g=1.25*ea/(r21**p-1)
    return p,ext,ea,ee,g
cases=[('monotonic',(6.063,5.972,5.863),1.5,1.333,(1.53,6.1685,1.5,1.7,2.2)),('p below 1',(10.7880,10.7250,10.6050),2,2.143,(.75,10.8801,.6,.9,1.1)),('oscillatory',(6.0042,5.9624,6.0909),2,2.143,(1.51,6.0269,.7,.4,.5))]
for label,v,r21,r32,ref in cases:
    for n,x,y,tol,unit in zip(('apparent order','extrapolated value','approximate relative error','extrapolated relative error','fine-grid GCI'),gci(v,r21,r32),ref,(.015,.002,.05,.05,.05),('','','%','%','%')):
        check('Celik 2008','PDF p2 Table 1',label+' '+n,x,y,tol,unit,'Using printed rounded ratios and solution values; extrapolation tolerance accounts for input rounding.')
for label,N in [('monotonic',(18000,8000,4500)),('other',(18000,4500,980))]:
    for name,a,b in [('r21',N[0],N[1]),('r32',N[1],N[2])]: check('Celik 2008','PDF p2 Table 1',label+' '+name,math.sqrt(a/b),unit='',note='2-D equal total area assumption')
for n,upper,lower in [(1,31.62,.45),(2,6.26,.52),(5,2.45,.63),(10,1.75,.70),(20,1.44,.76),(30,1.34,.80),(40,1.28,.82),(50,1.24,.84),(60,1.22,.85)]:
    for side,value,ref in [('upper',math.sqrt(n/chi2.ppf(.025,n)),upper),('lower',math.sqrt(n/chi2.ppf(.975,n)),lower)]:
        check('Moffat 1988','PDF p9 Table 1',f'df={n} {side} sigma/S',value,ref,max(.01,.012*ref),note='Two-sided 95% chi-square interval; tolerance allows tabulation approximation, not exact agreement.')
for N in (2,5,10,30,100,1000): check('Moffat 1988','PDF p2,13',f'95% two-sided Student t, N={N}',t.ppf(.975,N-1),note='Diagnostic: t tends to 1.96, so not always greater than 2.')
# Synthetic uncertainty propagation: 10 kW heat, 10 K difference, two 0.2 K standard uncertainties.
for rho in (-1,0,.5,1):
    ud=math.sqrt(max(0,2*.2**2*(1-rho))); uh=math.hypot(.01,ud/10)*100
    check('Moffat 1988','PDF p3 Eq 4; extension',f'synthetic deltaT standard uncertainty rho={rho}',ud,unit='K',note='Covariance extension; not a published result.')
    check('Moffat 1988','PDF p3 Eq 4; extension',f'synthetic heat-transfer coefficient relative standard uncertainty rho={rho}',uh,unit='%',note='Assumes independent 1% heat-input uncertainty and exact area.')
check('Moffat 1988','PDF p3 sequential perturbation','synthetic h sensitivity central difference for deltaT',((10000/(10+.2))-(10000/(10-.2)))/.4,unit='W/K^2',note='Compare analytic derivative -100 W/K^2; unit area omitted.')
check('Moffat 1988','PDF p3 sequential perturbation','synthetic h sensitivity analytic',-10000/10**2,unit='W/K^2')
check('Wang 2021','PDF p23 ORC DRL example','relative tracking-error reduction',(1-.19/2.16)*100,unit='%',note='Secondary ORC example; not sCO2 experimental validation.')
check('Wang 2021','PDF p23 ORC DRL example','PID-to-DRL error ratio',2.16/.19,note='Secondary ORC example.')
check('Wang 2021','PDF p11 Eq 41','synthetic excursion-normalized error',3/20*100,unit='%',note='Illustrative 3 K residual, 20 K measured excursion; not digitized data.')
check('Wang 2021','PDF p11 Eq 41','synthetic absolute-temperature relative error',3/320*100,unit='%',note='Illustrative reference temperature 320 K; different denominator.')
check('Wang 2021','PDF p1 and 21','difference in printed critical-temperature values',31.3-31.1,unit='K',note='Internal inconsistency; 31.3 C should not be adopted as physical critical point.')
check('Moffat 1988','PDF p2','100 kHz readings per millisecond',100000*.001,100,0,unit='readings',note='Count agrees; statistical independence does not follow from sample rate alone.')
with (out/'numerical_checks.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
from collections import Counter
print(len(rows),Counter(r['status'] for r in rows))
for r in rows:
    if r['status']=='comparison discrepancy' or r['source']=='Celik 2008' and 'fine-grid' in r['quantity']: print(r)
