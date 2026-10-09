# -Evaluation-Metrics-Cold-Start-Hybrid-Systems
A complete end-to-end evaluation, benchmarking, and hybridization framework for recommender systems using MovieLens data (`ml-latest-small` with synthetic fallback)[cite: 1, 2]. 

This project explores why naive offline metrics fail in production, implements rigorous temporal splitting, benchmarks predictive vs. ranking metrics, diagnoses cold-start failures, builds hybrid recommenders, and details a full online A/B testing design[cite: 1, 2, 4, 6, 7, 8].

---

## Project Overview

Recommender system performance cannot be judged by accuracy or RMSE alone[cite: 2, 5]. A model can achieve low rating error while serving poor, repetitive, or unranked recommendations[cite: 2, 5]. 

This repository implements an 8-phase experimental pipeline:
1. **Phase 1: Data Splitting Strategies** — Temporal, Leave-One-Out, and Per-User holdouts to eliminate future data leakage.
2. **Phase 2: Predictive Metrics (RMSE & MAE)** — Analyzing point-wise rating error and its limitations[cite: 2].
3. **Phase 3: Top-$K$ Accuracy (Precision@$K$, Recall@$K$, F1@$K$)** — Threshold-based evaluation and the order-blindness flaw[cite: 3].
4. **Phase 4: Position-Aware Ranking (MAP@$K$ & NDCG@$K$)** — Rank-weighted and graded relevance metrics[cite: 4].
5. **Phase 5: Beyond-Accuracy Metrics** — Catalog Coverage, Intra-List Diversity, Novelty, and Serendipity[cite: 5].
6. **Phase 6: The Cold-Start Problem** — Empirical failure reproduction for new users, new items, and cold-start mitigations[cite: 6].
7. **Phase 7: Hybrid Recommender Systems** — Weighted blending, threshold switching, and cascade re-ranking[cite: 7].
8. **Phase 8: Online Evaluation (A/B Testing)** — Experiment design, sample sizing, novelty effect mitigation, and guardrails[cite: 8].

---

## Summary Benchmark Results

All evaluations were benchmarked across test users on a leak-free temporal split ($N = 586$ active test users)[cite: 2, 3]:

| Model / Strategy | Precision@10 | NDCG@10 (Graded) | MAP@10 | Catalog Coverage | Intra-List Diversity | Novelty |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Popularity Baseline**[cite: 5, 7] | **0.0270**[cite: 5, 7] | **0.0374**[cite: 5, 7] | 0.0110[cite: 7] | 3.2%[cite: 5, 7] | **0.896**[cite: 5] | 1.608[cite: 5] |
| **Content-Based ($\alpha = 0.0$)**[cite: 5, 7] | 0.0118[cite: 5, 7] | 0.0150[cite: 5, 7] | 0.0056[cite: 7] | **88.0%**[cite: 5, 7] | 0.202[cite: 5] | **6.562**[cite: 5] |
| **Matrix Factorization ($\alpha = 1.0$)**[cite: 5, 7] | 0.0160[cite: 5, 7] | 0.0230[cite: 5, 7] | 0.0099[cite: 4, 7] | 43.6%[cite: 5, 7] | 0.877[cite: 5] | 5.109[cite: 5] |
| **Weighted Hybrid ($\alpha = 0.9$)**[cite: 7] | **0.0174**[cite: 7] | **0.0274**[cite: 7] | **0.0134**[cite: 7] | 51.7%[cite: 7] | — | — |
| **Cascade Hybrid (200 $\to$ Top 10)**[cite: 7] | — | **0.0297**[cite: 7] | — | — | — | — |

---

##  Detailed Phase Breakdown

### Phase 1: Splitting Data for Recommender Evaluation
* **Future Leakage Problem:** Random row splitting leaks future data into the training set (~$97.9\%$ of test rows predate training events for the same user), creating an artificially optimistic evaluation.
* **The Temporal Split:** Sorting interactions chronologically per user (earliest 80% to train, latest 20% to test) produces **$0.0\%$ future leakage**[cite: 1].
* **RMSE Gap:** Model RMSE rises from **$0.9146$** (naive random split) to **$0.9410$** (temporal split)[cite: 1]. The temporal split evaluates real-world forward extrapolation[cite: 1].
* **Other Splits:** Leave-One-Out (most recent item per user to test) and Per-User Holdout[cite: 1].

### Phase 2: Predictive Metrics — RMSE & MAE
* **Point-wise Evaluation:** Benchmarks Global Mean ($1.0664$ RMSE) vs. Bias-only baseline ($0.9452$ RMSE) vs. SVD Matrix Factorization ($0.9409$ RMSE)[cite: 2].
* **Error Distribution:** $\sim 50\%$ of squared error comes from low-rated movies ($\le 2.5$), which models never recommend anyway[cite: 2].
* **Limitation:** RMSE improvements do not translate into Top-$K$ ranking improvements; the Bias-only model yielded a higher NDCG@10 than full MF despite a worse RMSE[cite: 2].

