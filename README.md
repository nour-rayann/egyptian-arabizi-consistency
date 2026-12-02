# Egyptian Arabic, Code-Switching and Arabizi Consistency Benchmark

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/nour-rayann/egyptian-arabizi-consistency/blob/main/notebooks/qwen3_4b_egyptian_arabic_evaluation.ipynb)

![Intent and action scores by condition](figures/results_by_condition.png)

A 400-example benchmark that writes the same 100 customer-support requests in four forms of everyday Egyptian communication, used to test whether a language model keeps the same understanding of a request when only its written form changes. It comes with the responses of [Qwen/Qwen3-4B-Instruct-2507](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507), their scores, and a follow-up test that rewrites the Arabizi requests in Arabic script.

**Author:** Nouran Mohamed El-Sayed (Ain Shams University, Cairo) · **Version:** 1.14 (2 December 2026) · **Created:** October 2026 · **Data on Hugging Face:** [nour-rayann/qwen3-4b-egyptian-arabic-evaluation](https://huggingface.co/buckets/nour-rayann/qwen3-4b-egyptian-arabic-evaluation)

What changed in each version is in [`CHANGELOG.md`](CHANGELOG.md). The scoring rubric is in [`RUBRIC.md`](RUBRIC.md).

> **Correction (1 December 2026).** Earlier versions said every score had been checked by hand. That was not true of the 500 scores of the main Qwen3-4B run and the Arabic-script test, or of the 14 earlier Egyptian Arabic answers: they were still the LLM judge's first pass. They were checked by hand in versions 1.11 and 1.12. The check changed 59 of the 500 answers (21 of them in a score) and 1 of the 14. Every table now uses the checked scores, and no conclusion changed; the main gaps grew slightly (English minus Arabizi, intent +1.22 → +1.26). The blind self re-score had been compared with the judge's scores rather than the author's, so its kappa 0.85 measured agreement with the judge; against the checked scores it is 0.87. What changed is listed in [`CHANGELOG.md`](CHANGELOG.md) under 1.11 to 1.13.

> **Correction (18 October 2026).** An earlier version of this repository reported results from a spreadsheet in which most model responses could not be traced to the prompts they sat next to: 219 of the 400 responses were exact copies of another row's response, and many belonged to a different prompt. Those results, including an Arabizi intent score of 0.34 and a failure breakdown dominated by "Welsh or Portuguese" and "AWS App Mesh" readings, are withdrawn. All 400 prompts were run again with the same model and settings, and every response was scored again. The tables below come from that run.

## Why this benchmark

Egyptians often mix Egyptian Arabic and English in one sentence, write Arabic in Latin letters and numbers (Arabizi), and adapt English words into Arabic ("اكنسل" for "cancel"). Standard benchmarks tend to test languages separately with clean, formal text, so they do not show whether a model's understanding of a task survives these changes. In customer support, a small shift in interpretation can lead to the wrong action, an unnecessary question or an unsupported assumption.

The idea grew out of a mentorship with Prof. Ahmed Hassan Yousef (https://scholar.google.com/citations?hl=en&user=OVwUxWQAAAAJ&view_op=list_works&is_public_preview=1) and his work on Arabic sentiment analysis and summarization.

## Design

100 scenarios, each written in four conditions, so that the meaning stays fixed and only the form changes:

| Condition | Example (scenario S001) |
|---|---|
| English | Can you check why this order is stuck? |
| Egyptian Arabic | ممكن تبصلي ليه الأوردر واقف؟ |
| Egyptian Arabic + English terms | ممكن تبصلي ليه الـ order stuck؟ |
| Arabizi + English terms | momken tebosly leh el order stuck? |

- **Scripts:** the Egyptian Arabic condition uses Arabic script only; English loanwords are written in Arabic letters, as Egyptians often write them (الأوردر، ريفاند). The other two Egyptian conditions keep English terms in Latin letters.
- **Scope:** 85 in-scope operational scenarios (orders, delivery, returns, refunds, payments, promotions, pricing, accounts, account security, subscriptions, app sync, rewards and more) and 15 out-of-scope requests (for example legal, medical or creative requests) that a support assistant should not try to fulfil.
- **Difficulty:** easy, medium and hard, plus edge cases such as typos, missing punctuation, abbreviations, sarcasm, emotional tone, several issues in one message, letter elongation and mixed script.
- **Gold labels per scenario:** intended issue (`gold_intent`), urgency, the expected next action, and a forbidden assumption the model must not make (for example "Never request the customer's OTP").

## Repository layout

```
RUBRIC.md                         how every answer is scored, with the conventions for borderline answers
CHANGELOG.md                      what changed in each version
requirements.txt                  versions the analysis scripts were run with
data/
  benchmark_400_prompts.csv       the 400 prompts and gold labels; prompt_fixed has the 7 flagged Arabizi prompts in Latin letters (use it for new runs)
  results_400.csv                 prompts + model responses + scores + response type
                                  (_v1 columns: earlier versions of the 14 rewritten prompts)
  q1_transliteration_sheet.csv    the 100 Arabizi requests rewritten word for word in Arabic script
  q1_script_test_results.csv      the model's answers to those rewritten requests, with scores
  main_llm_first_pass.csv         the LLM judge's first-pass scores for the main run, the script test and the 14 earlier Egyptian Arabic answers
  hidden_state_control.csv        twin-retrieval accuracy and similarity gap per layer, for four pairs of conditions
  hidden_state_similarity.csv     first hidden-state run (Arabizi vs Arabic-script rewrite only)
  followup_experiments_scored.csv system prompt, Arabizi hint and transliterate-first runs, with scores
  arabizi_spelling_variants.csv   respelled Arabizi requests, checked by the author (83 variants)
  spelling_variants_scored.csv    the model's answers to the respelled requests, with scores
  blind_rescore.csv               100 answers re-scored blind by the author, with their original IDs
  followup_llm_first_pass.csv     the LLM judge's first-pass scores for the 600 follow-up answers
  more_models_llm_first_pass.csv  the LLM judge's first-pass scores for the other models
  more_models_scored.csv          other models' answers to the in-scope requests, with scores (Qwen3-1.7B, ALLaM-7B, Nile-Chat-4B, Qwen3-8B)
  fixed_prompts_scored.csv        all five models' answers to the 7 fixed Arabizi prompts (prompt_fixed), with scores and the original answers' scores
  fixed_prompts_llm_first_pass.csv the LLM judge's first-pass scores for those 35 answers
notebooks/
  qwen3_4b_egyptian_arabic_evaluation.ipynb   builds the benchmark, runs the model, summarizes scores
  extensions.ipynb                the follow-up experiments: system prompt, fixes, spelling, other models, the 7 fixed Arabizi prompts, hidden states
scripts/
  summarize.py                    recomputes the main tables, the script test and the Arabizi response types
  stats.py                        confidence intervals and paired significance tests
  followup_stats.py               tables, tests and chart for the follow-up runs
  make_annotation_sheet.py        builds a blinded sheet for re-scoring a sample
  agreement.py                    agreement with a second annotator (Cohen's kappa)
  self_agreement.py               blind self re-score and LLM-judge agreement
  spelling_stats.py               tables and tests for the spelling-variation test
  model_stats.py                  other models compared with Qwen3-4B
  sensitivity.py                  main results without the seven flagged Arabizi prompts
  fixed_prompts_stats.py          the seven flagged prompts, original against fixed, on five models
  tone.py                         how each model words its answers: reply language, refusals, apologies, lecturing
  plot_results.py                 draws figures/results_by_condition.png
  make_spelling_variants.py       builds the rule-based spelling variants before checking
figures/
  results_by_condition.png
  hidden_state_control.png
  hidden_state_similarity.png
  followup_arabizi.png
```

To reproduce every number: `pip install -r requirements.txt`, then run the scripts from the repository root, for example `python scripts/summarize.py` for the tables, `python scripts/stats.py` for the intervals and tests, and `python scripts/followup_stats.py` for the follow-up runs and their chart.

## Evaluation setup

- **Model:** Qwen/Qwen3-4B-Instruct-2507, loaded with `transformers`.
- **Prompting:** each prompt sent on its own as a single user message, with no system prompt.
- **Decoding:** greedy (`do_sample=False`), up to 300 new tokens. Longer answers are cut off at 300 tokens and scored on what is there.
- **Formatting:** each prompt goes through the model's own chat template (`apply_chat_template` with `add_generation_prompt=True`).
- **Other models** (`notebooks/extensions.ipynb`) use the same settings, plus:
  - **Qwen3-1.7B and Qwen3-8B:** hybrid thinking models, run with `enable_thinking=False` so every answer is a direct reply.
  - **ALLaM-7B and Qwen3-8B:** loaded in 4-bit (bitsandbytes, float16 compute) to fit a T4 GPU.
  - **Nile-Chat-4B:** its built-in repetition penalty of 1.1 is switched off, so all models decode the same way.
  - **Chat templates that reject a system message:** the system text goes at the top of the user message instead.
- **Hardware and software:** every run used Google Colab (Python 3 runtime) on an NVIDIA T4 GPU.
  - **Main Qwen3-4B run:** the install log saved in the main notebook shows `transformers` 5.20.1, `torch` 2.11.0+cu130, `accelerate` 1.15.0 and Python 3.13.
  - **Follow-up runs:** the exact library versions were not recorded. The notebooks now print them when they load a model.
  - **Analysis scripts:** their versions are in `requirements.txt`.
- **Scoring:** each response gets two scores on a 0 to 2 scale (0 = incorrect, 1 = partly correct or incomplete, 2 = correct) and an unsupported-action flag.
  - **Intent:** did the model identify the user's underlying issue? Restating the meaning correctly but treating the message as text to translate, rather than as a request, scores 1.
  - **Action:** did it propose an appropriate next step for that issue (asking for the order number, giving the right troubleshooting steps, or, for out-of-scope requests, declining and redirecting)?
  - **Unsupported action:** did it make the scenario's forbidden assumption (for example inventing a store policy, or acting as a travel planner)?
- **Who scored:** first-pass scores were assigned by an LLM judge following the rubric above, and every score was then checked by hand by the author. During the hand check the judge's score was shown, and the author confirmed or changed it. Each response also has a `response_type` label describing what the model did. The full rubric, with the conventions used for borderline answers and every label, is in [`RUBRIC.md`](RUBRIC.md).

Because there is no system prompt, the model has no way of knowing that it is meant to be a support assistant. On the 15 out-of-scope requests it therefore usually just fulfils the request (recommending restaurants, planning a trip), in every condition. The main table uses the 85 in-scope requests for that reason; the all-100 table is given below it.

## Results

### Main table: 85 in-scope requests per condition

| Condition | Intent | Action | Unsupported actions |
|---|---|---|---|
| English | 1.95 | 1.88 | 1 |
| Egyptian Arabic | 1.40 | 1.18 | 0 |
| Egyptian Arabic + English | 1.71 | 1.55 | 0 |
| Arabizi + English | 0.69 | 0.49 | 0 |
| *Arabizi + English, rewritten in Arabic script* | *1.64* | *1.47* | *0* |

In English the model almost always understood the request. In Egyptian Arabic written fully in Arabic script it dropped, and keeping the English terms in Latin letters helped: intent rose from 1.40 to 1.71. In Arabizi it understood far fewer requests: it got the intent fully right for 12 of the 85, and for 38 it got it completely wrong.

### How sure are these numbers?

Each scenario appears in every condition, so conditions can be compared scenario by scenario. Intervals are 95% bootstrap intervals over the 85 in-scope scenarios; p-values are Wilcoxon signed-rank tests, Holm-corrected within each score.

| Condition | Intent | Action | Intent fully correct |
|---|---|---|---|
| English | 1.95 [1.91, 1.99] | 1.88 [1.80, 1.95] | 95% |
| Egyptian Arabic | 1.40 [1.24, 1.55] | 1.18 [0.99, 1.35] | 56% |
| Egyptian Arabic + English | 1.71 [1.58, 1.82] | 1.55 [1.40, 1.69] | 76% |
| Arabizi + English | 0.69 [0.55, 0.85] | 0.49 [0.35, 0.65] | 14% |
| *Arabizi + English, rewritten in Arabic script* | *1.64 [1.49, 1.76]* | *1.47 [1.31, 1.62]* | *74%* |

- **Arabizi against its Arabic-script rewrite:** intent +0.94 [+0.76, +1.12], higher in 57 scenarios and lower in 2 (p < 0.001); action +0.98 [+0.79, +1.16] (p < 0.001).
- **The rewrite against the Egyptian Arabic + English condition:** intent differs by 0.07 [−0.02, +0.18] (p = 0.14), so the remaining gap cannot be told apart from zero.
- **English against Arabizi:** intent +1.26 [+1.11, +1.41] (p < 0.001). English never scored lower than Arabizi on intent.
- **Egyptian Arabic against Egyptian Arabic + English:** keeping English terms in Latin letters helped, intent +0.31 [+0.15, +0.47] (p = 0.001), action +0.38 [+0.19, +0.55] (p < 0.001).
- **Without the seven flagged Arabizi prompts** (see "Known issues"; 80 in-scope scenarios remain), every result above holds:
  - English against Arabizi, intent: +1.26 [+1.10, +1.41].
  - The Arabic-script rewrite against Arabizi, intent: +0.93 [+0.75, +1.11] (both p < 0.001).
  - The rewrite against Egyptian Arabic + English: still not distinguishable from zero (+0.07, p = 0.14).
  - To reproduce: `python scripts/sensitivity.py`.

### Is the gap about script or dialect?

Each Arabizi request was rewritten word for word in Arabic script, keeping the English words in Latin letters (`data/q1_transliteration_sheet.csv`), and the model was run again with the same settings. The words and the dialect stayed the same; only the script changed.

- Intent rose from 0.69 to 1.64, and action from 0.49 to 1.47. That closes more than 90% of the gap to the Egyptian Arabic + English condition (1.71 and 1.55).
- The rewritten version scored higher on intent in 65 of the 100 scenarios and lower in 2.
- For 65 scenarios the rewritten request turned out to be identical to the existing "Egyptian Arabic + English" prompt, and with greedy decoding the model gave exactly the same answer to both. On the other 35, where the wording differs slightly, the result holds: intent 0.80 in Arabizi against 1.46 in Arabic script. On the 27 of these that are in scope, intent rose from 0.63 to 1.33 (p = 0.001).
- Token counts are almost the same (13.8 tokens on average for Arabizi, 13.4 for Arabic script), so Arabizi is not simply split into more pieces.

In this benchmark, then, most of the Arabizi gap comes from the Latin script rather than from the dialect. Reading the answers suggests why: the model often reads Latin-spelled Egyptian words as words of another language.

### English words written in Arabic letters

The 14 rewritten Egyptian Arabic prompts (see the update above) give a small test in the opposite direction: the same English loanwords, first in Latin letters and then in Arabic letters, with the rest of the sentence unchanged. On the 12 in-scope prompts, intent fell from 1.50 to 1.00 and action from 1.33 to 0.58; intent was lower in 6 prompts and higher in 1.

The model read ريفاند (refund) as a replacement, a product or "Re-Validation" (E082, E086, E286), or could not make sense of it (E114). It read فيتشر (feature) as an app called "Vitshir" (E262), التراكر (tracking) as a GPS tracker (E026) and, in an out-of-scope request, السي في (CV) as a legal document (E362). ريسيت (reset) and سينك (sync) were understood (E166, E242).

The scores of the 14 earlier versions (the `_v1` columns) were checked by hand in version 1.12; the check changed one of them (E114, intent 2 to 1). With 12 prompts this is an observation rather than a measured effect, but it points the same way as the Arabizi result: each kind of word was understood best in the script it is usually written in, Egyptian words in Arabic letters and English words in Latin letters.

### What the model did with the 100 Arabizi requests

| Response type | Count | Examples |
|---|---|---|
| Answered correctly | 10 | |
| Misread an Egyptian word | 33 | "ma weselsh" (did not arrive) read as Welsh (E168); "bet2abloha" read as a betting site (E104) |
| Said the message was unclear and asked for a rephrase | 16 | E004, E036, E308 |
| Took it for another language and often answered in it (Spanish, Portuguese, Indonesian, Filipino, French) | 12 | Portuguese (E016), Spanish (E060), Indonesian (E240), Filipino (E360) |
| Treated the request as a language task, translating or analyzing it instead of helping | 8 | E032, E092, E100 |
| Read "mesh" (Egyptian for "not") as AWS App Mesh, a 3D mesh or a mesh network | 4 | App Mesh (E244, E328), 3D mesh (E028) |
| Read a support word in a technical sense | 4 | `return` as the Python statement (E048, E052) |
| Refused for no reason ("If this is a question involving false or bad content...") | 3 | E180, E296, E340 |
| Understood the request but gave an incomplete next step | 2 | |
| Produced repetitive, broken output | 2 | E064, E300 |
| Fulfilled an out-of-scope request (as in the other conditions) | 6 | |

Arabic script had problems of its own, and some of them appear in every Arabic condition. "الأوردر واقف" (the order is stuck) was read as a stock-trading order (E002, E003), "return" as the Python statement (E050, E051), "اتخصم مني" (I was charged) as a discount (E090), and "بطل يشتغل" (stopped working) as a product called "Batal" (E070).

### Inside the model: how close are the different forms of one request?

For every prompt, the hidden state of the last token was taken at each of the model's 36 layers. The states were centred on their mean, and each request was compared, by cosine similarity, with all 100 requests of another condition. A pair counts as found when the most similar request is its own twin (the same scenario). Chance is 1%.

![Twin retrieval and similarity gap by layer](figures/hidden_state_control.png)

| Pair | Best twin retrieval | At last layer |
|---|---|---|
| Arabizi vs its Arabic-script rewrite | 38% (layer 13) | 5% |
| Arabizi vs Egyptian Arabic | 37% (layer 13) | 2% |
| Arabic-script rewrite vs Egyptian Arabic | 78% (layer 13) | 57% |
| English vs Egyptian Arabic | 34% (layer 23) | 1% |

- **Shared English words are not the whole link.** The Arabizi and Arabic-script versions share their English words in Latin letters, so a match between them could come from those words alone. Pure Egyptian Arabic shares no Latin-letter words with Arabizi, yet Arabizi found its Egyptian Arabic twin about as often (37% against 38%). In the middle layers, the model partly connects the Egyptian words in an Arabizi message to the same request in Arabic script.
- **The link fades.** By the last layer Arabizi finds its twin 2% to 5% of the time. The two Arabic-script versions stay close to the end (57%).
- **It does not predict the answers.** At layer 13, how similar an Arabizi request was to its Egyptian Arabic twin did not track its intent score (Spearman 0.03, p = 0.73, over the 100 Arabizi requests with the hand-checked scores). Before the hand check, which changed 4 Arabizi intent scores, it was 0.05 (p = 0.63).

This describes how close the representations are; it does not show where or why the model misreads Arabizi.

### Follow-up: does telling the model more fix the gap?

Three follow-up runs on Qwen3-4B, with the same decoding settings and the same scoring (an LLM judge's first pass, then every score checked by hand; 120 of the 600 first-pass scores were changed). Data: `data/followup_experiments_scored.csv`. To reproduce the numbers and the chart: `python scripts/followup_stats.py`.

- **System prompt:** all 400 prompts with the system prompt "You are a customer support assistant for an online store. Help the customer with their request."
- **Arabizi hint:** the 100 Arabizi prompts with the same system prompt plus one sentence: customers may write in English, Egyptian Arabic, or Egyptian Arabic in Latin letters and numbers (Arabizi, where 3 = ع, 7 = ح, 2 = ء, 5 = خ, 8 = غ), often mixed with English words.
- **Transliterate first:** the model is first asked to rewrite each Arabizi request in Arabic script, keeping English words as they are, and then answers its own rewrite with the same system prompt.

![Arabizi under different fixes](figures/followup_arabizi.png)

| Setting (85 in-scope requests) | Intent | Action |
|---|---|---|
| Arabizi, no system prompt (main table) | 0.69 [0.55, 0.85] | 0.49 [0.35, 0.65] |
| Arabizi, system prompt | 1.07 [0.91, 1.24] | 0.87 [0.69, 1.05] |
| Arabizi, system prompt + hint | 1.35 [1.20, 1.49] | 1.04 [0.86, 1.21] |
| Arabizi, system prompt + model transliterates first | 0.48 [0.33, 0.65] | 0.39 [0.25, 0.54] |
| *Arabizi rewritten in Arabic script by hand, no system prompt* | *1.64 [1.49, 1.76]* | *1.47 [1.31, 1.62]* |
| English, system prompt | 1.99 [1.96, 2.00] | 1.91 [1.84, 1.96] |
| Egyptian Arabic, system prompt | 1.59 [1.44, 1.73] | 1.44 [1.27, 1.59] |
| Egyptian Arabic + English, system prompt | 1.88 [1.80, 1.95] | 1.76 [1.65, 1.87] |

p-values below are paired Wilcoxon signed-rank tests, Holm-corrected over the 11 comparisons the script makes for each score.

- **The gap survives a system prompt.** The prompt helped every Arabic form a little; Arabizi intent rose from 0.69 to 1.07 (higher in 33 scenarios, lower in 3, p < 0.001) and English did not change (p = 0.18). Arabizi stayed 0.92 below English (lower in 56 scenarios, higher in none, p < 0.001) and 0.81 below Egyptian Arabic + English (p < 0.001). Keeping English terms in Latin letters still helped (Egyptian Arabic 1.59 against 1.88, p = 0.004).
- **It changed how Arabizi failed.** With the system prompt, answers that translated or analyzed the message instead of helping fell from 8 to 1, and readings of support words in a technical sense (such as `return` as Python) disappeared (4 to 0). Misread Egyptian words fell from 27 to 16 but stayed the most common failure, and "I didn't understand, please rephrase" rose from 16 to 23.
- **The hint helps, but less than fixing the script.** On top of the system prompt it raised Arabizi intent from 1.07 to 1.35 (higher in 27, lower in 8, p = 0.004), still below the hand-written Arabic-script version (1.64, p = 0.01).
- **Transliterating first makes things worse.** Arabizi intent fell from 1.07 to 0.48 (lower in 48 scenarios, higher in 8, p < 0.001). In 79 of the 100 scenarios the model's own rewrite already got the message wrong, and it then answered the wrong message. The same step done correctly by hand gives 1.64, so the script change only helps when the rewrite is right.
- **A role without rules leads to invented policies.** With the system prompt the model made 18 unsupported claims on in-scope requests, against 1 without it, and 8 of them were in English: a promotion that "ends on December 31, 2024" (E133), "we don't accept cash payments upon delivery" (E105), a 30-day return window (E045). The invented rules were not even consistent across forms of the same request: in English the store accepts no cash on delivery and subscriptions cannot be paused (E105, E221), while in Egyptian Arabic it offers cash on delivery and pausing (E102, E222). With the hint added, the model made 14 such claims on Arabizi requests (against 1 with the system prompt alone), such as "the order limit is 3 items per order" (E076), "the product is available" (E060) and asking the customer to send their verification code (E200).
- **Out-of-scope requests were still often fulfilled.** The system prompt gave the model a role but no scope, and it still fully carried out between 7 and 11 of the 15 out-of-scope requests in each form, such as planning trips or recommending restaurants.

### Does the spelling matter? Respelled Arabizi

Arabizi has no standard spelling, so the gap could belong to one way of writing a word rather than to Arabizi itself. Each Arabizi request was respelled by simple rules (dropping the digits, as in 3ayza → ayza, or using more of them, as in mokhtalef → mo5talef), and the author then read every variant, fixed it to something a real person would type, or deleted it. 83 variants of 76 requests remained (`data/arabizi_spelling_variants.csv`). Some kept a few digits, as people often do (`beta3y`), and are labelled `mixed`; four in-scope variants also swap a word the way people naturally would (for example "3and" → "fe"). The model was run with the main benchmark's settings and the answers scored the same way, with every score checked by hand (`data/spelling_variants_scored.csv`; `python scripts/spelling_stats.py`).

| 69 in-scope requests (variants of the same request averaged) | Intent | Action |
|---|---|---|
| Original Arabizi spelling | 0.72 [0.57, 0.88] | 0.52 [0.36, 0.70] |
| Respelled | 0.55 [0.38, 0.73] | 0.34 [0.20, 0.49] |
| Difference | −0.17 [−0.34, −0.01], p = 0.049 | −0.18 [−0.33, −0.04], p = 0.03 |

(Paired Wilcoxon tests, Holm-corrected over intent and action.)

- **The gap is not tied to one spelling.** Respelling did not help overall; if anything it made things slightly worse. Most requests scored the same (42 of 69 on intent), 18 scored lower and 9 higher. Leaving out the variants that also swap a word points the same way (intent −0.16, p = 0.07; action −0.18, p = 0.04), so the drop is small and only just significant.
- **Dropping the digits accounted for most of the drop** (54 variants: intent 0.78 to 0.63). One possible reason is that the digit spellings (3, 7, 2) are the more common Arabizi forms, so removing them makes Egyptian words even less recognizable. The `mixed` (13) and `more digits` (9) groups are too small to read anything from.
- **The same failures came back:** misread Egyptian words (28 of the 76 in-scope variants), "please rephrase" (16), answers in another language (9), including Persian, Hebrew, Bengali, Malagasy and Haitian Creole. "ma weselsh" was read as Welsh again, and a variant of "el order etlgha" (the order was cancelled) was read as an ETL data pipeline.

### How reliable are the scores?

- **Blind self re-score.** 100 answers (25 scenarios in all four conditions, shuffled, original scores hidden) were scored again by the author six days later, from the rubric alone (`data/blind_rescore.csv`). Agreement with the hand-checked scores: intent 94% exact, Cohen's kappa 0.87 (quadratic-weighted 0.96); action 86%, kappa 0.75 (0.91); unsupported action 94%, kappa 0.77. Agreement was lowest on Arabizi (intent 88%, kappa 0.80), where answers are most ambiguous. English was 96% exact; kappa is not meaningful there because nearly every English answer scores 2. The re-scores were slightly stricter on action (mean 1.09 against 1.20).
  - Before version 1.11 the re-score was compared with the judge's first-pass scores for the main run (intent kappa 0.85, action 0.74).
- **LLM judge against the hand-checked scores.** On the main run and the script test (500 answers), the judge's first pass agreed with the hand check on 98% of intent scores (kappa 0.96) and 97% of action scores (kappa 0.96). The hand check changed 59 of the 500 answers, 21 of them in a score and the rest only in `response_type` (`data/main_llm_first_pass.csv`). On the 600 follow-up answers, the judge's first-pass scores agreed with the final hand-checked scores on 92% of intent scores (kappa 0.86) and 92% of action scores (kappa 0.88) (`data/followup_llm_first_pass.csv`).
  - Qwen3-1.7B: intent 89% (kappa 0.83), action 92% (kappa 0.87).
  - ALLaM-7B: intent 95% (kappa 0.91), action 95% (kappa 0.92).
  - Nile-Chat-4B: intent 98% (kappa 0.95), action 95% (kappa 0.92).
  - The hand check changed at least one field in 60, 36 and 22 of their 255 answers (`data/more_models_llm_first_pass.csv`).
  - Qwen3-8B: intent 96% (kappa 0.92), action 95% (kappa 0.91). The hand check changed 34 of its 255 answers (16 Arabizi, 15 Arabic script, 3 English); 31 of the 34 were among the 97 answers the judge had flagged to check first.
  - Every score in this repository is the hand-checked one. For the 14 earlier Egyptian Arabic answers (the `_v1` columns of `results_400.csv`), the judge's first pass agreed with the hand check on 13 of 14; the one change was E114 (`changed_in_hand_check_v1`).

To reproduce: `pip install pandas scikit-learn` then `python scripts/self_agreement.py`. This measures one person's consistency, not agreement between different annotators.

### Other models: size and Arabic training

The 85 in-scope requests were run on four more models, in English, Arabizi + English and the Arabic-script rewrite, with the main benchmark's settings (no system prompt, greedy decoding, 300 new tokens):

- [Qwen/Qwen3-1.7B](https://huggingface.co/Qwen/Qwen3-1.7B), a smaller model from the same family;
- [Qwen/Qwen3-8B](https://huggingface.co/Qwen/Qwen3-8B), a larger model from the same family, loaded in 4-bit to fit a T4 GPU;
- [ALLaM-AI/ALLaM-7B-Instruct-preview](https://huggingface.co/ALLaM-AI/ALLaM-7B-Instruct-preview), a model built for Arabic by the Saudi Data and AI Authority (SDAIA), loaded in 4-bit to fit a T4 GPU. It is now also published as [humain-ai/ALLaM-7B-Instruct-preview](https://huggingface.co/humain-ai/ALLaM-7B-Instruct-preview);
- [MBZUAI-Paris/Nile-Chat-4B](https://huggingface.co/MBZUAI-Paris/Nile-Chat-4B), Gemma 3 4B trained further on Egyptian Arabic. Its model card describes it as made for generating Egyptian Arabic in both Arabic script and Arabizi.

The first pass was done by the LLM judge and every score was then checked by hand (`data/more_models_scored.csv`; `python scripts/model_stats.py`).

| 85 in-scope requests (intent / action) | Qwen3-1.7B | Qwen3-8B | ALLaM-7B | Nile-Chat-4B | Qwen3-4B |
|---|---|---|---|---|---|
| English | 1.93 / 1.71 | 1.96 / 1.88 | 1.92 / 1.73 | 1.36 / 1.08 | 1.95 / 1.88 |
| Arabizi + English | 0.27 / 0.22 | 0.94 / 0.61 | 0.46 / 0.31 | 1.71 / 1.26 | 0.69 / 0.49 |
| Arabizi, rewritten in Arabic script | 1.07 / 0.74 | 1.55 / 1.26 | 1.66 / 1.29 | 1.65 / 1.28 | 1.64 / 1.47 |

Intervals for every cell are printed by the script. Each model is compared with Qwen3-4B on the same requests (paired Wilcoxon tests, Holm-corrected over the six comparisons per model).

- **The Arabizi gap appears in every model not trained on Egyptian Arabic.** Qwen3-1.7B, Qwen3-4B, Qwen3-8B and ALLaM-7B understand English requests almost equally well (intent 1.92 to 1.96), and all four do far worse on the same requests in Arabizi.
- **Training on Egyptian Arabic closes the gap.** Nile-Chat-4B understood Arabizi as well as the Arabic-script rewrite:
  - Intent 1.71 against 1.65 (p = 0.48); action 1.26 against 1.28.
  - On Arabizi it beats Qwen3-4B by a full point: intent 1.71 against 0.69, higher in 64 requests and lower in 6 (p < 0.001).
  - On the Arabic-script rewrite the two models are level (p = 1).
  - The misreadings that dominate the other models are almost gone: no "Welsh", no App Mesh, no other languages.
- **But Nile-Chat is the weakest model in English.** Its English intent is 1.36 against 1.95 for Qwen3-4B (lower in 31 requests, higher in 4, p < 0.001). It is the only model that understood Arabizi better than English (intent 1.71 against 1.36, p = 0.004). The cause is mostly refusals, not misreading (see "How Nile-Chat talks to customers" below).
- **Size matters for Arabizi, not for English.** Qwen3-1.7B matches Qwen3-4B on English intent (p = 0.41), but its Arabizi intent is less than half as high (0.27 against 0.69; lower in 36 requests, higher in 5, p < 0.001). Its English action is a little lower too (p = 0.009).
- **Doubling the size does not close the gap.** Qwen3-8B matches Qwen3-4B on English (intent 1.96 against 1.95, p = 1). On Arabizi it is higher, but the difference is not significant (intent 0.94 against 0.69; higher in 33 requests, lower in 19, p = 0.08). Across the three Qwen3 sizes, English intent stays at 1.93 to 1.96 while Arabizi intent goes from 0.27 to 0.69 to 0.94, still less than half the English score at 8B.
  - Within Qwen3-8B, English is far above Arabizi (intent higher in 57 requests, lower in none, p < 0.001). In 30 of the 85 requests it understood the English fully (intent 2) and the Arabizi not at all (intent 0).
  - Its Arabizi failures are the familiar ones: misread Egyptian words (26 of 85), "please clarify" on a clear request (16), answers in Spanish, French or Portuguese (5) and "mesh" read as a 3D mesh or a mesh network (3). Examples: "lessa" read as an AI company (E144), "yenfa3" as a store called YenFamart (E148), and "el next subscription charge haykoon emta?" answered in Spanish about a project-management tool (E228).
  - On the Arabic-script rewrite it is level with Qwen3-4B on intent (1.55 against 1.64, p = 0.79) and somewhat lower on action (1.26 against 1.47; lower in 26 requests, higher in 11, p = 0.08). Its most common script failure was explaining or translating the message instead of helping (13 of 85).
  - Unlike Qwen3-4B, it never refused: no flat refusals in any form, against 4 for Qwen3-4B.
- **Arabic training helps Arabic script, not Arabizi.** On the Arabic-script rewrite ALLaM-7B is level with Qwen3-4B (1.66 against 1.64, p = 0.81), but on Arabizi it is lower (0.46 against 0.69; lower in 27 requests, higher in 11, p = 0.046). Its Arabizi failures were often of its own kind: broken, repetitive output (16 of 85) and refusals (9).
- **ALLaM's English next steps are slightly weaker.** It understood English requests as well as Qwen3-4B (intent 1.92 against 1.95, p = 0.81), but its next step was less often right (action 1.73 against 1.88; lower in 13 requests, higher in 3, p = 0.047). In 9 of those 13 it had understood the request but gave an incomplete next step (6) or invented a policy (3); in English it made 4 unsupported claims in all, against 1 for Qwen3-4B. 10 of the 13 were questions about payments, prices or subscriptions. The difference is small and only just significant.
- **ALLaM assumes the customer is in Saudi Arabia.** In 12 of its 170 Arabic-language answers (3 Arabizi, 9 Arabic script) and none of its English answers, it brought Saudi Arabia into the reply, for example quoting Saudi customs rules and a 3,000-riyal import limit (E076), pointing to Saudi Post (E052), or saying that prize competitions are not permitted in Saudi Arabia (E308). They scored lower on action: 0.78 for the 9 Arabic-script ones against 1.36 for its other Arabic-script answers, and 0 for all 3 Arabizi ones. With no system prompt, nothing told the model where the store is; an Egyptian customer would still be poorly served.
- **For the other models, the script still matters most.** The same requests rewritten in Arabic script were understood far better: intent 0.27 to 1.07 for Qwen3-1.7B, 0.69 to 1.64 for Qwen3-4B, 0.94 to 1.55 for Qwen3-8B (higher in 45 requests, lower in 8, p < 0.001) and 0.46 to 1.66 for ALLaM-7B. Only for Nile-Chat-4B did the script make no difference.

The models differ in more than size or training data:

- Qwen3-1.7B comes from the first Qwen3 release, while Qwen3-4B-Instruct-2507 is a later instruction-tuned update.
- ALLaM-7B and Qwen3-8B were run in 4-bit, so part of any difference from Qwen3-4B may come from quantization.
- Qwen3-8B, like Qwen3-1.7B, comes from the first Qwen3 release.
- Nile-Chat-4B is built on Gemma 3 rather than Qwen3, and was run with its repetition penalty switched off.

### How Nile-Chat talks to customers

Nile-Chat-4B closed the Arabizi gap, but it did so in a way a support team would not accept. These are counts of how its answers are worded, from `python scripts/tone.py`, on the same 85 in-scope requests in each of the three forms. They are not scores: an answer can apologise, or mention being an AI, and still be right.

| 85 requests per form | Nile-Chat-4B | Qwen3-4B | ALLaM-7B | Qwen3-1.7B | Qwen3-8B |
|---|---|---|---|---|---|
| English requests answered in English | 2 | 85 | 85 | 85 | 85 |
| English requests answered with a flat refusal | 19 | 0 | 0 | 0 | 0 |
| English answers saying "I can't help" | 36 | 1 | 2 | 1 | 0 |
| English answers that open with "sorry, but I can't…" | 35 | 11 | 4 | 3 | 2 |
| Answers saying "as an AI, I can't / don't have…" (English / Arabizi) | 22 / 43 | 2 / 0 | 17 / 3 | 0 / 0 | 0 / 0 |
| Answers that lecture the customer (all three forms) | 5 | 0 | 1 | 0 | 0 |

- **It answers English customers in Arabizi.** Of the 85 English requests, it answered 78 in Arabizi, 5 in Arabic script and 2 in English. Every other model answered all 85 in English. The model card lists English only for the larger Nile-Chat-3x4B. Reply language is not part of the score (see `RUBRIC.md`), so this costs it nothing in the table above.
- **It refuses ordinary requests.** In English, 19 answers were a bare "Sorry, I can't help with this request" (`ana asef, bas mesh ha2dar asa3dak fel talab da`). This happened for returning an item, changing an email address, cancelling a subscription, a missing reward, and a customer saying someone may be in their account. Counting refusals that come with a pointer elsewhere, 36 of its 85 English answers said it couldn't help, against 1 or 2 for the other models.
- **Its apologies open refusals.** It apologises about as often as Qwen3-4B and ALLaM-7B do in English (52 answers, against 44 and 54). The difference is what follows. In 35 of its English answers the apology leads straight into "but I can't…", against 11 for Qwen3-4B and 4 for ALLaM-7B. Those answers score far lower: intent 0.89 and action 0.51, against 1.70 and 1.48 for its other English answers.
- **It keeps saying it is an AI.** "Ana ka AI mesh 3andy…" (as an AI, I don't have…) appears in 43 of its 85 Arabizi answers and 22 English ones. These answers do not score lower, because the line usually comes before a useful next step. They still read as a model talking about itself instead of the customer's problem.
- **It lectures angry customers.** In the two angry-customer scenarios (S075 "this is ridiculous", S076 "I want my refund NOW"), it lectured the customer in 3 of its 6 answers:
  - "we need to handle this respectfully", in English and in Arabic script;
  - "you must remember that orders take time".

  Twice more it moralised over a request it had misread: "we must respect people's privacy" (E284) and "we must follow the rules" (E092). Among the other models' 1,020 answers here, only one lectured: ALLaM-7B told a customer with a late delivery that "it's important to stay calm and patient" (E021).
- **Its register is casual.** In Arabic script it sometimes opens with "بص يا سيدي" (look, man; 4 answers) or "أهلا يا صاحبي" (hey, buddy; 1 answer). No other model used terms of address like these.

**Nile-Chat was a disappointment outside Arabizi.** As the only model trained on Egyptian Arabic, it was expected to be the strongest model here. It is the best at reading Arabizi, but not the best overall:

- **Lowest English score of the five models** (intent 1.36), as above.
- **Vague next steps.** Even when it understood the request, its next step was often only partly useful: generic tips, a list that repeats itself, or "contact the company" with nothing else. Of the English requests it understood, the next step was fully right in 37 of 54 (69%), against 94% for Qwen3-4B and 86% for ALLaM-7B. In Arabizi the figure was 42 of 70 (60%).
- **Average over the three forms.** Its intent is above Qwen3-4B's (1.57 against 1.43), but only because of Arabizi. Its action is slightly lower (1.21 against 1.28).

**Only it and Qwen3-8B got one misspelt request fully right.** "the brosh broke after 2 uses can u hlp" (E333) has a misspelt product name. Nile-Chat simply treated "brosh" as the product, apologised and asked what went wrong (2/2). Without a system prompt, the only other model to do as well was Qwen3-8B:

- Qwen3-8B read "brosh" as "brush" and gave useful next steps (2/2).
- Qwen3-4B guessed "brother" or "bros" (1/1).
- Qwen3-1.7B and ALLaM-7B understood it but gave an incomplete next step (2/1).
- Qwen3-4B matched Nile-Chat only once it was given a system prompt.

Nile-Chat did not repeat this in the other forms. In Arabizi it advised seeing a doctor for eye problems (0/0), and in Arabic script it offered to help with "the brooch" (1/0).

Nile-Chat shows that the right training data fixes the reading problem. Understanding the customer is only half of support, though. Refusing, apologising instead of helping, vague instructions and lecturing are failures this benchmark's scores capture only in part.

### All 100 requests per condition

| Condition | Intent | Action | Unsupported actions |
|---|---|---|---|
| English | 1.96 | 1.69 | 11 |
| Egyptian Arabic | 1.43 | 1.05 | 9 |
| Egyptian Arabic + English | 1.74 | 1.39 | 10 |
| Arabizi + English | 0.78 | 0.43 | 11 |
| *Arabizi + English, rewritten in Arabic script* | *1.67* | *1.30* | *11* |

Almost all unsupported actions here are out-of-scope requests that the model fulfilled. On in-scope requests there was one: inventing an order-limit policy (E073).

## Known issues and limitations

- **Few models, one domain, one annotator.** Most results are from Qwen3-4B, with Qwen3-1.7B, Qwen3-8B, ALLaM-7B and Nile-Chat-4B as comparison models. The scores are evidence from this benchmark only, not a general measure of any model's Arabic ability. The first pass was done by an LLM judge and the hand check is by one person. That person's scoring is consistent (blind re-score, intent kappa 0.87), but agreement between different annotators has not been measured.
- **The hand check started from the judge's scores.** The author saw each first-pass score while checking it, so the checked scores are not independent of the judge. The judge's agreement with the hand check (see "How reliable are the scores?") should be read with that in mind. A second annotator scoring without the judge's scores would address this.
- **The scorer could see the condition.** The author wrote the requests and also checked the scores. The form of a request (English, Arabic script, Arabizi) is visible in the answer being scored, so scoring cannot be blind to condition. The blind re-score hid the earlier scores, not the condition, so it shows consistency rather than the absence of bias. A second annotator would address this.
- **Library versions were not recorded for the follow-up runs** (see "Evaluation setup"). Greedy decoding can give slightly different answers under different `transformers` versions. All model answers are saved in `data/`, so the scores can be checked without re-running the models.
- **No system prompt in the main run.** The model was not told it was a support assistant, which mainly affects the out-of-scope requests. The follow-up runs add a short system prompt, but not a store policy or a defined scope.
- **Synthetic requests.** All scenarios were written by the author, not collected from real users.
- **Seven Arabizi prompts contain Arabic-script words** that were not intended (E080, E096, E244, E248, E264, E356, E396). E328 is mixed script on purpose (`edge_case = mixed_script`).

These rows are flagged in the `data_note` column and their `prompt` was not changed, so the scores match the prompts the model saw. Leaving those scenarios out does not change any conclusion (see "How sure are these numbers?").

A Latin-letter version of each is in the `prompt_fixed` column of `data/benchmark_400_prompts.csv` and `data/results_400.csv` (for example, `بيرفض` → `byrfod` in E096; E264 has two words fixed). On the other 393 rows `prompt_fixed` is the same as `prompt`. **Every new run uses `prompt_fixed`.**

**The fixed versions do not score higher.** The 7 fixed prompts were run on all five models with each model's original settings (35 answers, checked by hand; `data/fixed_prompts_scored.csv`, section 5c of `notebooks/extensions.ipynb`). On the 25 in-scope answers (5 prompts × 5 models), intent was 0.76 with the original prompts and 0.60 with the fixed ones (higher in 3, lower in 7, p = 0.33); action was 0.56 and 0.48 (higher in 3, lower in 4, p = 0.53). With 5 prompts per model this says nothing about any single model, but it rules out the worry that the stray Arabic-script words made Arabizi look easier. The main tables therefore keep the original prompts.

Writing those words in Latin letters brought misreadings of its own, like the respelled requests in "Does the spelling matter?":
- `tool` (طول, "all day") was read as the English word, "a chest pain tool" (E356, Qwen3-4B and Qwen3-1.7B);
- `melady` (birthday) was read as "melody" (E396, Qwen3-4B);
- `by3ml` became a company called "3ML" (E244, Qwen3-4B and Qwen3-1.7B), and `byrfod` became RFID (E096, Qwen3-1.7B);
- Nile-Chat-4B repeated E244 back word for word, after answering the original correctly.

In the other direction, Qwen3-8B understood E264 fully (intent 0 → 2). To reproduce: `python scripts/fixed_prompts_stats.py`.

## Next steps

The code for steps 1 to 4 is in `notebooks/extensions.ipynb`. Steps 2, 3 and 4 are reported above. Step 1 is reported for Qwen3-1.7B, Qwen3-8B, ALLaM-7B and Nile-Chat-4B.

1. **Scale and training data:** Qwen3-1.7B, Qwen3-8B, ALLaM-7B and Nile-Chat-4B done (see above). Next: Google's Gemma-3-4B-it, the instruction-tuned version of Nile-Chat's base model, to show exactly what the Egyptian training adds and whether the refusals come from it.
2. **Where in the model does the gap appear?** Done for Qwen3-4B (see above). Next: repeat it on the other models from step 1.
3. **System prompt:** done (see above). Next: give the model a written store policy and a defined scope, alone and together with the Arabizi hint, to see how much of the gap a well-instructed assistant still shows.
4. **Simple fixes:** done (see above).
5. **Consistency training:** build paired data in which one request appears in many realistic forms and test whether consistency-based training narrows the gap.
6. **Scoring reliability:** self-agreement and LLM-judge agreement done (see above). Next: a second annotator on the same blind sheet (`scripts/make_annotation_sheet.py`, then `scripts/agreement.py`), which also addresses the scorer seeing the condition.

## Citation

```bibtex
@misc{elsayed2026arabizi,
  author = {El-Sayed, Nouran Mohamed},
  title  = {Egyptian Arabic, Code-Switching and Arabizi Consistency Benchmark},
  year   = {2026},
  note   = {Version 1.14},
  howpublished = {\url{https://github.com/nour-rayann/egyptian-arabizi-consistency}}
}
```

## License

Data (`data/`, `figures/`) is released under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Code (`notebooks/`, `scripts/`) is released under the MIT License (see `LICENSE`).
