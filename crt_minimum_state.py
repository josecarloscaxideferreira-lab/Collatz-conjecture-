"""CRT enumeration for a hypothetical 'extremal-case' minimum state m (valuations in {1,2}, 2^68 <= m <= U, m = 7 mod 12):
r = v2(m+1)-1 initial ones, t = v3(m-1) final twos; m = -1 mod 2^(r+1), m = 1 mod 3^t.  (Context: the extremal case p=72,057,431,991 is
already excluded by Hercher + Barina; this reproduces a circulating computation.)"""
def v2(x): return (x&-x).bit_length()-1
def v3(x):
    k=0
    while x%3==0: x//=3;k+=1
    return k
def val(n): return v2(3*n+1)
U=4358487209795430953242; Lo=2**68
pairs=0;big=0;cands=[]
for r in range(1,71):
    for t in range(1,45):
        pairs+=1; M=2**(r+1)*3**t
        if M>U-Lo:
            big+=1; a=2**(r+1); b=3**t
            m=((-1)*b*pow(b,-1,a)+1*a*pow(a,-1,b))%M
            while m<Lo: m+=M
            if m<=U: cands.append((r,t,m,v2(m+1)-1==r and v3(m-1)==t and m%12==7))
print("pairs (r,t): %d ; with M > U-2^68: %d ; in-interval CRT candidates: %d ; with exact run lengths and m=7 mod 12: %d"%(pairs,big,len(cands),sum(1 for c in cands if c[3])))
fails=[]
for r,t,m,ok in cands:
    if not ok: continue
    n=m
    for i in range(1,200):
        a=val(n)
        if a not in (1,2): fails.append((r,t,i,a)); break
        n=((3*n+1)>>a)
print("every one leaves the all-1-or-2 pattern; (r,t,step of first deviation,valuation):")
print(fails)
n=2**71-1; vs=[]
for i in range(75):
    a=val(n); vs.append(a); n=(3*n+1)>>a
print("valuations of 2^71-1:",vs)
