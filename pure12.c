/* Exhaustive test of all valuation words with entries in {1,2}: is D = 2^K - 3^p > 1 a divisor of F(w)?  (trivial cycle excluded)
   usage: ./pure12 PMAX     (all lengths p <= PMAX, all K with D > 0)        F(w)=sum 3^(p-i) 2^(s_{i-1})  */
#include <stdio.h>
#include <stdlib.h>
typedef unsigned long long u64;
int main(int argc,char**argv){
  int PMAX = argc>1 ? atoi(argv[1]) : 24;
  long long totalwords=0, cand=0;
  for(int p=1;p<=PMAX;p++){
    u64 pow3=1; for(int i=0;i<p;i++) pow3*=3;
    u64 lim=1ULL<<p; long long found=0;
    for(u64 mask=0; mask<lim; mask++){            /* bit i set => a_{i+1}=2 else 1 */
      u64 acc=0; int s=0;
      for(int i=0;i<p;i++){ acc=acc*3+(1ULL<<s); s+= ((mask>>i)&1)?2:1; }
      u64 K=s; if(K>=63) continue;
      u64 pow2=1ULL<<K; if(pow2<=pow3) continue;   /* need D>0 */
      u64 Dv=pow2-pow3; if(Dv<=1) continue;
      totalwords++;
      if(acc%Dv==0){ if(mask==lim-1) continue;     /* exclude the all-2 word (trivial cycle) */
        found++; cand++; if(found<=3) printf("  CANDIDATE p=%d K=%llu D=%llu mask=%llx n1=%llu\n",p,K,Dv,mask,acc/Dv); }
    }
    if(found) printf("p=%d: %lld nontrivial candidates\n",p,found);
  }
  printf("pure {1,2} words with D>1 checked (p<=%d): %lld ; nontrivial formal candidates (D | F): %lld\n",PMAX,totalwords,cand);
  return 0;
}
