# Research Gap Scoring Rubric

**Scope:** affective computing, multimodal emotion recognition (MER), sentiment analysis,
multimodal learning, LLMs and MLLMs.
**Target:** top venues (NeurIPS / ICML / ICLR, ACL / EMNLP / NAACL, CVPR / ICCV / ECCV,
ACM MM, AAAI / IJCAI, IEEE TAC).

Use this rubric to decide which research gaps are worth pursuing.
To score a gap, copy [`gap-scorecard-template.md`](gap-scorecard-template.md) into `gaps/`.

---

## How to score

1. Give the gap a score from **1 to 5** on each criterion below.
   - 1, 3 and 5 are described in the table.
   - 2 and 4 are in between.
2. Multiply each score by its weight.
3. Add the results and divide by 100. This gives the **final score (1.0–5.0)**.

**Example:** scores 4, 5, 3, 4, 3, 4, 5 →
(4·20 + 5·20 + 3·15 + 4·15 + 3·10 + 4·10 + 5·10) / 100 = **4.05** → pursue.

---

## Criteria

| # | Criterion | Weight | 1 = weak | 3 = okay | 5 = strong |
|---|---|---|---|---|---|
| 1 | **Gap is real (novelty)** | 20 | Already solved in recent papers | Partly covered; existing attempts are weak or narrow | Recent work searched (see "Where to check") and nothing solid found |
| 2 | **Significance** | 20 | Few people would care | Useful to a niche | Hits a known open problem in the field (see examples below) |
| 3 | **Technical insight** | 15 | "Apply an LLM to X" | A sensible combination of known ideas | A clear new idea, or an explanation of *why* something works or fails |
| 4 | **Evaluability** | 15 | No benchmark or clear metric | Benchmarks exist but are weak or contested | Standard benchmarks, clear metrics, strong baselines with public code |
| 5 | **Timeliness / scoop risk** | 10 | Crowded; likely to be scooped | Active area, but there is room | Rising interest, few groups working on it |
| 6 | **Pilot speed** | 10 | Months before any signal | A few weeks to a first signal | A small Kaggle / Vast.ai run shows signal within ~1–2 weeks |
| 7 | **Feasibility** | 10 | Data or models unavailable | Available with effort | Public data, open models, manageable compute |
| | **Total** | **100** | | | |

---

## Decision guide

| Final score | Decision |
|---|---|
| **≥ 4.0** | **Pursue** — plan a pilot |
| **3.0 – 3.9** | **Refine** — sharpen the idea or combine it with another gap, then re-score |
| **< 3.0** | **Drop** — keep the scorecard so we don't revisit it by accident |

---

## Evidence rules

A score is only as good as its evidence. Before scoring:

- **Novelty ≥ 4** needs a written search log: the queries, where you searched,
  and the **3–5 closest papers** with one line on why each does not already fill the gap.
- **Evaluability ≥ 4** needs named benchmarks, metrics and at least one baseline with code.
- **Significance ≥ 4** needs a pointer showing others care (e.g. "future work" or
  "limitations" sections, survey open problems, challenge tracks).
- Re-check novelty right before starting experiments; this field moves fast.

---

## Domain reference

### Where to check for prior work
- **Conferences:** ACL, EMNLP, NAACL, NeurIPS, ICML, ICLR, CVPR, ICCV, ECCV, ACM MM,
  AAAI, IJCAI, ICASSP, Interspeech, ICMI
- **Journals:** IEEE Transactions on Affective Computing, Information Fusion, IEEE TPAMI, IEEE TMM
- **Preprints and indexes:** arXiv (cs.CL, cs.CV, cs.LG, cs.MM), Semantic Scholar,
  OpenAlex, Papers with Code
- Recent surveys on MER, multimodal sentiment analysis and affective MLLMs

### Common benchmarks (for Evaluability)
- **Multimodal sentiment:** CMU-MOSI, CMU-MOSEI, CH-SIMS
- **Multimodal emotion / conversation:** IEMOCAP, MELD
- **Video / facial emotion in the wild:** DFEW, MAFW
- **Challenge sets:** MER2023, MER2024
- **LLM emotional understanding:** EmoBench and similar

Check each benchmark's licence and access rules before relying on it.

### Example open problems (for Significance)
- Missing or noisy modalities at test time
- Subjective, ambiguous or noisy emotion labels; annotator disagreement
- Cross-dataset, cross-lingual and cross-cultural generalization
- MLLM emotion hallucination and weak grounding in audio/visual cues
- Explainable emotion reasoning (why a model predicts an emotion)
- Efficient fusion and adaptation of large multimodal models
- Fine-grained, open-vocabulary or compound emotions beyond fixed label sets
