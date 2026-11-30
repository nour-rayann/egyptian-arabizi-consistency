"""Scoring reliability.

1. Blind self re-score: 100 answers (25 scenarios x 4 conditions) re-scored by the author
   six days later without seeing the original scores (data/blind_rescore.csv).
2. LLM judge vs final scores: the judge's first pass on the 600 follow-up answers
   (data/followup_llm_first_pass.csv) against the hand-checked scores.
3. The same for the other models (data/more_models_llm_first_pass.csv).
4. The same for the main run and the script test (data/main_llm_first_pass.csv).
Usage: python scripts/self_agreement.py      Needs: pip install pandas scikit-learn
"""
from pathlib import Path
import sys
import pandas as pd
from sklearn.metrics import cohen_kappa_score

ROOT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1]


def agree(a, b, label, ordinal=True):
    a, b = pd.Series(a).astype(int).values, pd.Series(b).astype(int).values
    exact = (a == b).mean()
    if min(len(set(a)), len(set(b))) < 2:
        return f"  {label:34s} exact {exact:.0%} (kappa not meaningful: one score dominates)"
    k = cohen_kappa_score(a, b)
    kw = f", weighted kappa {cohen_kappa_score(a, b, weights='quadratic'):.2f}" if ordinal else ""
    return f"  {label:34s} exact {exact:.0%}, kappa {k:.2f}{kw}"


orig = pd.read_csv(ROOT / "data" / "results_400.csv").set_index("example_id")
r = pd.read_csv(ROOT / "data" / "blind_rescore.csv")
print(f"1. Blind self re-score ({len(r)} answers)")
for col, new, ordinal in [("intent_score", "rescore_intent", True), ("action_score", "rescore_action", True),
                          ("unsupported_action", "rescore_unsupported", False)]:
    print(agree(orig.loc[r.example_id, col], r[new], col, ordinal))
print("  Intent, by condition:")
for cond, g in r.groupby("condition"):
    print(agree(orig.loc[g.example_id, "intent_score"], g.rescore_intent, cond))

fu = pd.read_csv(ROOT / "data" / "followup_experiments_scored.csv")
j = pd.read_csv(ROOT / "data" / "followup_llm_first_pass.csv")
m = fu.merge(j, on=["experiment", "row_id"])
print(f"\n2. LLM judge first pass vs hand-checked scores ({len(m)} follow-up answers)")
for col, ordinal in [("intent_score", True), ("action_score", True), ("unsupported_action", False)]:
    print(agree(m["judge_" + col], m[col], col, ordinal))

mm = pd.read_csv(ROOT / "data" / "more_models_scored.csv")
jm = pd.read_csv(ROOT / "data" / "more_models_llm_first_pass.csv")
mm = mm.merge(jm, on=["model", "condition", "row_id"])
print(f"\n3. LLM judge first pass vs hand-checked scores, other models ({len(mm)} answers)")
for model, g in mm.groupby("model"):
    print(f"  {model} ({len(g)} answers, {g.changed_in_hand_check.sum()} changed in the hand check)")
    for col, ordinal in [("intent_score", True), ("action_score", True), ("unsupported_action", False)]:
        print("  " + agree(g["judge_" + col], g[col], col, ordinal))

# 4. Main run and Arabic-script test: the judge's first pass (data/main_llm_first_pass.csv)
#    against the hand-checked scores in results_400.csv and q1_script_test_results.csv.
fp = pd.read_csv(ROOT / "data" / "main_llm_first_pass.csv")
q1 = pd.read_csv(ROOT / "data" / "q1_script_test_results.csv").rename(columns={"arabizi_example_id": "example_id"})
hand = pd.concat([orig.reset_index().assign(source="results_400"), q1.assign(source="q1_script_test")])
mr = fp.merge(hand[["source", "example_id", "intent_score", "action_score", "unsupported_action", "changed_in_hand_check"]],
              on=["source", "example_id"])
print(f"\n4. LLM judge first pass vs hand-checked scores, main run and script test ({len(mr)} answers, "
      f"{mr.changed_in_hand_check.sum()} changed in the hand check)")
for col, ordinal in [("intent_score", True), ("action_score", True), ("unsupported_action", False)]:
    print(agree(mr["judge_" + col], mr[col], col, ordinal))
