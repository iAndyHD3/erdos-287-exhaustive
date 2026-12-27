/* Exhaustive search for counterexamples to Erdős Problem #287 with smallest
   denominator a = n_1 in [startA, A].

   We look for distinct integers a=n1<n2<...<nk, a>=2, gaps n_{i+1}-n_i in {1,2},
   with sum 1/n_i = TARGET (default TARGET = 1).

   Rigorous reduction: if the largest element is M then
       sum 1/n_i >= B(a,M) := minimum sum of a gap-{1,2} set with min a, max M,
   so B(a,M) <= TARGET bounds M.  The DFS uses only safe pruning with margins:
     - PRUNE = 1e-8: a branch is cut only when its final sum is provably
       outside [TARGET-PRUNE, TARGET+PRUNE] (double rounding error is ~1e-14);
     - RECORD = 1e-9: every leaf with |sum - TARGET| <= RECORD is written as
       CAND and must be verified with exact rational arithmetic.
   Consequently every leaf with |sum - TARGET| <= 1e-9 is recorded.

   Arguments:
     search287 A out.txt [TARGET] [startA] [PATTERN]
   TARGET is "p/q" or a decimal (default "1"); startA defaults to 2.
   PATTERN (optional) is a string over {'1','2'}, e.g. "121".  It restricts
   the run to the subtree whose first |PATTERN| gaps are given by PATTERN.
   In PATTERN mode the program prints the number of nodes above the pattern
   (preamble) and the node/candidate count of that subtree, so that
       preamble + sum over all 2^L patterns of subtree nodes
   equals the node count of the unrestricted run.  This permits checkpointed
   runs of a single large a in small pieces.
   A candidate that ends at depth <= |PATTERN| would belong to no subtree;
   PATTERN mode detects such preamble candidates and aborts with an error
   instead of silently dropping them (use unrestricted mode for such runs).
   The fixed tables (MAXM=590) are safe for TARGET=1 and A<=79; larger A is
   rejected explicitly.

   Positive control:
     ./src/search287 4 /tmp/control.txt 13/12
   must write the line "CAND 2 3 4".

   Parallel: in unrestricted mode the two first-step subtrees of each a run
   with OpenMP when available (compile with -fopenmp).  Results do not depend
   on the thread count: each subtree is enumerated independently and candidate
   lines are merged under a critical section.
*/
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>

#ifdef _OPENMP
#include <omp.h>
#endif

static int MAXM;
static double V[600][600];   /* V[last][k] = sum_{j=1..k} 1/(last+2j) */
static double H[600];        /* H[n] = sum_{i=1..n} 1/i */
static const double RECORD = 1e-9;
static const double PRUNE  = 1e-8;
static double TARGET = 1.0;
static FILE *outc;

/* largest M >= last with the same parity as last such that the minimal
   continuation sum strictly above 'last' ending at M is <= R + PRUNE.
   For odd offset M-last the minimal continuation is larger than for M+1,
   so the maximum is attained at even offset. */
static int mmax_for(int last, double R) {
    double th = R + PRUNE;
    if (last + 2 > MAXM) return last;
    int kmax = (MAXM - last) / 2;
    if (kmax < 1) return last;
    int lo = 0, hi = kmax;
    while (lo < hi) {
        int mid = (lo + hi + 1) >> 1;
        if (V[last][mid] <= th) lo = mid;
        else hi = mid - 1;
    }
    return last + 2 * lo;
}

static void put_cand(int depth, const int *path) {
#ifdef _OPENMP
#pragma omp critical
#endif
    {
        fprintf(outc, "CAND");
        for (int i = 0; i < depth; i++) fprintf(outc, " %d", path[i]);
    