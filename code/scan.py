# MO 505921: X~N(gx,gx), Y~N(gy,gy), Z~N(gz,gz) indep. U=tanh X, V=tanh Y tanh Z. Want F_U(t)>=F_V(t) all t.
import mpmath as mp, sys
mp.mp.dps=30
def FU(t,gx): return mp.ncdf((mp.atanh(t)-gx)/mp.sqrt(gx))
def FV(t,gy,gz):
    # P(tanh Y tanh Z <= t) = int phi_Y(y) P(tanh Z <= t/tanh y) [y>0] + P(tanh Z >= t/tanh y) [y<0]
    def inner(y):
        ty=mp.tanh(y); r=t/ty
        dens=mp.npdf(y,gy,mp.sqrt(gy))
        if r>=1: c=1 if ty>0 else 0
        elif r<=-1: c=0 if ty>0 else 1
        else:
            pz=mp.ncdf((mp.atanh(r)-gz)/mp.sqrt(gz))
            c=pz if ty>0 else 1-pz
        return dens*c
    s=mp.sqrt(gy); 
    pts=[gy-40*s,-mp.atanh(abs(t)) if abs(t)<1 else 0,0,mp.atanh(abs(t)),gy+40*s]
    pts=sorted(set(pts))
    return mp.quad(inner,pts)
gy=mp.mpf(sys.argv[1]); gz=mp.mpf(sys.argv[2])
H=1/gy+1/gz; gxs=[mp.mpf(x) for x in sys.argv[3:]] or [1/H]
ts=[-1+mp.mpf(10)**(-k) for k in (12,9,6,4,3,2)]+[mp.mpf(x)/10 for x in range(-9,10)]+[1-mp.mpf(10)**(-k) for k in (2,3,4,6,9,12)]
for gx in gxs:
    print('gx',mp.nstr(gx,8))
    for t in ts:
        a=FU(t,gx); b=FV(t,gy,gz)
        print('  t=%-22s FU-FV=%s  (FU=%s)'%(mp.nstr(t,12),mp.nstr(a-b,6),mp.nstr(a,6)))
