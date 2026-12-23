/* epsilon(C2)込み Nf=6 電荷割当完全列挙 (MINIMAL_SOLUTION.md 事前登録ドラフト).
 *
 * 条件・場の内容は GS_BUDGET_ENUMERATION 主解析と同一:
 *   sum(u-q)=hu, sum(d-l)=hu+hd, sum(u-e)=hu,
 *   sum(q^2-2u^2+d^2-l^2+e^2)+hu^2-hd^2=0
 *   Nf=6世代 Q,U,D,L,E, hu,hd, 非負整数電荷<=5, セクター多重集合で数える.
 * 変更点は1つだけ: eps = sqrt(alpha2*C2/(4*pi)), C2 = 3*sum(q)+sum(l)+hu+hd
 * (arXiv:hep-ph/0501071 eq.(8)). alpha2^-1 = 24 主解析, 20/30 感度.
 * S6 = sum_{up,dn} 3*eps^{4n} + sum_{lep} eps^{4n} を全指数で厳密評価する
 * (eps は最大で約0.66 になりうるためゼロ指数近似は使わない).
 * 検算として eps=0.22 固定の超過数も数える (既存結果 154,954,582 と一致すべき).
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>

#define NF 6
#define QMAX 5
#define MAXSEC 462
#define MAXSUM 30
#define DQOFF 150
#define DQSIZE 301

static int sec_t[MAXSEC][NF];
static int sec_sum[MAXSEC], sec_sq[MAXSEC], nsec;
static int by_sum[MAXSUM + 1][MAXSEC], by_sum_n[MAXSUM + 1];

typedef struct { int sl, se, dq; uint32_t code; long long count; } Agg;
static Agg *aggs;
static int naggs;
static int range_start[MAXSUM + 1][MAXSUM + 1][DQSIZE];
static int range_end[MAXSUM + 1][MAXSUM + 1][DQSIZE];

static int cmp_agg(const void *a, const void *b) {
    const Agg *x = a, *y = b;
    if (x->sl != y->sl) return x->sl - y->sl;
    if (x->se != y->se) return x->se - y->se;
    if (x->dq != y->dq) return x->dq - y->dq;
    if (x->code != y->code) return x->code < y->code ? -1 : 1;
    return 0;
}

static void gen_sectors(int pos, int lo, int *cur) {
    if (pos == NF) {
        int s = 0, sq = 0;
        for (int i = 0; i < NF; i++) {
            sec_t[nsec][i] = cur[i];
            s += cur[i]; sq += cur[i] * cur[i];
        }
        sec_sum[nsec] = s; sec_sq[nsec] = sq; nsec++;
        return;
    }
    for (int v = lo; v <= QMAX; v++) { cur[pos] = v; gen_sectors(pos + 1, v, cur); }
}

int main(void) {
    int cur[NF];
    gen_sectors(0, 0, cur);
    if (nsec != MAXSEC) { fprintf(stderr, "nsec=%d\n", nsec); return 1; }
    for (int i = 0; i < nsec; i++) {
        int s = sec_sum[i];
        by_sum[s][by_sum_n[s]++] = i;
    }

    /* (l,e) ペア集計: key=(Sl,Se,Qe-Ql, lep指数コード) */
    Agg *pairs = malloc(sizeof(Agg) * (size_t)nsec * nsec);
    long long np = 0;
    for (int li = 0; li < nsec; li++) {
        for (int ei = 0; ei < nsec; ei++) {
            uint32_t code = 0;
            for (int i = NF - 1; i >= 0; i--)
                code = (code << 4) | (uint32_t)(sec_t[li][i] + sec_t[ei][i]);
            pairs[np].sl = sec_sum[li];
            pairs[np].se = sec_sum[ei];
            pairs[np].dq = sec_sq[ei] - sec_sq[li];
            pairs[np].code = code;
            pairs[np].count = 1;
            np++;
        }
    }
    qsort(pairs, np, sizeof(Agg), cmp_agg);
    aggs = malloc(sizeof(Agg) * (size_t)np);
    naggs = 0;
    for (long long i = 0; i < np; i++) {
        if (naggs > 0 && cmp_agg(&aggs[naggs - 1], &pairs[i]) == 0)
            aggs[naggs - 1].count += pairs[i].count;
        else
            aggs[naggs++] = pairs[i];
    }
    free(pairs);
    for (int i = 0; i <= MAXSUM; i++)
        for (int j = 0; j <= MAXSUM; j++)
            for (int k = 0; k < DQSIZE; k++)
                range_start[i][j][k] = range_end[i][j][k] = -1;
    for (int i = 0; i < naggs; i++) {
        int k = aggs[i].dq + DQOFF;
        if (range_start[aggs[i].sl][aggs[i].se][k] < 0)
            range_start[aggs[i].sl][aggs[i].se][k] = i;
        range_end[aggs[i].sl][aggs[i].se][k] = i + 1;
    }

    /* pow4[alpha_idx][C2][n] = eps^{4n}, alpha_inv = 20,24,30; C2<=130, n<=15 */
    static const int alpha_inv[3] = {20, 24, 30};
    static double pow4[3][131][16];
    static double pow4_fixed[16];
    for (int a = 0; a < 3; a++)
        for (int c2 = 0; c2 <= 130; c2++) {
            double eps2 = c2 / (4.0 * M_PI * alpha_inv[a]);
            for (int n = 0; n < 16; n++) pow4[a][c2][n] = pow(eps2, 2.0 * n);
        }
    for (int n = 0; n < 16; n++) pow4_fixed[n] = pow(0.22, 4.0 * n);

    long long total = 0, exceed[3] = {0, 0, 0}, exceed_fixed = 0;
    long long hist_total[131] = {0}, hist_exceed24[131] = {0};

