"""Cycle-length thresholds from verification bounds: if every n < N reaches 1, a nontrivial cycle has all elements >= N, so
0 < K/p - log2 3 <= log2(1+1/(3N)).  The minimal p is the denominator of the simplest fraction in that interval.  150+ digit arithmetic."""
from mpmath import mp, mpf, log, floor, ceil
mp.dps=250
x=log(3)/log(2)
def c(N): return log(1+mpf(1)/(3*N))/log(2)
def simplest(lo,hi):
    fl=int(floor(lo))
    if fl+1<=hi: return (fl+1,1)
    n,d=simplest(1/(hi-fl),1/(lo-fl)); return (fl*n+d,n)
a=[];y=x
for _ in range(26):
    ai=int(floor(y)); a.append(ai); y=1/(y-ai)
print("first 24 partial quotients of log2(3):",a[:24])
hm1,km1,h0,k0=1,0,a[0],1; conv=[(h0,k0)]
for ai in a[1:]:
    h1=ai*h0+hm1; k1=ai*k0+km1; conv.append((h1,k1)); hm1,km1,h0,k0=h0,k0,h1,k1
print("convergent denominators (zero-based index 21..23):",[conv[i][1] for i in (21,22,23)])
def rho(p):
    K=int(ceil(p*x)); return mpf(K)/p-x,K
print("\nrho(p)=ceil(p log2 3)/p - log2 3 at the crossing denominators:")
for name,p in (("6,586,818,670",6586818670),("72,057,431,991",72057431991),("137,528,045,312",137528045312)):
    r,K=rho(p); print("  rho(%s) = %s  (K=%d)"%(name,mp.nstr(r,14),K))
print("\nminimal admissible p for verified bound N:")
for name,N in (("2^40",2**40),("2^68",2**68),("2^70",2**70),("2^71",2**71),("2^72",2**72),("2^73",2**73)):
    K,p=simplest(x,x+c(N)); print("  N=%s: p_min = %d  (K=%d)   c_N = %s"%(name,p,K,mp.nstr(c(N),10)))
print("\nlower bounds on the number of ones r >= alpha*p, alpha = log2(4/(3+1/N)):")
for name,N,p in (("2^68, p=72,057,431,991",2**68,72057431991),("2^72, p=137,528,045,312",2**72,137528045312)):
    al=log(mpf(4)/(3+mpf(1)/N))/log(2); v=al*p
    print("  %s: alpha*p = %s -> r >= %d"%(name,mp.nstr(v,28),int(ceil(v))))
