"""L_r lemma: F(w)/2^K < L_r = 2(3/2)^r - 1 for words with at most r entries equal to 1 (others >= 2)."""
import random
from fractions import Fraction
def Fw(w):
    acc=0;s=0
    for a in w: acc=acc*3+2**s; s+=a
    return acc
def Lr(r): return 2*Fraction(3,2)**r-1
random.seed(5); viol=0; worst={}
for r in range(0,7):
    mx=Fraction(0)
    for _ in range(40000):
        p=random.randint(1,40); ones=random.randint(0,min(r,p)); pos=set(random.sample(range(p),ones))
        w=[1 if i in pos else random.choice([2,2,2,3,4,5]) for i in range(p)]
        val=Fraction(Fw(w),2**sum(w)); mx=max(mx,val)
        if val>=Lr(r): viol+=1
    worst[r]=float(mx)
print("L_r lemma on 280,000 random words: violations",viol)
print("largest F/2^K seen vs bound L_r:",{r:(round(worst[r],4),float(Lr(r))) for r in worst})
for r in (1,2,3,4):
    vals=[float(Fraction(Fw([2]*m+[1]*r),2**(2*m+r))) for m in (10,40,160)]
    print("(2^m,1^%d): F/2^K at m=10,40,160 = %s ; L_%d = %.4f"%(r,["%.5f"%v for v in vals],r,float(Lr(r))))