### Phase 3: Precision@K, Recall@K & F1@K
* Defines *relevance* as held-out test items rated $\ge 4.0$[cite: 3].
* Demonstrates the trade-off as list length $K$ scales:
  * **$K=5$:** Precision: $0.0174$ | Recall: $0.0111$ | F1: $0.0116$[cite: 3]
  * **$K=10$:** Precision: $0.0160$ | Recall: $0.0237$ | F1: $0.0160$[cite: 3]
  * **$K=20$:** Precision: $0.0135$ | Recall: $0.0392$ | F1: $0.0174$[cite: 3]
* **Order-Blindness:** A reversed list with hits at the bottom produces the exact same Precision@10 and Recall@10 as a list with hits at the top[cite: 3].

### Phase 4: Ranking Metrics — MAP & NDCG
* **Average Precision (AP@K):** Evaluates rank position by rewarding relevant items placed earlier ($\frac{1}{\min(K, \vert{}rel\vert{})} \sum P@n \cdot rel(n)$)[cite: 4].
* **Normalized Discounted Cumulative Gain (NDCG@K):**
  $$\text{DCG@}K = \sum_{i=1}^K \frac{2^{rel_i} - 1}{\log_2(i + 1)}, \quad \text{NDCG@}K = \frac{\text{DCG@}K}{\text{IDCG@}K}$$
  Supports graded star relevance (giving higher weight to 5★ vs 4★ movies) with a logarithmic position discount[cite: 4].

### Phase 5: Beyond Accuracy — Coverage, Diversity, Novelty & Serendipity
* **The Popularity Trap:** The Popularity baseline achieves the highest Precision@10 ($0.0270$) but covers only **3.2%** of the catalog (showing only 58 distinct movies to all users), leading to low novelty ($1.608$) and filter bubbles[cite: 5].
* **Content vs. Collaborative:** Content-based filtering achieves the highest Catalog Coverage (**88.0%**) and Novelty (**6.562**)[cite: 5], while Matrix Factorization balances coverage ($43.6\%$) and high intra-list diversity ($0.877$)[cite: 5].

### Phase 6: The Cold-Start Problem
* **New-User Cold Start:** Restricting users to only 2 historical ratings drops Matrix Factorization NDCG@10 by **$44\%$** ($0.0294 \to 0.0164$)[cite: 6], with near-zero recommendation overlap (Jaccard $\le 0.05$) across interaction subsets[cite: 6].
* **New-Item Cold Start:** Unseen items have no latent factors in collaborative filtering, yielding NaN scores (0% Recall@10)[cite: 6]. Content-based filtering scores new items immediately via metadata vectors (achieving **$30.0\%$ Recall@10** and **$50.9\%$ HitRate@10**)[cite: 6].
* **Mitigations Documented:** User onboarding questionnaires, item exploration bandits, and popularity fallback[cite: 6].

### Phase 7: Hybrid Recommender Systems
* **Weighted Hybrid:** Blends rank-normalized scores ($\alpha \cdot \text{CF} + (1 - \alpha) \cdot \text{Content}$)[cite: 7]. Tuning $\alpha$ on a holdout validation set identifies $\alpha = 0.9$ as optimal, boosting test NDCG@10 to **$0.0274$** (outperforming both individual models)[cite: 7].
* **Switching Hybrid:** Dynamically routes cold users ($< N$ interactions) to content-based picks while serving collaborative filtering to mature users[cite: 7].
* **Cascade Hybrid:** Two-stage retrieval using fast content-based candidate generation ($200$ items) followed by Matrix Factorization re-ranking, achieving **$0.0297$ NDCG@10**[cite: 7].

### Phase 8: Online Evaluation (A/B Testing Design)
* **Design Specification:** Control (Matrix Factorization) vs. Treatment (Weighted Hybrid), randomized 50/50 at the **User level**[cite: 8].
* **Hypothesis & Test Choice:** Two-proportion $Z$-test for primary CTR lift; Welch's $t$-test for session duration guardrails[cite: 8].
* **Sample Size Planning:** Requires $\sim 122,121$ users per arm to detect a 5% relative lift at $\alpha = 0.05, 1 - \beta = 0.80$[cite: 8].
* **Novelty Effect Mitigation:** Running experiments for $\ge 2\text{--}4$ weeks to allow transient curiosity spikes to decay to steady-state performance[cite: 8].

---

## 🛠 Repository Structure

```bash
├── 01_data_splitting.ipynb      # Leakage analysis & splitting strategies[cite: 1]
├── 02_rmse_mae.ipynb            # Predictive error metrics & limitations[cite: 2]
├── 03_precision_recall_f1.ipynb # Top-K threshold metrics & order-blindness[cite: 3]
├── 04_map_ndcg.ipynb            # Position-aware ranking metrics (MAP & NDCG)[cite: 4]
├── 05_beyond_accuracy.ipynb     # Coverage, diversity, novelty & serendipity[cite: 5]
├── 06_cold_start.ipynb          # Cold-start diagnosis & content-based mitigation[cite: 6]
├── 07_hybrid_systems.ipynb      # Weighted, switching & cascade hybrids[cite: 7]
├── 08_ab_testing.ipynb          # Online experiment design & power calculations[cite: 8]
├── recsys_utils.py              # Helper functions & model implementations[cite: 1, 2]
└── results/                     # Serialized JSON outputs for each phase[cite: 1, 2, 3, 4, 5, 6, 7, 8]
