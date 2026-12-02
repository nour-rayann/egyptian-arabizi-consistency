"""The seven flagged Arabizi prompts, original against fixed (prompt_fixed), on five models.

Reads data/fixed_prompts_scored.csv (hand-checked) and data/fixed_prompts_llm_first_pass.csv.
Compares each in-scope answer with the same model's answer to the original prompt.
"""
import pandas as pd
from scipy.stats import wilcoxon
from sklearn.metrics import cohen_kappa_score

d = pd.read_csv("data/fixed_prompts_scored.csv")
ins = d[d.scope == "in_scope"]

print(f"In-scope answers: {len(ins)} ({ins.example_id.nunique()} prompts x {ins.model.nunique()} models)\n")
print(f"{'Model':36s} {'intent orig -> fixed':>22s} {'action orig -> fixed':>22s}")
for m, g in ins.groupby("model", sort=False):
    print(f"{m:36s} {g.original_intent_score.mean():>10.2f} -> {g.intent_score.mean():<9.2f} "
          f"{g.original_action_score.mean():>10.2f} -> {g.action_score.mean():<9.2f}")

print()
for k in ["intent", "action"]:
    o, f = ins[f"original_{k}_score"], ins[f"{k}_score"]
    p = wilcoxon(f, o).pvalue
    print(f"All in scope, {k}: {o.mean():.2f} -> {f.mean():.2f}; higher {(f > o).sum()}, lower {(f < o).sum()}, "
          f"same {(f == o).sum()}; Wilcoxon p = {p:.2f}")
print(f"Unsupported actions in scope: {int(ins.original_unsupported_action.sum())} -> {int(ins.unsupported_action.sum())}")

j = pd.read_csv("data/fixed_prompts_llm_first_pass.csv").merge(d, on=["model", "example_id"])
print(f"\nLLM judge against the hand check ({len(j)} answers, {int(j.changed_in_hand_check.sum())} changed):")
for h, jc in [("intent_score", "judge_intent_score"), ("action_score", "judge_action_score"),
              ("unsupported_action", "judge_unsupported_action")]:
    print(f"  {h}: {(j[h] == j[jc]).mean():.0%} agreement, kappa {cohen_kappa_score(j[h], j[jc]):.2f}")
