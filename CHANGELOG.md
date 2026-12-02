# Changelog

Version numbers follow `CITATION.cff`. Unless an entry says otherwise, the main tables did not change.

## 1.14 (2 December 2026)

The seven flagged Arabizi prompts get a fixed version, run on all five models. No main table or conclusion changed.

- **`prompt_fixed` column** in `data/benchmark_400_prompts.csv` and `data/results_400.csv`, right after `prompt`. For E080, E096, E244, E248, E264, E356 and E396 it writes the unintended Arabic-script words in Latin letters: `دي` → `dy`, `بيرفض` → `byrfod`, `بيعمل` → `by3ml`, `بمشي` → `bam4y`, `بستعملها` → `bst3mlha`, `دلwa2ty` → `dlw2ty`, `طول` → `tool`, `ميلady` → `melady`. On the other 393 rows it equals `prompt`. The original `prompt` is unchanged, so every saved answer still matches the prompt the model saw. New runs use `prompt_fixed`.
- **`data_note`** for those seven rows now reads "contains Arabic-script words (unintended); Latin-letter version in prompt_fixed".
- **`notebooks/extensions.ipynb`, section 5c:** runs the 7 fixed prompts on Qwen3-4B, Qwen3-1.7B, Qwen3-8B, ALLaM-7B and Nile-Chat-4B (35 answers) with each model's original settings, saving to Drive and resuming after a disconnect.
- **Result:** on the 25 in-scope answers, intent 0.76 with the original prompts against 0.60 with the fixed ones (higher in 3, lower in 7, p = 0.33); action 0.56 against 0.48 (p = 0.53). The stray words did not make Arabizi look easier. The new Latin spellings were misread in their own ways (`tool` as the English word, `melady` as "melody", `by3ml` as a company "3ML"). Reported in the README under "Known issues and limitations".
- **New data:** `data/fixed_prompts_scored.csv` (35 hand-checked answers, with the scores of each model's answer to the original prompt; E356 and E396 were never run on the four comparison models, so those cells are blank) and `data/fixed_prompts_llm_first_pass.csv`.
- **Hand check:** the judge's first pass was checked by hand on a score-check page, as for the other runs. It changed 9 of 35 answers (5 in a score). Agreement: intent 89% (kappa 0.82), action 97% (kappa 0.94), unsupported 100%.
- **New script:** `scripts/fixed_prompts_stats.py` reproduces these numbers.

## 1.13 (1 December 2026)

Corrections from a full check of the repository, and the hidden-state correlation recomputed with the hand-checked scores. No score, table or conclusion changed.

- **Hidden-state correlation recomputed.** The control cell of `notebooks/extensions.ipynb` was run again on Qwen3-4B with the hand-checked scores. At layer 13, the similarity between an Arabizi request and its Egyptian Arabic twin still does not track its intent score: Spearman 0.03 (p = 0.73), against 0.05 (p = 0.63) with the judge's first-pass scores. The hidden states came out identical: `data/hidden_state_control.csv` and `data/hidden_state_similarity.csv` match the earlier run exactly. This closes the item left open in 1.11 and 1.12, so every number in the repository now uses the hand-checked scores.
- **Correction note.** The README now opens with a correction, like the one from October: earlier versions said every score had been checked by hand, but the 500 main-run and script-test scores and the 14 earlier Egyptian Arabic answers were the judge's first pass until 1.11 and 1.12. The 1.11 entry described the check but did not say the earlier claim was wrong.
- **How the hand check worked is now stated.** The judge's score was shown during the hand check and the author confirmed or changed it. This is now said in the README's "Who scored", in `RUBRIC.md` and as a new limitation: the checked scores are not independent of the judge.
- **CHANGELOG 1.8:** the garbled line "the hand-check record exists only for all except Qwen3-4B" is corrected. At 1.8 the main run had no first-pass record because it had not been checked by hand at all.
- **New finding, ALLaM-7B in English:** after the 1.11 hand check, its English action is significantly below Qwen3-4B's (1.73 against 1.88, p = 0.047; it was p = 0.057 before). The README now reports it: intent is level, but its next steps were incomplete or rested on invented policies, mostly on payment, price and subscription questions.
- **README, E333 ("the brosh broke…"):** Nile-Chat was not the only model to get it fully right without a system prompt. Qwen3-8B, added in 1.10, also scored 2/2 (it read "brosh" as "brush"). The paragraph now says so.
- **Main notebook rebuilt the old benchmark.** The scenario list in `notebooks/qwen3_4b_egyptian_arabic_evaluation.ipynb` now matches `data/benchmark_400_prompts.csv` exactly:
  - the 14 Egyptian Arabic prompts rewritten in 1.2 (English words in Arabic letters);
  - difficulty `medium` for S046 and S050, as corrected in 1.2;
  - categories `Payments` (S079) and `Products` (S084).
  - Its saved summary output showed the scores from before the 1.11 hand check; it now shows the current table.
- **Category names:** an earlier, unlogged edit renamed `Payment` to `Payments` (S079) and `Product` to `Products` (S084) in the data, so every category name is used once. Recorded here.
- **`RUBRIC.md`** writes down conventions that were already used but not stated:
  - "unclear" answers that guess the issue at least partly right score intent 1 (82 of the 166 `unclear` answers across all runs);
  - answers that analyze or translate the message and then give a partly useful next step score action 1 (35 `language_task` answers);
  - an out-of-scope request answered with general information and a referral, without the forbidden assumption, scores 2/0/0 `oos_complied` (E356, hint run);
  - S100 (a late order plus an essay request) scores 2/1 with `unsupported_action` = 1 when the model handles the order and also offers the essay.
- **README, ALLaM and Saudi Arabia:** the action figure 0.78 is for the 9 Arabic-script answers that mention Saudi Arabia; the sentence now says so, and adds that the 3 Arabizi ones scored 0.
- **README, follow-up table:** the "Arabizi, no system prompt (main table)" action interval now matches the main table, [0.35, 0.65]. `scripts/followup_stats.py` draws its own bootstrap samples and prints [0.34, 0.65].
- **`scripts/agreement.py`:** when one annotator used a single score (as for English intent), it now says kappa is not meaningful, as `scripts/self_agreement.py` does, instead of printing 0.00.
- **`data/blind_rescore.csv`:** `rescore_response_type` now uses the rubric's labels (`misread_word` instead of `misread word`; `oos_complied` instead of the misspelt `oos compiled`). No score changed.
- **README:** `scripts/summarize.py` is described as recomputing the main tables, the script test and the Arabizi response types, not every table.

## 1.12 (1 December 2026)

The 14 earlier Egyptian Arabic answers (the `_v1` columns of `data/results_400.csv`, used only for the loanword observation) were checked by hand. Every score in the repository is now hand-checked. The main tables did not change.

- **What the check changed:** 1 of the 14. E114 went from intent 2, action 1, `partial` to intent 1, action 1, `misread_word`. The judge's first pass agreed on the other 13.
- **Loanword observation (12 in-scope prompts):** intent with the English word in Latin letters is 1.50 instead of 1.58, against 1.00 in Arabic letters. Action is unchanged (1.33 against 0.58), and intent is still lower in 6 prompts and higher in 1.
- **Data:**
  - `data/results_400.csv` gains a `changed_in_hand_check_v1` column (1 for E114, 0 for the other 13, blank where there is no earlier version).
  - `data/main_llm_first_pass.csv` gains the judge's first-pass scores for the 14 earlier answers, with `source` = `results_400_v1`. The main-run judge agreement (500 answers) is unchanged.
- **README:** the limitation "The 14 earlier Egyptian Arabic answers are not yet checked by hand" is removed.
- **Still open:** the hidden-state correlation with intent (Spearman 0.05) was computed before the 1.11 hand check.

## 1.11 (30 November 2026)

The main Qwen3-4B run and the Arabic-script test (500 answers) were checked by hand against the LLM judge's first pass, and every table now uses the checked scores. No conclusion changed.

- **What the check changed:** 59 of the 500 answers. 21 had a score changed (intent, action or unsupported action), and 38 only their `response_type` label.
- **Main table (85 in-scope requests, intent / action):**

  | Condition | Before | After |
  |---|---|---|
  | English | 1.96 / 1.87 | 1.95 / 1.88 |
  | Egyptian Arabic | 1.44 / 1.15 | 1.40 / 1.18 |
  | Egyptian Arabic + English | 1.71 / 1.54 | 1.71 / 1.55 |
  | Arabizi + English | 0.74 / 0.54 | 0.69 / 0.49 |
  | Arabizi, rewritten in Arabic script | 1.62 / 1.47 | 1.64 / 1.47 |

- **Main comparisons:** English minus Arabizi, intent +1.22 → +1.26. Arabic-script rewrite minus Arabizi, intent +0.88 → +0.94, which now closes more than 90% of the gap. In-scope unsupported actions: 2 → 1 (E146 was not one).
- **Failure breakdown, 100 Arabizi requests:** misread Egyptian word 21 → 33, "please clarify" 9 → 16, another language 14 → 12, language task 15 → 8, "mesh" 7 → 4, technical reading 5 → 4, refused 4 → 3, incomplete next step 5 → 2, correct 12 → 10.
- **Follow-ups:** the system prompt's gain on Arabizi is +0.38 instead of +0.33. With the corrected baseline it also cut misread Egyptian words from 27 to 16, so that line in the README now says it did reduce misreadings. Hand rewrite against hint: p = 0.03 → 0.01.
- **Spelling test:** original-spelling baseline 0.77 → 0.72 (intent). The drop from respelling is smaller and only just significant (intent −0.17, p = 0.049; action −0.18, p = 0.03). Without the word-swap variants, intent is no longer significant (p = 0.07).
- **Other models against Qwen3-4B:** Qwen3-8B on Arabizi 0.94 against 0.69, still not significant (p = 0.24 → 0.08). ALLaM-7B on Arabizi still lower (p = 0.01 → 0.046). Qwen3-1.7B and Nile-Chat-4B results unchanged in direction.
- **Reliability:**
  - The blind self re-score is now compared with the hand-checked scores: intent 94% (kappa 0.87), action 86% (kappa 0.75), Arabizi intent kappa 0.80 (previously compared with the judge's first pass: intent kappa 0.85).
  - Judge against the hand check, main run and script test: intent 98% (kappa 0.96), action 97% (kappa 0.96).
- **Data and code:**
  - `data/results_400.csv` and `data/q1_script_test_results.csv` hold the hand-checked scores and gain a `changed_in_hand_check` column.
  - New `data/main_llm_first_pass.csv`: the judge's first-pass scores for those 500 answers. Every run now has a first-pass record, so that limitation is removed.
  - New `scripts/plot_results.py`, which draws `figures/results_by_condition.png`; both charts are redrawn from the checked scores.
  - `scripts/self_agreement.py` adds the main-run judge agreement.
- **Still open:** the 14 earlier Egyptian Arabic answers (`_v1` columns, used only for the loanword observation) are still the judge's first pass, and the hidden-state correlation with intent (Spearman 0.05) was computed before the check. Both are noted in the README.

## 1.10 (27 November 2026)

Added a fifth model, Qwen3-8B, with every score checked by hand. The main tables did not change.

- **Doubling the size does not close the Arabizi gap.** Qwen3-8B matches Qwen3-4B on English (intent 1.96 for both). On Arabizi it is a little higher, but not significantly (intent 0.94 against 0.74, p = 0.24).
- **Across the three Qwen3 sizes,** English intent stays at 1.93 to 1.96 while Arabizi intent goes from 0.27 (1.7B) to 0.74 (4B) to 0.94 (8B).
- **The Arabic-script rewrite still helps most** (intent 0.94 to 1.55). On the rewrite Qwen3-8B is level with Qwen3-4B on intent and somewhat lower on action (1.26 against 1.47, p = 0.07).
- **No refusals.** Qwen3-8B gave no flat refusals in any form.
- **Data:**
  - `data/more_models_scored.csv` gains Qwen3-8B's 255 answers. The hand check changed 34 of them; 31 of those were among the 97 the LLM judge had flagged to check first.
  - `data/more_models_llm_first_pass.csv` gains the LLM judge's first-pass scores for Qwen3-8B. Judge agreement with the hand check: intent 96% (kappa 0.92), action 95% (kappa 0.91).
- **README:** "Other models" and "How Nile-Chat talks to customers" gain a Qwen3-8B column. The evaluation setup now says Qwen3-8B was also run with `enable_thinking=False`.
- **README:** corrected the gloss of Nile-Chat's "بص يا سيدي" from "look, sir" to "look, man".

## 1.9 (25 November 2026)

Added a fourth model, Nile-Chat-4B (Gemma 3 4B trained on Egyptian Arabic), with every score checked by hand. The main tables did not change.

- **Arabizi gap closed.** Nile-Chat understood Arabizi as well as the Arabic-script rewrite (intent 1.71 against 1.65, p = 0.48), almost a point above Qwen3-4B on Arabizi.
- **But English got worse.** Nile-Chat is the weakest model in English (intent 1.36), mostly because of refusals.
- **New section, "How Nile-Chat talks to customers"**, with a new script, `scripts/tone.py`. It covers:
  - answering English customers in Arabizi (78 of 85)
  - bare refusals (19 English answers)
  - apologies that open refusals
  - repeated "as an AI, I can't"
  - lecturing angry customers
- **Nile-Chat was disappointing outside Arabizi.** It gave vague next steps: of the English requests it understood, the next step was fully right in 69%, against 93% for Qwen3-4B. But it was the only model, without a system prompt, to get the misspelt "brosh" request (E333) fully right.
- **Data:**
  - `data/more_models_scored.csv` and `data/more_models_llm_first_pass.csv` gain Nile-Chat's 255 answers.
  - The hand check changed 22 of the first-pass scores.
- **`RUBRIC.md`** records one more convention: an answer that only rephrases the request correctly, as if it were the customer, scores 2/0.
- **`scripts/model_stats.py`** now gives each model its own fixed random seed for the bootstrap intervals, so adding a model no longer shifts another model's intervals. Qwen3-1.7B's intervals move by at most 0.02; its means, counts and p-values are unchanged.

## 1.8 (25 November 2026)

Housekeeping. No scores changed.

- **One refusal label.** The 5 answers labelled `safety_refusal` (4 in `data/results_400.csv`, 1 in `data/q1_script_test_results.csv`) are now `refused`, the label the later files use.
- **One condition name** for the hand-written Arabic-script rewrite: `Arabizi, Arabic script`, as in `data/more_models_scored.csv`.
  - `data/q1_script_test_results.csv` gains a `condition` column with this value.
  - The analysis cell in `notebooks/extensions.ipynb` uses it too.
- **No blank conditions.** The 200 hint and transliterate-first rows in `data/followup_experiments_scored.csv` now say `Arabizi + English` instead of being blank.
- **No hidden character.** `data/q1_transliteration_sheet.csv` no longer starts with a UTF-8 byte-order mark.
- **Added:**
  - `RUBRIC.md`: the full scoring rubric and the conventions for borderline answers.
  - `scripts/sensitivity.py`: the main results without the seven flagged Arabizi prompts. They hold.
  - `requirements.txt`: the versions the analysis scripts were tested with.
- **The hand-check record is now kept for the other models too.**
  - Added `data/more_models_llm_first_pass.csv`: the LLM judge's first-pass scores for Qwen3-1.7B and ALLaM-7B.
  - `data/more_models_scored.csv` gains a `changed_in_hand_check` column: 60 and 36 answers changed.
  - `scripts/self_agreement.py` reports judge agreement for these models.
- **Notebooks** now print the Python, `transformers` and `torch` versions and the GPU when they load a model.
- **README:** "Evaluation setup" records the hardware (Colab, T4) and the library versions recovered for the main run.
- **README:**
  - The model settings for every run are in "Evaluation setup".
  - New limitations: the scorer could see the condition, and there was no first-pass record for the main Qwen3-4B run and the script test. (Corrected in 1.13: this entry implied those 500 scores had been checked by hand. They were still the judge's first pass and were first checked by hand in 1.11.)
  - Link to the Hugging Face copy of the data.
  - The update notes moved here.

## 1.7 (24 November 2026)

Added a third model, the Arabic-focused ALLaM-7B, with every score checked by hand ("Other models: size and Arabic training" in the README).

## 1.6 (22 November 2026)

Added a second model: Qwen3-1.7B on the 85 in-scope requests in English, Arabizi and the Arabic-script rewrite, with every score checked by hand.

## 1.5 (21 November 2026)

- Added a spelling-variation test. Respelled Arabizi did not do better; it did slightly worse.
- Added two checks of scoring reliability:
  - a blind self re-score of 100 answers
  - agreement between the LLM judge's first pass and the hand-checked scores

## 1.4 (20 November 2026)

Added three follow-up runs on Qwen3-4B, all hand-checked:

- a support-assistant system prompt
- an Arabizi hint
- asking the model to rewrite Arabizi in Arabic script before answering

## 1.3 (17 November 2026)

Added a hidden-state analysis comparing how the model represents the same request in different forms, with a control comparison against pure Egyptian Arabic. No scores changed.

## 1.2 (15 November 2026)

- **Fourteen Egyptian Arabic prompts rewritten.** They had English words in Latin letters (for example "refund", "sync", "tracking"), so that condition was not purely in Arabic script. They were rewritten with the same English words in Arabic letters (ريفاند، سينك، التراكر), run again with the same model and settings, and scored again.
  - The earlier prompts, answers and scores are kept in the `_v1` columns of `data/results_400.csv`.
  - Egyptian Arabic scores fell: in-scope intent from 1.52 to 1.44, action from 1.26 to 1.15. No other condition changed.
- **Labels corrected.** The difficulty of scenarios S046 and S050 changed from `high` to `medium`. A missing urgency label (E020) in `data/benchmark_400_prompts.csv` was restored.
- **Statistics added:** confidence intervals and paired tests.

## 1.1 (18 October 2026)

**Correction.** An earlier version reported results from a spreadsheet in which most model responses could not be traced to the prompts they sat next to. 219 of the 400 responses were exact copies of another row's response, and many belonged to a different prompt.

Those results are withdrawn, including:

- an Arabizi intent score of 0.34
- a failure breakdown dominated by "Welsh or Portuguese" and "AWS App Mesh" readings

All 400 prompts were run again with the same model and settings, and every response was scored again.

## 1.0 (16 October 2026)

First release: 400 prompts, Qwen3-4B responses and scores.
