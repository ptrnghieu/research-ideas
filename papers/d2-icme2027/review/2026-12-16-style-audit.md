# Style, naming, layout and figure audit — v9 (2026-12-16)

The author rated v9 at 3/10 on writing, wording, naming, layout and figures. This audit lists what is wrong, with
locations, and proposes a fix for each item. Nothing has been changed yet.

## 1. Writing and wording

| # | Problem | Where | Fix |
|---|---|---|---|
| W1 | Reads like a lab report. Sec. 5.2 is one block of seven bold run-in paragraphs, each carrying 3–6 numbers. The reader cannot see the argument for the numbers. | Sec. 5.2, 5.3, 5.4 | One claim per paragraph, opening with the claim. At most one or two key numbers in the text; the rest go to figures and tables. Cut the bold run-in heads to 3–4 per section. |
| W2 | Two review rounds have piled up defensive hedges ("indicative only", "at least partly", "although", "close to, but not identical with"). | Sec. 5.2–5.4, abstract | Keep each caveat once, at the right place (method or limitations); state results plainly. |
| W3 | The same message is repeated in the abstract, intro paragraph 3 and the contributions, with slightly different numbers. | Sec. 1 | Intro paragraph 3 gives the story without numbers; the contributions give the deliverables; the abstract gives the numbers. |
| W4 | Awkward or vague phrases: "the whole path from one cue to the model's judgement of it", "Two references frame this score", "Feeding the human rule vote-like inputs", "a smaller, fusion-specific deficit remains", "reweighting can soften but not undo". | Sec. 1, 4, 5 | Rewrite in plain, concrete terms (see the naming table below). |
| W5 | The abstract has too many numbers and three hedges; its last sentence is weak. | Abstract | Four moves: problem, method, two key results, take-away. About 120 words, at most two numbers. |
| W6 | The method is prose-only. H, R, M and the Shapley split are defined in running text, with no displayed equation to refer back to. | Sec. 4 | Two or three numbered equations (score; decomposition), so the results can cite Eq. (2) instead of re-explaining. |

## 2. Naming (inconsistent across text, tables and figures)

| Concept | Variants now in use | Proposal (one name everywhere) |
|---|---|---|
| The gap component from single-cue judgements | perception part / perception component / single-cue judgement / perception | **perception gap** (text and figures) |
| The gap component from combining | combination part / combination component / fusion deficit / integration discrepancy | **combination gap**; "integration discrepancy" only for the JSD test, renamed **rule-fit discrepancy** |
| Log-linear rule fitted on people | human rule / rule fitted to people / people's rule | **human pooling rule** |
| Leave-one-out human score | human ceiling (old) / human reference / human leave-one-out reference | **human reference** |
| Conditions | voice-only / A / \cond{a} / face-only / V / audio-visual / AV / both cues | Small caps A, V, AV after the first definition; "voice + face" in figures |
| Models | Qwen2.5-Omni-7B / Qwen2.5-Omni / Qwen2.5; MiniCPM-o 4.5 / MiniCPM 4.5; Baichuan-Omni-1.5 / Baichuan-1.5 / Baichuan | Full name once in Sec. 3. Afterwards **Qwen2.5-Omni, MiniCPM-o 4.5, MiniCPM-o 2.6, Baichuan-Omni** in text, tables and every figure |
| Datasets | consistent | keep |

## 3. Layout

| # | Problem | Fix |
|---|---|---|
| L1 | Four full-width floats (Table 1, Figs. 2–4) on pages 4–5 cut the text into short runs. Figures are separated from the paragraphs that cite them. | Three full-width floats at most. Merge Fig. 2 and Fig. 4a into one "where the gap comes from" figure (decomposition + voice/face split). Move Fig. 4b (per-emotion heat map) to a single-column figure or drop it. |
| L2 | Table 1 has two header rows and a heavy pink fill on 21 of 36 cells; the eye cannot find the message. | Keep only one marker: bold the human reference; mark below-base-rate cells with a light grey fill or a dagger. Shorten the column groups. |
| L3 | Sec. 5.2 runs over 1.5 columns with no subheading; Sec. 5.4 is a single dense paragraph. | Split Sec. 5 into four subsections matching the four claims: diverge → where the gap comes from → is combination human-like → can perception be fixed. Fold Sec. 5.4 into a short "Robustness" paragraph plus a table footnote. |
| L4 | Fig. 1 is a generic flow chart. It does not show H, R and M, which the whole paper uses. | Redraw Fig. 1 to show the three predictors (H, R, M) and the two gaps between them, so Fig. 1 explains the method. |

## 4. Figures

| # | Problem | Where | Fix |
|---|---|---|---|
| F1 | Effective font sizes vary from about 9 pt (Fig. 1) to about 4 pt (Fig. 4b cell values and rotated labels). | all | Draw every figure at its final printed width (3.4 in single column, 7.1 in double), with 7–8 pt text throughout. |
| F2 | Red means both "model" (Fig. 3) and "perception gap" (Figs. 2, 4); light blue appears only in Fig. 3b. | Figs. 2–4 | One colour per concept, used everywhere: people = blue, perception gap = red, combination gap = green, model answer = dark grey/black. |
| F3 | Fig. 2 legend says "part" while the text says "component"; diamonds for the total are easy to miss. | Fig. 2 | Stacked or side-by-side bars with the total as a clear outline bar; same terms as the text. |
| F4 | Fig. 3a has 9 y-ticks and tiny bar labels; 3c has a quoted, two-line y-label and lines that overlap at σ = 8. | Fig. 3 | Fewer ticks; direct labels; y-axis label "Share of 'Neutral' answers"; offset markers. |
| F5 | Fig. 4a dataset labels collide with the bars; 4b has 21 rotated columns and abbreviations such as "Surpr.". | Fig. 4 | If kept: a horizontal layout with full emotion names, a colour bar, and no cell values (or only the max per row). |

## Status

Implemented in v10 (2026-12-16): full rewrite of the text with one naming scheme, numbered equations, four-claim results, a lighter Table 1, and all figures redrawn at print size (Fig. 1 now shows H, R, M; Figs. 2 and 4a merged; the emotion heat map became a single-column dot plot). Same results and numbers as v9.
