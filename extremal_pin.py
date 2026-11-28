"""The 'extremal pinning' of the largest state and the exceptional configuration b=2,c=1."""
import math
def v2(x): return (x&-x).bit_length()-1
def T(n):
    x=3*n+1; return x>>v2(x)
bad1=bad2=0
for M in range(3,20001,2):
    for x in range(1,M+1,2):
        if T(x)==M:
            if v2(3*x+1)!=1 or x!=(2*M-1)//3: bad1+=1
        if v2(3*x+1)==1 and T(x)<=M and x>(2*M-1)/3+1e-9: bad2+=1
print("1. odd M<=20000: an odd predecessor x<=M of M has valuation 1 and x=(2M-1)/3: violations",bad1,
      "; upward edges with target <=M have source <=(2M-1)/3: violations",bad2)
ok=[]
for M in range(1,144*4,2):
    if v2(3*M+1)!=2 or (2*M-1)%3: continue
    u=(2*M-1)//3
    if u%2==0 or T(u)!=M or (4*M-5)%9: continue
    x=(4*M-5)//9
    if x%2==0 or T(x)!=u or v2(3*x+1)!=1: continue
    ok.append(M%144)
print("2. classes of M mod 144 for b=v2(3M+1)=2, c=v2(3x+1)=1:",sorted(set(ok)),"-> mod 72:",sorted(set(m%72 for m in ok)))
bad=0
for t in range(0,200):
    M=72*t+17;u=48*t+11;x=32*t+7
    if not (T(x)==u and T(u)==M and v2(3*M+1)==2 and v2(3*x+1)==1 and ((x%3==0)==(t%3==1)) and T(M)==(3*M+1)//4): bad+=1
print("3. M=72t+17, u=48t+11, x=32t+7, d=(3M+1)/4, and '3 divides x iff t = 1 mod 3': failures (t<200):",bad)
print("4. weighted-contraction bound s/p >= %.6f ; counting bound s/p >= 2-log2 3 = %.6f (stronger)"%(math.log(5/4)/math.log(15/8),2-math.log2(3)))
