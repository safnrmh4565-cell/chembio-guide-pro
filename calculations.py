"""Pure calculations with validation; method assumptions are shown in UI."""
import math
import numpy as np

def check(*values):
    if any(not math.isfinite(v) or v < 0 for v in values):
        raise ValueError('Masukkan angka yang terhingga dan tidak negatif.')

def positive(*values):
    check(*values)
    if any(v <= 0 for v in values): raise ValueError('Massa, normalitas, faktor dan penyebut harus lebih dari nol.')

def corrected(v, b):
    check(v,b)
    if v < b: raise ValueError('Volume sampel lebih kecil daripada blanko. Periksa data; jangan ubah hasil negatif secara paksa.')
    return v-b

def acid(v,b,n,m,mw):
    positive(n,m,mw); d=corrected(v,b)
    return {'Bilangan asam (mg KOH/g)':d*n*56.1/m, 'FFA (%)':d*n*mw/(10*m)}

def peroxide(v,b,n,m):
    positive(n,m)
    return {'Bilangan peroksida (meq/kg)':corrected(v,b)*n*1000/m}

def fiber(a,b,m):
    positive(m); d=corrected(b,a)
    if d > m: raise ValueError('Massa residu melebihi massa sampel; periksa penimbangan.')
    return {'Residu (g)':d, 'Serat kasar menurut diktat (%)':100*d/m}

def pi(a,b):
    if not all(math.isfinite(x) for x in [a,b]) or a>=b: raise ValueError('Masukkan dua pKa berurutan yang mengapit spesies netral.')
    return {'Titik isoelektrik (pI)':(a+b)/2}

def kjeldahl(v,b,n,m,f):
    positive(n,m,f); nitrogen=corrected(v,b)*n*14.007*100/m
    return {'Nitrogen (%)':nitrogen,'Protein kasar (%)':nitrogen*f}

def vitamin(vs,bs,vc,bc,standard,fp,w,wr,claim):
    positive(standard,fp,w,wr,claim)
    delta=corrected(vs,bs); positive(delta)
    factor=standard/delta
    amount=corrected(vc,bc)*factor*fp*wr/w
    return {'Faktor dye (mg/mL)':factor,'Vitamin C (mg/tablet)':amount,'Terhadap etiket (%)':amount/claim*100}

def biuret(x,y,a,fp):
    positive(fp); check(a,*x,*y)
    if len(x)!=len(y) or len(x)<3 or len(set(x))<3: raise ValueError('Isi sedikitnya tiga pasangan konsentrasi berbeda dan absorbansi yang sepadan.')
    x=np.asarray(x,float); y=np.asarray(y,float)
    slope,intercept=np.polyfit(x,y,1)
    if slope<=0 or np.ptp(y)==0: raise ValueError('Kurva harus memiliki kemiringan positif dan absorbansi bervariasi.')
    r2=1-float(np.sum((y-(slope*x+intercept))**2)/np.sum((y-y.mean())**2))
    measured=(a-intercept)/slope
    if measured<0: raise ValueError('Konsentrasi hasil regresi negatif; periksa blanko atau ulangi pengukuran.')
    return {'Konsentrasi terukur':float(measured),'Konsentrasi setelah pengenceran':float(measured*fp),'R²':r2},float(slope),float(intercept),not (min(x)<=measured<=max(x))
