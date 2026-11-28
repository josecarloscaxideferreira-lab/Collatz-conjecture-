"""Exact identities and elementary facts about cycle words, tested by computation.
F(w)=sum 3^(p-i) 2^(s_{i-1}), D=2^K-3^p; a word w is a cycle word iff D>0 and D | F(w)."""
import random, itertools
def v2(x): return (x&-x).bit_length()-1
def F(w):
    acc=0;s=0
    for a in w: acc=acc*3+2**s; s+=a
    return acc
def D(w): return 2**sum(w)-3**len(w)
random.seed(1)
# A. minimum-gap: if all a_i >= 2 then F(w) <= D(w)
bad=0;tot=0
for p in range(1,9):
    for w in itertools.product(range(2,6),repeat=min(p,6)):
        tot+=1; bad+=(F(w)>D(w))
for _ in range(50000):
    w=[random.randint(2,9) for _ in range(random.randint(1,25))]; tot+=1; bad+=(F(w)>D(w))
print("A. min-gap (all a_i>=2 => F<=D): violations %d of %d"%(bad,tot))
# B. one-run step: for w=(1,u), u_i>=2:  F-D <= 2*3^(p-1)  and  D > 2*3^(p-1) for p>=5
viol=0;cnt=0
for p in range(2,10):
    for u in itertools.product(range(2,6),repeat=p-1):
        w=(1,)+u; cnt+=1; viol+=(F(w)-D(w)>2*3**(p-1))
print("B. one-1 words, F-D <= 2*3^(p-1): violations %d of %d ; D>2*3^(p-1) for p=5..12: %s"%(viol,cnt,all(2**(2*p-1)-3**p>2*3**(p-1) for p in range(5,13))))
# C. hard chain: n=8k+7 has exactly v2(k+1)+2 consecutive a=1 steps; self-similarity 12k+11=8k'+7, k'=(3k+1)/2 for k odd
def hardlen(n):
    h=0
    while n%4==3: n=(3*n+1)//2; h+=1
    return h
print("C. hard-chain length formula failures:",sum(1 for k in range(0,300000) if hardlen(8*k+7)!=v2(k+1)+2),"of 300000 ;",
      "self-similarity failures:",sum(1 for k in range(1,300000,2) if 12*k+11!=8*((3*k+1)//2)+7))
# D. residue characterisation and the concatenation formula
def realizes(n,w):
    for a in w:
        if n%2==0: return False
        x=3*n+1
        if v2(x)!=a: return False
        n=x>>a
    return True
def r_of(w):
    p=len(w);K=sum(w);M=2**(K+1); return ((2**K-F(w))*pow(3,-p,M))%M
def m0(w): return (3**len(w)*r_of(w)+F(w))//2**sum(w)
bad=0
for _ in range(20000):
    w=[random.randint(1,6) for _ in range(random.randint(1,8))]; r=r_of(w)
    if r%2==0 or not realizes(r,w): bad+=1
print("D1. unique residue r(w) mod 2^(K+1) is odd and realises w step by step: failures %d of 20000"%bad)
bad=0
for _ in range(5000):
    w=[random.randint(1,5) for _ in range(random.randint(1,6))]; r=r_of(w); M=2**(sum(w)+1)
    for n in range(1,2000,2):
        if realizes(n,w)!=((n-r)%M==0): bad+=1
print("D2. odd n<2000 realises w exactly when n = r(w) mod 2^(K+1): mismatches",bad)
bad=0
for _ in range(20000):
    u=[random.randint(1,5) for _ in range(random.randint(1,6))]; v=[random.randint(1,5) for _ in range(random.randint(1,6))]
    pu,Ku=len(u),sum(u); M=2**(Ku+sum(v)+1)
    lhs=r_of(u+v)%M; rhs=(r_of(u)+pow(3,-pu,M)*2**Ku*(r_of(v)-m0(u)))%M
    bad+=(lhs!=rhs)
print("D3. corrected concatenation formula r(uv)=r(u)+3^(-p(u))2^(K(u))(r(v)-m0(u)) mod 2^(K(u)+K(v)+1): failures %d of 20000"%bad)
u=[1,1];v=[2,2]
print("    example u=(1,1), v=(2,2): r(u)=%d r(v)=%d r(uv)=%d m0(u)=%d"%(r_of(u),r_of(v),r_of(u+v),m0(u)))
def A(u): return 3**len(u)-2**sum(u)-F(u)
bad=0
for _ in range(5000):
    w=[random.randint(1,6) for _ in range(random.randint(1,8))]
    if A(w)>0 or (A(w)==0)!=all(a==1 for a in w): bad+=1
print("D4. sign lemma A(u)=3^|u|-2^K-F(u) <= 0 with equality iff all ones: failures %d of 5000"%bad)
# E. rotation: D | F(w) is invariant under rotation
bad=0
for _ in range(5000):
    w=[random.randint(1,4) for _ in range(random.randint(2,9))]
    d=D(w)
    if d<=0: continue
    base=(F(w)%d==0)
    for j in range(1,len(w)):
        if (F(w[j:]+w[:j])%d==0)!=base: bad+=1
print("E. rotation invariance of 'D divides F': failures",bad)
