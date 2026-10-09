# Task 13 - Overall scores

Phases completed: 9 / 9

**WARNING:** synthetic fallback data used for: exercises, phase1, phase2, phase3, phase4, phase5, phase6, phase7, phase8

## Phase 1 - Data splitting

| Metric | Score |
|---|---|
| RMSE - naive random split | 0.9146 |
| RMSE - temporal split | 0.9410 |
| RMSE - leave-one-out | 0.9162 |
| RMSE - per-user holdout | 0.9074 |
| Leakage in random split (share of test rows older than train) | 0.9787 |
| Train rows (temporal) | 31,805 |
| Test rows (temporal) | 7,931 |

## Phase 2 - RMSE & MAE

| Metric | Score |
|---|---|
| RMSE - matrix factorization | 0.9410 |
| MAE - matrix factorization | 0.7542 |
| RMSE - bias-only baseline | 0.9452 |
| RMSE - global mean baseline | 1.0664 |

## Phase 3 - Precision/Recall/F1@K

| Metric | Score |
|---|---|
| P@5 | 0.0174 |
| R@5 | 0.0111 |
| F1@5 | 0.0116 |
| P@10 | 0.0160 |
| R@10 | 0.0237 |
| F1@10 | 0.0160 |
| P@20 | 0.0135 |
| R@20 | 0.0392 |
| F1@20 | 0.0174 |

## Phase 4 - MAP & NDCG

| Metric | Score |
|---|---|
| MAP@10 | 0.0099 |
| NDCG@10 (graded) | 0.0230 |
| NDCG@10 (binary) | 0.0239 |
| Hand-worked AP@10 (one user) | 0.0700 |
| Hand-worked NDCG@10 (one user) | 0.2025 |

## Phase 5 - Coverage/Diversity/Novelty

| Metric | Score |
|---|---|
| Coverage - MF | 0.4356 |
| Coverage - popularity | 0.0322 |
| Diversity - MF | 0.8772 |
| Diversity - popularity | 0.8957 |
| Novelty - MF | 5.1086 |
| Novelty - popularity | 1.6080 |
| Serendipity - MF | 0.0154 |
| Precision@10 - MF | 0.0160 |
| Precision@10 - popularity | 0.0270 |

## Phase 6 - Cold start

| Metric | Score |
|---|---|
| New user: NDCG@10 MF full history | 0.0294 |
| New user: NDCG@10 MF with 2 ratings | 0.0164 |
| New user: NDCG@10 content with 2 ratings | 0.0095 |
| New user: NDCG@10 popularity with 2 ratings | 0.0172 |
| New user: MF NDCG drop | 0.4417 |
| New item: MF can score new movie? | no |
| New item: Recall@10 MF | 0.0000 |
| New item: Recall@10 content | 0.2996 |
| New item: Recall@10 random | 0.1667 |

## Phase 7 - Hybrid systems

| Metric | Score |
|---|---|
| Best alpha (validation) | 0.9000 |
| Test NDCG@10 - weighted hybrid | 0.0274 |
| Test NDCG@10 - MF only | 0.0230 |
| Test NDCG@10 - content only | 0.0150 |
| Test NDCG@10 - cascade | 0.0297 |
| Cold users NDCG@10 - pure MF | 0.0164 |
| Cold users NDCG@10 - switching hybrid | 0.0095 |

## Phase 8 - A/B test design

| Metric | Score |
|---|---|
| Design document written | yes |
| Assumed baseline CTR | 0.0500 |
| Users/arm for 5% relative lift | 122,121 |
| Users/arm for 10% relative lift | 31,231 |
| Guardrail metrics defined | 4 |
| Test chosen | two-proportion Z-test (primary); Welch t-test (guardrail) |

## Exercises 1-5

| Metric | Score |
|---|---|
| Ex1 P@10 popularity | 0.0270 |
| Ex1 P@10 MF | 0.0160 |
| Ex1 NDCG@10 popularity | 0.0374 |
| Ex1 NDCG@10 MF | 0.0230 |
| Ex2 MRR@10 MF | 0.0575 |
| Ex2 MRR@10 popularity | 0.0586 |
| Ex3 NDCG@10 tiered hybrid | 0.0168 |
| Ex3 NDCG@10 MF only | 0.0198 |
| Ex4 chosen lambda | 0.5000 |
| Ex4 P@10 accuracy-only | 0.0160 |
| Ex4 P@10 diversified | 0.0160 |
| Ex4 diversity accuracy-only | 0.8772 |
| Ex4 diversity diversified | 0.9634 |
| Ex5 NDCG@10 temporal | 0.0230 |
| Ex5 NDCG@10 leave-one-out | 0.0071 |
| Ex5 NDCG@10 per-user holdout | 0.0186 |
| Ex5 NDCG@10 naive random | 0.0214 |
| Ex5 most optimistic split | Temporal (realistic) |

