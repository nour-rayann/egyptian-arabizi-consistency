"""Draw figures/results_by_condition.png: Qwen3-4B mean intent and action on the 85 in-scope requests,
for the four written forms and the Arabic-script rewrite of the Arabizi requests.

Usage: python scripts/plot_results.py      Needs: pip install pandas matplotlib
"""
from pathlib import Path
import sys
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1]

r = pd.read_csv(ROOT / "data" / "results_400.csv")
q = pd.read_csv(ROOT / "data" / "q1_script_test_results.csv")
r, q = r[r.scope == "in_scope"], q[q.scope == "in_scope"]

order = ["English", "Egyptian Arabic", "Egyptian Arabic + English", "Arabizi + English"]
labels = ["English", "Egyptian\nArabic", "Egyptian Arabic\n+ English", "Arabizi\n+ English", "Same Arabizi,\nArabic script"]
means = [r[r.condition == c][["intent_score", "action_score"]].mean() for c in order]
means.append(q[["intent_score", "action_score"]].mean())

plt.rcParams.update({"font.size": 12, "axes.spines.top": False, "axes.spines.right": False})
fig, ax = plt.subplots(figsize=(11, 5.6))
w = 0.36
for i, m in enumerate(means):
    for j, (col, colour) in enumerate([("intent_score", "#2b7bd6"), ("action_score", "#ec6b3b")]):
        x = i + (j - 0.5) * w
        ax.bar(x, m[col], w, color=colour, label=["Intent", "Action"][j] if i == 0 else None)
        ax.text(x, m[col] + 0.04, f"{m[col]:.2f}", ha="center", va="bottom", fontsize=12, color="#333")
ax.axvline(3.5, color="#bbb", ls="--", lw=1)
ax.set_xticks(range(len(labels)), labels)
ax.set_ylim(0, 2.15)
ax.set_yticks([i / 4 for i in range(9)])
ax.set_ylabel("Mean score (0 to 2)")
ax.set_title("Qwen3-4B on 85 in-scope support requests, by written form", loc="left", pad=14)
ax.legend(frameon=False, ncol=2, loc="lower right", bbox_to_anchor=(1, 1.0))
fig.tight_layout()
out = ROOT / "figures" / "results_by_condition.png"
fig.savefig(out, dpi=160)
print(f"Saved {out.relative_to(ROOT)}")
