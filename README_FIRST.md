# Task 13 – Notebooks (one per phase) + overall scores file

## Files
| File | Purpose |
|---|---|
| `phase1_data_splitting.ipynb` | Phase 1 – temporal / leave-one-out / per-user holdout splits, RMSE vs naive split |
| `phase2_rmse_mae.ipynb` | Phase 2 – RMSE & MAE + limitation note |
| `phase3_precision_recall_f1.ipynb` | Phase 3 – Precision/Recall/F1 @ K ∈ {5,10,20}, plot |
| `phase4_map_ndcg.ipynb` | Phase 4 – hand-worked AP@10 & NDCG@10, model-wide MAP/NDCG |
| `phase5_beyond_accuracy.ipynb` | Phase 5 – coverage, diversity, novelty vs popularity baseline |
| `phase6_cold_start.ipynb` | Phase 6 – new-user / new-item cold start + mitigation table |
| `phase7_hybrid_systems.ipynb` | Phase 7 – weighted α-sweep, switching hybrid, cascade, reference table |
| `phase8_ab_testing.ipynb` | Phase 8 – A/B test design document |
| `exercises.ipynb` | Exercises 1–5 |
| **`task13_final_scores_summary.ipynb`** | **ONE file with the scores of all phases (show this to your mentor)** |
| `recsys_utils.py` | shared helpers (keep in the SAME folder) |
| `run_all.py` | optional: runs everything in order |

## How to run
1. Put MovieLens `ratings.csv` and `movies.csv` (ml-latest-small, the same data as Tasks 11–12) in this folder
   (or in `data/` or `ml-latest-small/`).  If they are missing the notebooks fall back to SYNTHETIC data and print a big warning –
   do **not** submit synthetic numbers.
2. `pip install numpy pandas scipy matplotlib jinja2 jupyter`
3. Run phase notebooks 1 → 8, then `exercises.ipynb` (each saves its scores to `results/*.json`), then
   `task13_final_scores_summary.ipynb` -> scoreboard + `results/task13_overall_scores.csv` / `.md`.
   (Or: `python run_all.py`.)

## Plugging in YOUR Task 11 / Task 12 models
`recsys_utils.py` contains stand-ins (ALS matrix factorization, genre TF-IDF content model). To use your own models, give them a
`score_matrix(users) -> array[len(users), n_items]` method (NaN = cannot score) and replace the `mf`, `cb` objects in the
`TRAIN_MODELS` cell of each notebook; all metric functions will work unchanged.
