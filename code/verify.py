# Two-way numerics for MO 505921.
# Method 1: mpmath quadrature of F_U, F_V on a t-grid; for each gx find t with F_U(t) < F_V(t).
# Method 2: Monte Carlo (numpy, 4e6 samples) at that t; plus consistency identity and small-ball rates.
import mpmath as mp, numpy as np, sys
mp.mp.dps=40
def FU(t,gx): return mp.ncdf((mp.atanh(t)-gx)/mp.sqrt(gx))
def FV(t,gy,gz):
    def inner(y):
        ty=mp.tanh(y); r=t/ty; dens=mp.npdf(y,gy,mp.sqrt(gy))
        if r>=1: c=1 if ty>0 else 0
        elif r<=-1: c=0 if ty>0 else 1
        else:
            pz=mp.ncdf((mp.atanh(r)-gz)/mp.sqrt(gz)); c=pz if ty>0 else 1-pz
        return dens*c
    s=mp.sqrt(gy); a=mp.atanh(abs(t))
    return mp.quad(inner,sorted(set([gy-30*s,-a,0,a,gy+30*s])))
np.seterr(divide="ignore", invalid="ignore")  # MC z-score is nan when both MC estimates are 0 or 1
rng=np.random.default_rng(12345)
ts=[mp.tanh(mp.mpf(l)/4) for l in range(-120,121,3)]
for gy,gz in [(1,1),(float(mp.log(2)),float(mp.log(2))),(0.3,2.0),(4.0,4.0),(0.05,0.05)]:
    gyM,gzM=mp.mpf(gy),mp.mpf(gz)
    FVs=[FV(t,gyM,gzM) for t in ts]
    Y=rng.normal(gy,np.sqrt(gy),4_000_000); Z=rng.normal(gz,np.sqrt(gz),4_000_000); V=np.tanh(Y)*np.tanh(Z)
    worst_ok=None
    for gx in np.geomspace(1e-3,1e2,61):
        d=[FU(t,mp.mpf(gx))-fv for t,fv in zip(ts,FVs)]
        i=min(range(len(ts)),key=lambda j:d[j])
        t=float(ts[i])
        X=rng.normal(gx,np.sqrt(gx),4_000_000); mcU=(np.tanh(X)<=t).mean(); mcV=(V<=t).mean()
        se=np.sqrt(mcU*(1-mcU)/4e6+mcV*(1-mcV)/4e6)
        z=(mcU-mcV)/se
        if worst_ok is None or float(d[i])>worst_ok[0]: worst_ok=(float(d[i]),gx,t,z)
        assert d[i]<0, (gy,gz,gx)
    print(f"gY={gy:.4f} gZ={gz:.4f}: every gx in [1e-3,1e2] (61 pts) has t with F_U<F_V; "
          f"least-violated gx={worst_ok[1]:.4g}: min_t(F_U-F_V)={worst_ok[0]:.3e} at t={worst_ok[2]:.3f}, MC z={worst_ok[3]:.1f}")
    # consistency identity check for V: P(L>a)=E[e^{-L}1{L<-a}], L=2 atanh V
    L=2*np.arctanh(np.clip(V,-1+1e-16,1-1e-16))
    for a in [0.0,0.5,2.0]:
        print(f"   a={a}: P(L>a)={np.mean(L>a):.5f}  E[e^-L 1(L<-a)]={np.mean(np.exp(-L)*(L<-a)):.5f}")
    for e in [1e-2,1e-3]:
        print(f"   small ball eps={e}: P(|V|<=eps)/eps={np.mean(np.abs(V)<=e)/e:.3f}  (eps log(1/eps) growth)")
print("all assertions passed (every case has a grid point with F_U(t) < F_V(t))")
