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
        fprintf(outc, "\n");
    }
}

static void dfs(int last, double need, int depth, int *path,
                long long *nodes, long long *cands) {
    (*nodes)++;
    if (need < -PRUNE) return;
    if (fabs(need) <= RECORD) {
        (*cands)++;
        put_cand(depth, path);
        return;
    }
    double R = need;
    int Mm = mmax_for(last, R);
    if (Mm > MAXM) Mm = MAXM;
    for (int t = 1; t <= 2; t++) {
        int nxt = last + t;
        if (nxt > Mm) continue;
        double maxadd = H[Mm] - H[nxt - 1];
        if (maxadd + PRUNE < R) continue;
        path[depth] = nxt;
        dfs(nxt, need - 1.0 / nxt, depth + 1, path, nodes, cands);
    }
}

/* Count nodes at depths 1..plen (root depth 1) of the unrestricted tree.
   Children at depth plen+1 are task roots and are counted by dfs(). */
static void preamble_dfs(int last, double need, int depth, int plen,
                         int *path, long long *pnodes, long long *pcands) {
    (*pnodes)++;
    if (need < -PRUNE) return;
    if (fabs(need) <= RECORD) { (*pcands)++; return; }
    if (depth >= plen) return;
    double R = need;
    int Mm = mmax_for(last, R);
    if (Mm > MAXM) Mm = MAXM;
    for (int t = 1; t <= 2; t++) {
        int nxt = last + t;
        if (nxt > Mm) continue;
        double maxadd = H[Mm] - H[nxt - 1];
        if (maxadd + PRUNE < R) continue;
        path[depth] = nxt;
        preamble_dfs(nxt, need - 1.0 / nxt, depth + 1, plen, path, pnodes, pcands);
    }
}

/* Follow PATTERN from root a.  Returns depth of the task node (>0) if the
   pattern path survives all pruning; 0 if it is pruned or terminates early.
   The need/path arrays describe the reached node. */
static int follow_pattern(int a, const char *pat, int plen,
                          int *path, int *last_out, double *need_out) {
    int last = a, depth = 1;
    double need = TARGET - 1.0 / a;
    path[0] = a;
    if (need < -PRUNE || fabs(need) <= RECORD) return 0;
    for (int i = 0; i < plen; i++) {
        int Mm = mmax_for(last, need);
        if (Mm > MAXM) Mm = MAXM;
        int t = pat[i] - '0';
        if (t != 1 && t != 2) return 0;
        int nxt = last + t;
        if (nxt > Mm) return 0;
        double maxadd = H[Mm] - H[nxt - 1];
        if (maxadd + PRUNE < need) return 0;
        path[depth++] = nxt;
        last = nxt;
        need -= 1.0 / nxt;
        if (i + 1 < plen && (need < -PRUNE || fabs(need) <= RECORD)) return 0;
    }
    *last_out = last;
    *need_out = need;
    return depth;
}

int main(int argc, char **argv) {
    int A = argc > 1 ? atoi(argv[1]) : 15;
    if (A > 79) {
        fprintf(stderr, "A=%d exceeds the safe table range A<=79 (MAXM=590; TARGET=1)\n", A);
        return 1;
    }
    outc = fopen(argc > 2 ? argv[2] : "results/candidates.txt", "w");
    if (!outc) { perror("out"); return 1; }
    TARGET = 1.0;
    if (argc > 3) {
        double p, q;
        if (strchr(argv[3], '/')) {
            if (sscanf(argv[3], "%lf/%lf", &p, &q) != 2 || q == 0) {
                fprintf(stderr, "bad TARGET (expected p/q or number)\n");
                return 1;
            }
            TARGET = p / q;
        } else {
            TARGET = atof(argv[3]);
        }
    }
    int startA = argc > 4 ? atoi(argv[4]) : 2;
    if (startA < 2) startA = 2;
    const char *pat = argc > 5 ? argv[5] : NULL;
    int plen = pat ? (int)strlen(pat) : 0;
    MAXM = (int)(10.0 * A) + 10;
    if (MAXM > 590) MAXM = 590;
    H[0] = 0.0;
    for (int i = 1; i <= MAXM; i++) H[i] = H[i - 1] + 1.0 / i;
    for (int last = 1; last <= MAXM; last++) {
        V[last][0] = 0.0;
        int k = (MAXM - last) / 2;
        for (int j = 1; j <= k; j++)
            V[last][j] = V[last][j - 1] + 1.0 / (last + 2 * j);
    }
    for (int a = startA; a <= A; a++) {
        if (pat) {
            int path[600];
            memset(path, 0, sizeof(path));
            long long pnodes = 0, pcands = 0;
            preamble_dfs(a, TARGET - 1.0 / a, 1, plen, path, &pnodes, &pcands);
            if (pcands > 0) {
                fprintf(stderr, "PATTERN mode error: a=%d has %lld candidate(s) ending at depth <= pattern length %d; split mode cannot represent preamble candidates; use unrestricted mode\n", a, pcands, plen);
                return 1;
            }
            int last = a; double need = 0.0;
            int depth = follow_pattern(a, pat, plen, path, &last, &need);
            long long nodes = 0, cands = 0;
            if (depth > 0)
                dfs(last, need, depth, path, &nodes, &cands);
            printf("PATTERN %s a=%d preamble=%lld nodes=%lld cands=%lld\n",
                   pat, a, pnodes, nodes, cands);
            fflush(stdout);
            continue;
        }
        long long nodes = 1, cands = 0;   /* root node [a] */
        int path[600];
        memset(path, 0, sizeof(path));
        path[0] = a;
        double need0 = TARGET - 1.0 / a;
        if (need0 < -PRUNE) {
            printf("a=%d nodes=%lld cands=%lld\n", a, nodes, cands);
            fflush(stdout);
            continue;
        }
        if (fabs(need0) <= RECORD) {
            cands++;
            fprintf(outc, "CAND %d\n", a);
            printf("a=%d nodes=%lld cands=%lld\n", a, nodes, cands);
            fflush(stdout);
            continue;
        }
        int Mm = mmax_for(a, need0);
        if (Mm > MAXM) Mm = MAXM;
        int nxts[2], nt = 0;
        for (int t = 1; t <= 2; t++) {
            int nxt = a + t;
            if (nxt > Mm) continue;
            double maxadd = H[Mm] - H[nxt - 1];
            if (maxadd + PRUNE < need0) continue;
            nxts[nt++] = nxt;
        }
        long long task_nodes[2] = {0, 0}, task_cands[2] = {0, 0};
#ifdef _OPENMP
#pragma omp parallel for schedule(dynamic, 1) num_threads(2)
#endif
        for (int idx = 0; idx < nt; idx++) {
            int nxt = nxts[idx];
            int lpath[600];
            memset(lpath, 0, sizeof(lpath));
            lpath[0] = a;
            lpath[1] = nxt;
            dfs(nxt, need0 - 1.0 / nxt, 2, lpath,
                &task_nodes[idx], &task_cands[idx]);
        }
        for (int idx = 0; idx < nt; idx++) {
            nodes += task_nodes[idx];
            cands += task_cands[idx];
        }
        printf("a=%d nodes=%lld cands=%lld\n", a, nodes, cands);
        fflush(stdout);
    }
    fclose(outc);
    return 0;
}
