"""Run every Task 13 notebook in order (needs: pip install jupyter nbconvert).
Usage:  python run_all.py
The final summary notebook is executed last so it can read every phase's saved scores."""
import subprocess, sys

ORDER = [
    "phase1_data_splitting.ipynb", "phase2_rmse_mae.ipynb", "phase3_precision_recall_f1.ipynb",
    "phase4_map_ndcg.ipynb", "phase5_beyond_accuracy.ipynb", "phase6_cold_start.ipynb",
    "phase7_hybrid_systems.ipynb", "phase8_ab_testing.ipynb", "exercises.ipynb",
    "task13_final_scores_summary.ipynb",
]
for nb in ORDER:
    print(f"\n=== running {nb} ===", flush=True)
    r = subprocess.run([sys.executable, "-m", "jupyter", "nbconvert", "--to", "notebook", "--execute",
                        "--inplace", "--ExecutePreprocessor.timeout=3600", nb])
    if r.returncode != 0:
        sys.exit(f"FAILED: {nb}")
print("\nAll notebooks executed. Scores: results/task13_overall_scores.csv / .md")
