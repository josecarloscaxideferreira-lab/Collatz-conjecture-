"""HEURISTIC (random model, not a theorem).  Expected number of rotation classes of words with D | F(w) at a given (p,K) is about C(K-1,p-1)/(p*D).
Restricted to cycles whose smallest element is >= M, which requires K*ln2 - p*ln3 <= p*ln(1+1/(3M)).   usage: python3 heuristic_expected_cycles.py P"""
import math, sys
from math import lgamma, exp
from mpmath import mp, mpf, log as mlog
mp.dps=60
LN2=math.log(2); LN3=math.log(3); L23=LN3/LN2
def E_M(p,M):
    K=math.ceil(p*L23-1e-9)
    while 2**K<=3**p: K+=1
    while 2**K>3**p and K>p and 2**(K-1)>3**p: K-=1
    bound=p*(mlog(1+mpf(1)/(3*M))); tot=0.0; pw3=3**p
    while True:
        gap=K*mlog(2)-p*mlog(3)
        if gap>bound: break
        D=2**K-pw3
        lt=lgamma(K)-lgamma(p)-lgamma(K-p+1)-math.log(p)-math.log(D)
        tot+=exp(lt) if lt>-700 else 0.0
        K+=1
        if K>p*3: break
    return tot
P=int(sys.argv[1]) if len(sys.argv)>1 else 200
Ms=[3,11,101,1001,10**6]
rng=[(1,26),(27,100),(101,P)]
E={M:[0.0]*(P+1) for M in Ms}
for p in range(1,P+1):
    for M in Ms: E[M][p]=E_M(p,M)
print("expected number of rotation classes with D|F, all elements >= M (random model), by range of p")
print("%-12s"%"p range"+"".join("%12s"%("M=%d"%M) for M in Ms))
for a,b in rng: print("%-12s"%("[%d,%d]"%(a,b))+"".join("%12.3e"%sum(E[M][a:b+1]) for M in Ms))
print("%-12s"%"total"+"".join("%12.3e"%sum(E[M][1:]) for M in Ms))