#pragma omp parallel for reduction(+:total,exceed_fixed) \
    reduction(+:exceed[:3]) reduction(+:hist_total[:131]) \
    reduction(+:hist_exceed24[:131]) schedule(dynamic, 1)
    for (int hu = 0; hu <= QMAX; hu++) {
        for (int qi = 0; qi < nsec; qi++) {
            int sq_sum = sec_sum[qi];
            if (sq_sum + hu > MAXSUM) continue;
            for (int ui_ = 0; ui_ < by_sum_n[sq_sum + hu]; ui_++) {
                int ui = by_sum[sq_sum + hu][ui_];
                int qpart_qu = sec_sq[qi] - 2 * sec_sq[ui];
                int up_exp[NF];
                for (int i = 0; i < NF; i++)
                    up_exp[i] = sec_t[qi][i] + sec_t[ui][i] + hu;
                for (int di = 0; di < nsec; di++) {
                    int sd = sec_sum[di];
                    int qpart = qpart_qu + sec_sq[di];
                    for (int hd = 0; hd <= QMAX; hd++) {
                        int sl = sd - hu - hd;
                        if (sl < 0 || sl > MAXSUM) continue;
                        int need_dq = hd * hd - hu * hu - qpart;
                        int k = need_dq + DQOFF;
                        if (k < 0 || k >= DQSIZE) continue;
                        int rs = range_start[sl][sq_sum][k];
                        if (rs < 0) continue;
                        int re = range_end[sl][sq_sum][k];
                        int c2 = 3 * sq_sum + sl + hu + hd;
                        /* up+dn 寄与 (alpha別) と固定eps寄与を先に計算 */
                        double base[3] = {0, 0, 0}, base_fixed = 0;
                        for (int i = 0; i < NF; i++) {
                            int nup = up_exp[i];
                            int ndn = sec_t[qi][i] + sec_t[di][i] + hd;
                            for (int a = 0; a < 3; a++)
                                base[a] += 3.0 * (pow4[a][c2][nup] +
                                                  pow4[a][c2][ndn]);
                            base_fixed += 3.0 * (pow4_fixed[nup] +
                                                 pow4_fixed[ndn]);
                        }
                        for (int gi = rs; gi < re; gi++) {
                            long long cnt = aggs[gi].count;
                            uint32_t code = aggs[gi].code;
                            double s6[3] = {base[0], base[1], base[2]};
                            double s6f = base_fixed;
                            for (int i = 0; i < NF; i++) {
                                int nlep = (int)((code >> (4 * i)) & 0xF) + hd;
                                for (int a = 0; a < 3; a++)
                                    s6[a] += pow4[a][c2][nlep];
                                s6f += pow4_fixed[nlep];
                            }
                            total += cnt;
                            hist_total[c2] += cnt;
                            for (int a = 0; a < 3; a++)
                                if (s6[a] > 3.50) exceed[a] += cnt;
                            if (s6[1] > 3.50) hist_exceed24[c2] += cnt;
                            if (s6f > 3.50) exceed_fixed += cnt;
                        }
                    }
                }
            }
        }
    }

    printf("{\n");
    printf("  \"sector_multisets\": %d,\n", nsec);
    printf("  \"le_aggregates\": %d,\n", naggs);
    printf("  \"nf6_total\": %lld,\n", total);
    printf("  \"nf6_exceed_alpha_inv_20\": %lld,\n", exceed[0]);
    printf("  \"nf6_exceed_alpha_inv_24\": %lld,\n", exceed[1]);
    printf("  \"nf6_exceed_alpha_inv_30\": %lld,\n", exceed[2]);
    printf("  \"nf6_exceed_eps_fixed_0.22_check\": %lld,\n", exceed_fixed);
    printf("  \"hist_total_by_c2\": [");
    for (int c2 = 0; c2 <= 130; c2++)
        printf("%s%lld", c2 ? "," : "", hist_total[c2]);
    printf("],\n");
    printf("  \"hist_exceed24_by_c2\": [");
    for (int c2 = 0; c2 <= 130; c2++)
        printf("%s%lld", c2 ? "," : "", hist_exceed24[c2]);
    printf("]\n}\n");
    return 0;
}
