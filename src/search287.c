/* Exhaustive search for Erdős Problem #287 counterexamples with smallest
   denominator <= A.
   We look for distinct integers a=n1<n2<...<nk, a>=2, gaps n_{i+1}-n_i in {1,2},
   with sum 1/n_i = 1.
   Rigorous reduction: if max element is M then sum >= B(a,M) := minimum sum
   of a gaps<=2 set from a to M.  Hence B(a,M) <= 1, bounding M.
   The DFS uses only safe (necessary) pruning with a generous epsilon; all
   near-zero leaves are printed and verified exactly by Python (verify_exact.py). */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>

static int MAXM;
static double B[600][600];
static double H[600];
static double EPS=1e-11;
static long long nodes=0, cands=0;
static int path[600];
static FILE *outc;

static double abest(int last,int M){
    if(M==last) return 1.0/last;
    int d=M-last;
    int k=d/2;
    double s=0.0;
    for(int j=0;j<=k;j++) s+=1.0/(last+2*j);
    if(d&1) s+=1.0/M;
    return s;
}

static int mmax_for(int last,double R){
    /* largest M>=last such that the minimal sum of a gap<=2 continuation
       strictly above 'last' ending at M is <= R.
       Minimal continuation uses step 2: last+2,last+4,...,last+2k.
       For odd offset M-last the minimal sum is larger than for M+1, so the
       maximum is attained at even offset. */
    double th=R+EPS;
    if(last+2>MAXM) return last;
    int kmax=(MAXM-last)/2;
    if(kmax<1) return last;
    int lo=0, hi=kmax;
    while(lo<hi){
        int mid=(lo+hi+1)>>1;
        if(B[last][last+2*mid]-1.0/last <= th) lo=mid; else hi=mid-1;
    }
    return last+2*lo;
}

static void dfs(int last,double need,int depth){
    nodes++;
    if(need < -EPS) return;
    if(fabs(need) <= 1e-9){
        cands++;
        fprintf(outc,"CAND");
        for(int i=0;i<depth;i++) fprintf(outc," %d",path[i]);
        fprintf(outc,"\n");
        return;
    }
    double R=need;
    int Mm=mmax_for(last,R);
    if(Mm>MAXM) Mm=MAXM;
    for(int t=1;t<=2;t++){
        int nxt=last+t;
        if(nxt>Mm) continue;
        double maxadd=H[Mm]-H[nxt-1];
        if(maxadd + EPS < R) continue;
        path[depth]=nxt;
        dfs(nxt, need-1.0/nxt, depth+1);
        path[depth]=0;
    }
}

int main(int argc,char**argv){
    int A = argc>1? atoi(argv[1]) : 15;
    outc = fopen(argc>2? argv[2] : "results/candidates.txt","w");
    if(!outc){perror("out");return 1;}
    MAXM = (int)(10.0*A)+10;
    if(MAXM>590) MAXM=590;
    for(int i=1;i<=MAXM;i++) H[i]=H[i-1]+1.0/i;
    for(int last=2;last<=MAXM;last++)
        for(int M=last;M<=MAXM;M++)
            B[last][M]=abest(last,M);
    for(int a=2;a<=A;a++){
        nodes=0; cands=0;
        memset(path,0,sizeof(path));
        path[0]=a;
        dfs(a, 1.0-1.0/a, 1);
        printf("a=%d nodes=%lld cands=%lld\n", a, nodes, cands);
        fflush(stdout);
    }
    fclose(outc);
    return 0;
}
