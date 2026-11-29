# Human ranges and the checker

Load this file when running `scripts/textstats.py` or `scripts/overlap.py`, when a countable feature (sentence length, dashes, connectives, hedges, lists) needs a human reference, or when choosing the numbers of a voice. It assumes SKILL.md is loaded. What each pattern is and how to fix it is in llm-tells.md, sentences.md and words-and-phrases.md. How to pick a voice is in voices.md.

## The points that matter most

1. The checker is a secondary tool. It does not separate a good text from a bad one. On texts kept out of its ranges, the human abstracts and introductions of three papers fell outside the band on 4, 8 and 10 of 34 to 35 metrics, and model drafts written from the same facts on 3 to 6. A text can sit inside every band and still have no argument. [textstats validation]
2. It is useful for two things: formatting habits (dashes as clause glue, lists and bold where prose belongs, staged contrasts, clusters of flag words) and over-correction (no connective, no short sentence, no semicolon, no hedge). Read it for those, never as a score to optimise. In one skill benchmark a concise-only skill scored 95 on a deterministic lint and 3.3 with blind judges, because it dropped the caveats that mattered. [slopkit]
3. Run it on public text of 500 words or more. Never on an abstract alone, and not on internal text. With a paper genre, a text under 300 words gets counts and no marks.
4. The band is the 10th to 90th percentile of human files, so a typical human text is outside it on about 1 two-sided metric in 5. Flag words and staged contrasts are one-sided: only a high value is marked, and they are counted apart as one-sided flags.
5. Aim inside the human range, not at zero and not at the median of every metric at once. A text with no dash, no connective, no long sentence and no hedge is as marked as the opposite. [Best-Paper skill]
6. Fix in this order: the point and the story, then paragraphs, then sentences, then words. A flag on a text that already reads well is usually not a reason to edit. [slopkit] [Best-Paper skill]
7. Compare with the genre and the length of the text (section 3). The ranges describe good pre-2023 academic writing and 2021–2022 READMEs. They do not describe web pages, internal reports or chat answers.
8. Flag-word rates have no sense check ("robust", "challenge", "across" fire in normal technical text). Read the matched terms before concluding anything. [textstats validation]

## Contents

1. What the checker is for
2. The corpus
3. How to run the checker
4. How to read each group of metrics
5. Ranges: `paper` (abstract and introduction)
6. Ranges: `paper_body` (whole bodies)
7. Ranges: `paper_body_500` (short body passages)
8. Ranges: `readme`
9. Genres without a range
10. The exemplar groups side by side
11. What to do with a flagged metric

## 1. What the checker is for

A human-sounding text is not one with zero counts. It is one whose counts fall where good human writers fall, for that genre and that voice. LLM prose drifts to the average of everything at once: medium sentences of even length, connectives at the start of sentences, a trailing ", -ing" clause, a dash. Pushing one metric to zero creates the opposite tell: no connectives gives choppy prose, merging every short sentence gives trailing ", making ..." clauses, short pivot sentences everywhere give a blog tone. [Best-Paper skill]

The checker cannot see what makes a text good: whether it selects, argues, turns at the right point and says its idea plainly once. Human originals and model drafts of the same content land on similar tallies, and the human texts often score worse. Good writers have individual habits (a dash-heavy abstract, many semicolons, short paragraphs) that a band of averages marks, and a fluent model draft lands near the averages without trying. [textstats validation] [interpretation]

So the numbers have three uses:
- After drafting, as signals of two kinds of problem: a formatting habit (a `>` on dashes, lists, bold, contrast shapes or flag words) or over-correction (a `<` on connectives, short sentences, semicolons, parentheses or hedges, in a text that also reads choppy). Section 11 says what to do.
- Before drafting, as the settings of a chosen voice (section 10).
- When comparing two drafts of the same text: the specific marks, not a single score.

They are never a target. A memorable draft that is slightly off the statistics beats a statistically average one. When fixing a flag, keep the short pivot sentence, the cause sentence and the handle in the title. [Best-Paper skill]

## 2. The corpus

The ranges in `scripts/human_ranges.json` were built on 2026-11-29 from four sets of human text. [textstats validation]

| Genre key | Files | What |
|---|---|---|
| `paper` | 72 | abstract and introduction of 72 pre-2023 vision, learning and robotics papers; texts of about 560 to 1190 words |
| `paper_body` | 72 | the bodies (Introduction to References) of the same 72 papers; typically 3700 to 5900 words |
| `paper_body_500` | 490 | the `paper_body` files cut into runs of consecutive paragraphs of at least 500 words |
| `readme` | 22 | READMEs as of 2021-05 to 2022-06: ripgrep, fzf, jq, requests, htmx, tldr, zoxide, fd, bat, redis, einops, tinygrad, pandoc, black, xsv, delta, just, exa, age, minGPT, CLIP, detectron2 |

The 72 papers are 37 of the 38 exemplar papers in exemplars-laptev.md and exemplars-papers.md and 35 further papers by the same or comparable senior authors. The missing exemplar is Kanazawa 2018 CMR, because its extracted text has no detectable Introduction heading. The 35 further papers were read and not kept as exemplars, for reasons such as a voice already covered, long sentences or promotional wording. One is a deliberate negative example with LLM-like vocabulary. They stay in the ranges. So the ranges describe good academic writing by strong authors, not only the best of it. [E1 corpus] [E2 corpus] [E3 corpus] [textstats validation]

Three further papers and two further READMEs were kept out of the ranges, so that the checker can be tried on human text it has not seen (sections 1 and 9).

Extraction and cleaning: `pdftotext -layout` was run on each half of the page for two-column papers so that the text comes out in reading order. Captions, footnotes, display equations, headings and short lines were removed, citations stripped, and paragraphs split at indentation. The abstract was cut from the "Abstract" line to the Introduction heading. Abstracts outside 60 to 450 words were dropped and the introduction kept. The PDF text keeps no list markers, bold or headings, so the paper genres have no band for the markdown metrics: a zero band there would describe the extraction, not the papers. [textstats validation]

Known noise: in auto-extracted two-column text some sentences carry caption fragments (4 of 20 sampled sentences). This nudges the sentence-length and triad ranges. Paragraph counts are unreliable for single-column papers without indentation. With 22 files, the README p10 and p90 are rough, and READMEs differ hugely in length and purpose. [textstats validation]

## 3. How to run the checker

The checker is `scripts/textstats.py`, Python 3 standard library only. Its docstring defines every metric.

```bash
python3 ~/.claude/skills/writing/scripts/textstats.py FILE                    # one headline row
python3 ~/.claude/skills/writing/scripts/textstats.py FILE --genre paper      # every metric against the human band
python3 ~/.claude/skills/writing/scripts/textstats.py FILE --genre paper --show   # plus the words and sentences behind each ">"
python3 ~/.claude/skills/writing/scripts/textstats.py DRAFT_A.md DRAFT_B.md --genre readme   # compare drafts side by side
python3 ~/.claude/skills/writing/scripts/textstats.py FILE --sentences        # every sentence with its detector tags
python3 ~/.claude/skills/writing/scripts/textstats.py FILE --json             # all numbers, matched flag terms, range marks
python3 ~/.claude/skills/writing/scripts/textstats.py FILE --full             # every metric, no ranges
```

With `--genre` and no `--ranges`, the `human_ranges.json` next to the script is used. The genre keys:

| Key | For | Not for |
|---|---|---|
| `paper` | an abstract plus introduction, or an introduction of 500 words or more | an abstract alone: under 300 words the checker prints counts without marks |
| `paper_body` | a whole paper body, about 3000 words or more | anything shorter: rare events (a triad, a dash) have a non-zero p10 in long texts |
| `paper_body_500` | one body section or passage under about 1000 words: related work, a method section, a results passage | a whole body |
| `readme` | a README or a docs page; the markdown, punctuation and flag-word rows of a project page or a blog explainer (section 9) | |
| none | reports and chat answers: no checker run (section 9) | |

Reading the output:
- Each cell is `value mark`: `.` inside the human p10–p90 band, `<` below, `>` above. A metric marked `(1-sided)` is never marked `<`.
- The last line per file reads "N of M two-sided metrics outside the human 10th-90th percentile band; K one-sided flags" and names the flags. Expect N near M/5. Compare N, K and the specific marks between drafts. Do not expect zero.
- Two-sided: every metric except the size counts (words, sentences, paragraphs) and the one-sided ones. One-sided flags: `llm_style_per_k`, `llm_glue_per_k`, `intensifier_per_k`, `filler_per_k`, `signpost_per_k`, `claude_per_k`, `notxy_per_k`, `colon_reveal`, `question_answer`. The five raw contrast counts (`not_only_but`, `not_just`, `isnt_its`, `rather_than_merely`, `less_about`) are marked one-sided and counted only through `notxy_per_k`.
- In the paper genres the markdown rows print a count with no band and no mark.
- Input must have blank lines between paragraphs. Otherwise the whole file is one paragraph. Code, tables, URLs, inline math and citations are removed before counting.
- `--show` (with `--genre`) prints, after the table, what lies behind each `>` mark: for a flag-word group the matched words with their counts, and for `participle_tail_share`, `triad_per_k` and the contrast family each matched sentence by its first 12 words, after its tag. Use it to find the passage without reading the script.
- `--sentences` shows each sentence with tags such as `PART:enabling`, `CONN:additive`, `TRIAD:a | b | c`, `NOT_ONLY`, `PASSIVE`. Use it to find the sentences behind a flag.
- `--json` lists the matched flag terms per group. Read them before acting on a flag-word rate.
- A `<` on punctuation, connectives or the spread of sentence length is worth a look only when the text also reads choppy. Marks that follow from the card's rules or from the chosen voice (few colons, few sentence-initial connectives, a low "we" rate, short words, fewer passives) are left alone.

Copied wording has its own tool, with two uses only: a draft against an exemplar file, to catch a copied model sentence, and public prose against its notes or fact sheet. `scripts/overlap.py` lists every run of 8 or more words that the draft shares with a reference, longest first, with the file it came from. Numbers, timestamps, paths, flags and code do not count toward a run. Stock academic phrases ("in this paper we show that", "to the best of our knowledge") are exempt, and their list is one tuple at the top of the script. A hit is a place to look. Rewrite it only when the sentence was lifted as prose (argument, description, framing), because a plain statement of fact, a definition, a standard technical statement or a name may match its source word for word. The tool is not run on internal text, where exact reuse of metric definitions, log lines and identifiers is correct.

```bash
python3 ~/.claude/skills/writing/scripts/overlap.py DRAFT.md NOTES.md ~/.claude/skills/writing/references/exemplars-papers.md
```

## 4. How to read each group of metrics

| Group | Metrics | What a value outside the band usually means |
|---|---|---|
| Size and rhythm | `sent_len_*`, `share_lt10`, `share_gt35`, `longest_similar_run`, `para_len_*` | Low std or cv, few short and few long sentences, a long run of similar lengths: uniform rhythm. In corpora that mix registers this is a replicated machine marker (median cv 0.40–0.44 for three instruction-tuned models against 0.65 for matched human text, HAP-E). In papers the human median is itself 0.42–0.48 (`paper` 0.42, `paper_body_500` 0.45, `paper_body` 0.48), so low variation is not a marker of a paper. Mean length alone says little. [avoid-ai-writing; Reinhart 2025] |
| Punctuation | `em_dash_per_k`, `en_dash_spaced_per_k`, `hyphen_dash_per_k`, `dash_total_per_k`, `semicolon_per_k`, `colon_per_k`, `paren_per_k`, `question_per_k`, `exclamation_per_k` | High dashes: dashes used as default clause glue. Zero semicolons, colons and parentheses in a long text: flat punctuation, also off the human range. |
| Sentence shapes | `participle_tail_share`, `connective_start_share`, `conn_<group>_per_k`, `connective_any_per_k` | High participle share: facts merged with ", making ..." tails (human papers: about 1 sentence in 40). High additive connective starts: "Moreover, ... Furthermore, ..." chains. Very few connectives in either unit: choppy prose, often from over-correction. |
| Contrast family (1-sided) | `notxy_per_k` (sum of "not only ... but", "not just", "It's not X. It's Y", "rather than merely", "less about ... more about", colon reveal, short question plus answer), `colon_reveal`, `question_answer` | Staged contrast and reveal. Most of these are 0 in human papers; "not just" also occurs in normal human use. A low count is never a fault. |
| Coordination | `triad_per_k`, `list4_per_k` | Lists of three by reflex. Human papers have triads too (median about 1 per 1000 words), so read the rate, not the presence. |
| Flag words | `llm_style_per_k`, `llm_glue_per_k`, `intensifier_per_k`, `hedge_per_k`, `filler_per_k`, `signpost_per_k`, `claude_per_k` | Word lists from 2023–2026 studies and practitioner lists (`llm-word-lists.md`). No part-of-speech or sense check. All are one-sided except `hedge_per_k`, where both a stack and an absence of hedges matter. |
| Markdown | `headers_per_k`, `bullet_item_share`, `bullet_word_share`, `bold_per_k`, `bold_leadin_share`, `emoji`, `tables`, `code_blocks`, `images` | Lists and bold where prose was needed. No band in the paper genres (section 2). |
| Other | `passive_share`, `we_per_k`, `i_per_k`, `nominal_per_k`, `mean_word_len`, `ttr500` | Few passives, few self-mentions, many nominalisations: the noun-heavy instruction-tuned register. |

Connectives come in two units, and both matter. Anywhere in the sentence, `connective_any_per_k` counts 29 discourse markers (however, moreover, thus, instead, for example, in fact, rather and 22 more, listed in the checker's docstring): human papers have about 6 per 1000 words (median 6.0, p10–p90 3.2–11.4 in `paper` and 4.2–8.2 in `paper_body`). At the start of a sentence, the checker reports the count per 1000 words for each of five groups (`conn_<group>_per_k`) and as a share of sentences (`connective_start_share`, median 0.087 in `paper` and 0.077 in `paper_body`). The five group rates add up to about 3 to 4 per 1000 words: median 3.9 (p10–p90 1.4–8.9) in `paper` and 3.4 (2.2–5.4) in `paper_body`. The sentence-start list includes words the other leaves out ("but", "yet", "also,"), so the two rates do not add up. [textstats validation]

Measured LLM values, with their scope. Use them to judge direction and size, not as exact targets. Most compare one model family on one genre.

| Feature | LLM value | Human value | Source and scope |
|---|---|---|---|
| Sentence-length spread | lower std, fewer sentences under 11 and over 34 words, smaller differences between neighbours | higher | [Desaire 2023]: GPT-3.5 against 64 human Science Perspectives articles; mean length was not a useful discriminator |
| Paragraph length | fewer sentences and words per paragraph | more | [Desaire 2023]: same scope; the strongest feature in that study |
| Trailing ", -ing" clause | 32% of sentences in typical AI paper drafts | 8% in award-paper abstracts and introductions; about 1 sentence in 40 in the reference corpus | [Best-Paper skill]: 55 CVPR/ICCV/NeurIPS award papers 2021–2025; its regex is broader than textstats (textstats `paper` median 2.4%) |
| Present participial clauses | 2 to 5 times the human rate; GPT-4o 5.3 times | 1 | [Reinhart 2025]: 500-word continuations across registers, GPT-4o, GPT-4o Mini, Llama 3 Instruct |
| Nominalisations | 1.5 to 2.1 times the human rate | 1 | [Reinhart 2025]: same scope |
| Agentless passive | about half the human rate (GPT-4o) | 1 | [Reinhart 2025]: same scope |
| Connectives | AI drafts exceed the award-paper range (median 0.9, p90 1.4 per 100 words in introductions) | in range | [Best-Paper skill]: same scope as above |
| Additive glue words | "additionally", "furthermore", "highlight", "potential", "crucial" among the most overused | base rate | [Juzek 2026]: PubMed abstract continuations, six open model families, instruct against base |
| Contrastive and causal words | fewer "but", "however", "although", "because" | more | [Desaire 2023]: GPT-3.5 |
| Em dash | Claude Opus 4.6 9.09, Sonnet 4 8.29, Haiku 3.5 7.51 per 1000 words; 0.19, 1.31, 0.18 when told to avoid markdown | mean 3.23, range 0.33–17.12 across writers | [Freeburg 2026]: essays on everyday topics, about 10,000 words per model, 8 human essays |
| "Not X but Y" | Claude models 7.8 per 10,000 words in academic abstracts, 33.5 in oratory | 3.6 in abstracts (difference not significant), 14.9 in oratory | [Boggia 2026]: Claude Haiku, Sonnet, Opus; neutral genre prompts |
| Tricolon | 7.13 per document | 3.73 per document (expert essays) | [Saying More 2026]: 1,500-word argumentative essays; GPT-5.1, DeepSeek-V3.2, Claude Sonnet 4.6, Gemini 2.5 Pro against 75 expert essays |
| Rhetorical questions | 2.28 per document | 5.55 per document | [Saying More 2026]: same scope |
| Performed hesitancy | density 0.114 | 0.057 | [Saying More 2026]: same scope |
| Hedges | 7.46 per 1000 words | 21.25 per 1000 words | [Jiang & Hyland 2026]: ChatGPT-4 against British A-level student essays (a novice baseline) |
| Self-mention ("I", "me", "my") | 0.08 per 1000 words | 3.20 per 1000 words | [Jiang & Hyland 2026]: same scope |
| Rare style words | 10 to 160 times the human rate ("tapestry" 155 times for GPT-4o) | 1 | [Kobak 2025]: 15 million biomedical abstracts; [Reinhart 2025]: Table 1 |
| Lists and bold | reward models prefer structured answers in 89.5% of comparisons; Claude uses less bold and fewer headers than GPT-4o | prose where prose fits | [Bharadwaj 2026]; [Sun 2025] |
| Lexical diversity | GPT-4 equal to or higher than humans | | [Herbold 2023]: essays; a weak, shifting marker |
| Word length | longer words in 7 open models | | [Nieth 2026]: open instruction-tuned models, five registers; mixed in older studies |

Known weak detectors (precision checked by eye on random samples of 20 hits from the human corpus): sentence split 40 of 40 boundaries right. The split before a sentence that opens with a lowercase word ("ripgrep chooses ...") was checked on every boundary it adds in 27 short texts (model drafts and human originals), 22 READMEs and 149 paper texts: 54 right, 0 wrong, and 364 inside extraction noise of the paper PDFs (footnotes, caption fragments), where no split is right. Participle tail about 90% (misses tails without a comma and past-participle tails); connective start 20 of 20; triad about 75 to 80% (false hits on comma appositives and four-item lists with a lost comma); "not only ... but" 14 of 14; "not just" 9 of 9 lexically right, all ordinary human uses, so a count above 0 is not by itself a tell; colon reveal would fire on a human "One reason: ...". Passive voice is a regex (adjectival "is based" counts). Nominalisations are suffix counts ("element", "environment" count). `ttr500` is None under 500 words and depends on length. Emoji counts include symbols such as check marks. [textstats validation]

## 5. Ranges: `paper` (abstract and introduction)

72 files. Use for an abstract plus introduction, or an introduction of 500 words or more. Not for an abstract alone. No band for the markdown metrics (section 2). Median and p10–p90 over the human files. [textstats validation]

| Metric | Median | p10–p90 | LLM reference |
|---|---|---|---|
| words | 846.5 | 564.2–1189.0 |  |
| sentences | 38.0 | 23.2–52.8 |  |
| paragraphs | 6.0 | 2.0–10.0 |  |
| sent_len_mean | 22.8 | 18.7–27.5 | not a useful discriminator [Desaire 2023] |
| sent_len_median | 22.0 | 18.0–25.9 |  |
| sent_len_std | 9.1 | 7.1–13.2 | lower in LLM text [Desaire 2023] |
| sent_len_cv | 0.416 | 0.323–0.537 | lower in LLM text [Desaire 2023] |
| share_lt10 | 0.072 | 0.022–0.136 | fewer in LLM text [Desaire 2023] |
| share_gt35 | 0.08 | 0.023–0.228 | fewer in LLM text [Desaire 2023] |
| longest_similar_run | 3.0 | 2.0–4.0 | neighbours more alike in LLM text [Desaire 2023] |
| para_len_mean | 6.2 | 4.2–13.5 | shorter in LLM text [Desaire 2023] |
| para_len_std | 2.6 | 1.4–8.4 |  |
| em_dash_per_k | 0 | 0–1.3 | Claude models, essays: 7.5 to 9.1; human essays 3.2 [Freeburg 2026] |
| en_dash_spaced_per_k | 0 | 0–1.2 |  |
| hyphen_dash_per_k | 0 | 0–0 |  |
| dash_total_per_k | 0 | 0–2.6 |  |
| semicolon_per_k | 0 | 0–4.3 | more in human text [Desaire 2023] |
| colon_per_k | 2.5 | 0.083–5.6 | more in human text [Desaire 2023] |
| paren_per_k | 7.7 | 2.0–17.5 | more in human text [Desaire 2023] |
| question_per_k | 0 | 0–2.3 | rhetorical questions 2.3 vs 5.6 per essay [Saying More 2026] |
| exclamation_per_k | 0 | 0–0 |  |
| participle_tail_share | 0.024 | 0–0.11 | AI drafts 32% vs award papers 8% [Best-Paper skill]; GPT-4o 5.3x human [Reinhart 2025] |
| connective_start_share | 0.087 | 0.032–0.194 | AI drafts above the award range [Best-Paper skill] |
| conn_additive_per_k | 0.94 | 0–2.3 | additionally, furthermore overused [Juzek 2026] |
| conn_contrastive_per_k | 1.3 | 0–4.1 | but, however, although more in human text [Desaire 2023] |
| conn_causal_per_k | 0 | 0–1.7 |  |
| conn_emphasis_per_k | 0.345 | 0–2.7 |  |
| conn_summary_per_k | 0 | 0–0.938 |  |
| connective_any_per_k | 6.0 | 3.2–11.4 |  |
| colon_reveal (1-sided) | 0 | 0–0 |  |
| question_answer (1-sided) | 0 | 0–0 |  |
| notxy_per_k (1-sided) | 0 | 0–1.1 | Claude 7.8 vs human 3.6 per 10k words, abstracts [Boggia 2026] |
| triad_per_k | 1.3 | 0–3.6 | tricolon 7.1 vs 3.7 per essay [Saying More 2026] |
| list4_per_k | 0 | 0–2.0 |  |
| llm_style_per_k (1-sided) | 5.3 | 1.4–10.1 | rare style words 10 to 160x human [Kobak 2025; Reinhart 2025] |
| intensifier_per_k (1-sided) | 5.3 | 1.9–12.1 | certainty boosters dominate [Jiang & Hyland 2026] |
| hedge_per_k | 5.1 | 0.861–10.2 | ChatGPT-4 7.5 vs students 21.3 per 1000 [Jiang & Hyland 2026] |
| filler_per_k (1-sided) | 1.7 | 0–4.4 |  |
| signpost_per_k (1-sided) | 1.7 | 0–3.4 |  |
| claude_per_k (1-sided) | 0 | 0–0 |  |
| llm_glue_per_k (1-sided) | 6.8 | 3.1–11.0 | frequent glue words rising in 2025-26 models [Juzek 2026] |
| passive_share | 0.165 | 0.089–0.346 | GPT-4o agentless passive about 0.5x human [Reinhart 2025] |
| we_per_k | 23.7 | 14.9–37.1 | self-mention 0.08 vs 3.20 per 1000 [Jiang & Hyland 2026] |
| i_per_k | 0 | 0–0.972 | self-mention 0.08 vs 3.20 per 1000 [Jiang & Hyland 2026] |
| nominal_per_k | 58.4 | 35.2–76.1 | 1.5 to 2.1x human [Reinhart 2025] |
| mean_word_len | 5.4 | 5.0–5.8 | longer in 7 open models; weak marker [Nieth 2026] |
| ttr500 | 0.497 | 0.446–0.548 | GPT-4 equal or higher; weak marker [Herbold 2023] |

## 6. Ranges: `paper_body` (whole bodies)

72 files, typically 3700 to 5900 words. Use only for a whole paper body. Rare events (a triad, a dash) have a non-zero p10 in long texts, so a short text compared with these ranges is flagged for the wrong reason. No band for the markdown metrics. [textstats validation]

| Metric | Median | p10–p90 | LLM reference |
|---|---|---|---|
| words | 4471.5 | 3703.6–5907.4 |  |
| sentences | 198.0 | 163.2–311.4 |  |
| paragraphs | 37.0 | 10.0–57.4 |  |
| sent_len_mean | 21.5 | 18.6–25.2 | not a useful discriminator [Desaire 2023] |
| sent_len_median | 20.0 | 17.1–23.0 |  |
| sent_len_std | 10.4 | 8.7–13.0 | lower in LLM text [Desaire 2023] |
| sent_len_cv | 0.478 | 0.422–0.559 | lower in LLM text [Desaire 2023] |
| share_lt10 | 0.089 | 0.041–0.13 | fewer in LLM text [Desaire 2023] |
| share_gt35 | 0.089 | 0.042–0.172 | fewer in LLM text [Desaire 2023] |
| longest_similar_run | 5.0 | 4.0–6.0 | neighbours more alike in LLM text [Desaire 2023] |
| para_len_mean | 5.7 | 4.1–19.3 | shorter in LLM text [Desaire 2023] |
| para_len_std | 3.7 | 2.2–19.7 |  |
| em_dash_per_k | 0 | 0–0.876 | Claude models, essays: 7.5 to 9.1; human essays 3.2 [Freeburg 2026] |
| en_dash_spaced_per_k | 0 | 0–0.8 |  |
| hyphen_dash_per_k | 0 | 0–0.21 |  |
| dash_total_per_k | 0.24 | 0–1.4 |  |
| semicolon_per_k | 0.965 | 0–3.2 | more in human text [Desaire 2023] |
| colon_per_k | 2.5 | 1.3–4.9 | more in human text [Desaire 2023] |
| paren_per_k | 13.1 | 7.7–20.3 | more in human text [Desaire 2023] |
| question_per_k | 0.23 | 0–0.948 | rhetorical questions 2.3 vs 5.6 per essay [Saying More 2026] |
| exclamation_per_k | 0 | 0–0 |  |
| participle_tail_share | 0.023 | 0.005–0.047 | AI drafts 32% vs award papers 8% [Best-Paper skill]; GPT-4o 5.3x human [Reinhart 2025] |
| connective_start_share | 0.077 | 0.044–0.123 | AI drafts above the award range [Best-Paper skill] |
| conn_additive_per_k | 0.71 | 0.241–1.6 | additionally, furthermore overused [Juzek 2026] |
| conn_contrastive_per_k | 1.3 | 0.44–2.6 | but, however, although more in human text [Desaire 2023] |
| conn_causal_per_k | 0.545 | 0–1.3 |  |
| conn_emphasis_per_k | 0.65 | 0–1.4 |  |
| conn_summary_per_k | 0 | 0–0.44 |  |
| connective_any_per_k | 6.0 | 4.2–8.2 |  |
| colon_reveal (1-sided) | 0 | 0–0 |  |
| question_answer (1-sided) | 0 | 0–1.0 |  |
| notxy_per_k (1-sided) | 0.175 | 0–0.479 | Claude 7.8 vs human 3.6 per 10k words, abstracts [Boggia 2026] |
| triad_per_k | 1.2 | 0.412–2.2 | tricolon 7.1 vs 3.7 per essay [Saying More 2026] |
| list4_per_k | 0.235 | 0–0.768 |  |
| llm_style_per_k (1-sided) | 3.2 | 1.4–5.3 | rare style words 10 to 160x human [Kobak 2025; Reinhart 2025] |
| intensifier_per_k (1-sided) | 3.4 | 1.6–5.4 | certainty boosters dominate [Jiang & Hyland 2026] |
| hedge_per_k | 3.9 | 1.5–7.4 | ChatGPT-4 7.5 vs students 21.3 per 1000 [Jiang & Hyland 2026] |
| filler_per_k (1-sided) | 1.3 | 0.512–2.9 |  |
| signpost_per_k (1-sided) | 1.2 | 0.51–2.2 |  |
| claude_per_k (1-sided) | 0 | 0–0.355 |  |
| llm_glue_per_k (1-sided) | 5.2 | 3.8–7.6 | frequent glue words rising in 2025-26 models [Juzek 2026] |
| passive_share | 0.221 | 0.146–0.301 | GPT-4o agentless passive about 0.5x human [Reinhart 2025] |
| we_per_k | 25.4 | 16.1–33.8 | self-mention 0.08 vs 3.20 per 1000 [Jiang & Hyland 2026] |
| i_per_k | 0 | 0–0.629 | self-mention 0.08 vs 3.20 per 1000 [Jiang & Hyland 2026] |
| nominal_per_k | 48.2 | 35.9–62.7 | 1.5 to 2.1x human [Reinhart 2025] |
| mean_word_len | 5.1 | 4.9–5.3 | longer in 7 open models; weak marker [Nieth 2026] |
| ttr500 | 0.509 | 0.47–0.551 | GPT-4 equal or higher; weak marker [Herbold 2023] |

## 7. Ranges: `paper_body_500` (short body passages)

490 windows of at least 500 words. Use for any body passage under about 1000 words: one section, related work, a results passage. A heading in the passage is not marked, because the markdown metrics have no band here. [textstats validation]

| Metric | Median | p10–p90 | LLM reference |
|---|---|---|---|
| words | 556.5 | 504.0–825.8 |  |
| sentences | 27.0 | 21.0–39.1 |  |
| paragraphs | 5.0 | 2.0–7.0 |  |
| sent_len_mean | 21.5 | 17.6–26.1 | not a useful discriminator [Desaire 2023] |
| sent_len_median | 20.0 | 16.0–25.0 |  |
| sent_len_std | 9.5 | 7.0–13.5 | lower in LLM text [Desaire 2023] |
| sent_len_cv | 0.448 | 0.353–0.585 | lower in LLM text [Desaire 2023] |
| share_lt10 | 0.079 | 0–0.182 | fewer in LLM text [Desaire 2023] |
| share_gt35 | 0.08 | 0–0.2 | fewer in LLM text [Desaire 2023] |
| longest_similar_run | 3.0 | 2.0–5.0 | neighbours more alike in LLM text [Desaire 2023] |
| para_len_mean | 5.5 | 3.5–15.0 | shorter in LLM text [Desaire 2023] |
| para_len_std | 2.3 | 0.96–6.2 |  |
| em_dash_per_k | 0 | 0–0 | Claude models, essays: 7.5 to 9.1; human essays 3.2 [Freeburg 2026] |
| en_dash_spaced_per_k | 0 | 0–0 |  |
| hyphen_dash_per_k | 0 | 0–0 |  |
| dash_total_per_k | 0 | 0–1.8 |  |
| semicolon_per_k | 0 | 0–4.7 | more in human text [Desaire 2023] |
| colon_per_k | 1.9 | 0–6.9 | more in human text [Desaire 2023] |
| paren_per_k | 12.1 | 3.7–25.8 | more in human text [Desaire 2023] |
| question_per_k | 0 | 0–1.9 | rhetorical questions 2.3 vs 5.6 per essay [Saying More 2026] |
| exclamation_per_k | 0 | 0–0 |  |
| participle_tail_share | 0 | 0–0.077 | AI drafts 32% vs award papers 8% [Best-Paper skill]; GPT-4o 5.3x human [Reinhart 2025] |
| connective_start_share | 0.074 | 0–0.172 | AI drafts above the award range [Best-Paper skill] |
| conn_additive_per_k | 0 | 0–2.0 | additionally, furthermore overused [Juzek 2026] |
| conn_contrastive_per_k | 1.1 | 0–3.8 | but, however, although more in human text [Desaire 2023] |
| conn_causal_per_k | 0 | 0–1.9 |  |
| conn_emphasis_per_k | 0 | 0–1.9 |  |
| conn_summary_per_k | 0 | 0–0 |  |
| connective_any_per_k | 5.7 | 1.8–11.4 |  |
| colon_reveal (1-sided) | 0 | 0–0 |  |
| question_answer (1-sided) | 0 | 0–0 |  |
| notxy_per_k (1-sided) | 0 | 0–0.741 | Claude 7.8 vs human 3.6 per 10k words, abstracts [Boggia 2026] |
| triad_per_k | 0.5 | 0–3.7 | tricolon 7.1 vs 3.7 per essay [Saying More 2026] |
| list4_per_k | 0 | 0–1.6 |  |
| llm_style_per_k (1-sided) | 2.0 | 0–7.6 | rare style words 10 to 160x human [Kobak 2025; Reinhart 2025] |
| intensifier_per_k (1-sided) | 2.2 | 0–7.7 | certainty boosters dominate [Jiang & Hyland 2026] |
| hedge_per_k | 3.4 | 0–9.6 | ChatGPT-4 7.5 vs students 21.3 per 1000 [Jiang & Hyland 2026] |
| filler_per_k (1-sided) | 1.5 | 0–3.8 |  |
| signpost_per_k (1-sided) | 1.0 | 0–3.5 |  |
| claude_per_k (1-sided) | 0 | 0–0 |  |
| llm_glue_per_k (1-sided) | 5.2 | 1.4–10.5 | frequent glue words rising in 2025-26 models [Juzek 2026] |
| passive_share | 0.213 | 0.097–0.364 | GPT-4o agentless passive about 0.5x human [Reinhart 2025] |
| we_per_k | 23.6 | 10.0–39.6 | self-mention 0.08 vs 3.20 per 1000 [Jiang & Hyland 2026] |
| i_per_k | 0 | 0–1.4 | self-mention 0.08 vs 3.20 per 1000 [Jiang & Hyland 2026] |
| nominal_per_k | 47.9 | 28.8–70.3 | 1.5 to 2.1x human [Reinhart 2025] |
| mean_word_len | 5.0 | 4.7–5.5 | longer in 7 open models; weak marker [Nieth 2026] |
| ttr500 | 0.484 | 0.434–0.533 | GPT-4 equal or higher; weak marker [Herbold 2023] |

## 8. Ranges: `readme`

22 files. Use for READMEs and docs pages. The LLM reference column is filled only where the study evidence applies to formatted technical prose. [textstats validation]

| Metric | Median | p10–p90 | LLM reference |
|---|---|---|---|
| words | 686.0 | 314.2–2801.6 |  |
| sentences | 66.5 | 23.4–186.7 |  |
| paragraphs | 27.0 | 8.2–99.6 |  |
| sent_len_mean | 12.1 | 9.3–16.5 |  |
| sent_len_median | 11.2 | 8.0–15.0 |  |
| sent_len_std | 6.8 | 5.5–7.8 |  |
| sent_len_cv | 0.542 | 0.443–0.869 |  |
| share_lt10 | 0.42 | 0.212–0.623 |  |
| share_gt35 | 0.004 | 0–0.035 |  |
| longest_similar_run | 5.0 | 3.0–11.9 |  |
| para_len_mean | 1.5 | 1.2–1.9 |  |
| para_len_std | 0.695 | 0.421–1.1 |  |
| em_dash_per_k | 0 | 0–2.3 | Claude models, essays: 7.5 to 9.1; human essays 3.2 [Freeburg 2026] |
| en_dash_spaced_per_k | 0 | 0–0 |  |
| hyphen_dash_per_k | 0 | 0–7.6 |  |
| dash_total_per_k | 0 | 0–10.4 |  |
| semicolon_per_k | 0 | 0–4.9 |  |
| colon_per_k | 15.1 | 2.7–38.3 |  |
| paren_per_k | 12.1 | 3.2–20.1 |  |
| question_per_k | 0 | 0–3.3 |  |
| exclamation_per_k | 0.16 | 0–8.8 |  |
| participle_tail_share | 0 | 0–0.037 | AI drafts 32% vs award papers 8% [Best-Paper skill]; GPT-4o 5.3x human [Reinhart 2025] |
| connective_start_share | 0.007 | 0–0.038 | AI drafts above the award range [Best-Paper skill] |
| conn_additive_per_k | 0 | 0–1.0 | additionally, furthermore overused [Juzek 2026] |
| conn_contrastive_per_k | 0 | 0–1.5 |  |
| conn_causal_per_k | 0 | 0–0.794 |  |
| conn_emphasis_per_k | 0 | 0–0.77 |  |
| conn_summary_per_k | 0 | 0–0 |  |
| connective_any_per_k | 3.1 | 0–4.7 |  |
| colon_reveal (1-sided) | 0 | 0–0 |  |
| question_answer (1-sided) | 0 | 0–0.9 |  |
| notxy_per_k (1-sided) | 0 | 0–1.0 | Claude 7.8 vs human 3.6 per 10k words, abstracts [Boggia 2026] |
| triad_per_k | 1.6 | 0–3.9 | tricolon 7.1 vs 3.7 per essay [Saying More 2026] |
| list4_per_k | 0 | 0–1.7 |  |
| llm_style_per_k (1-sided) | 1.2 | 0–5.2 | rare style words 10 to 160x human [Kobak 2025; Reinhart 2025] |
| intensifier_per_k (1-sided) | 1.3 | 0–5.2 |  |
| hedge_per_k | 3.2 | 0–5.5 |  |
| filler_per_k (1-sided) | 0 | 0–2.2 |  |
| signpost_per_k (1-sided) | 0.16 | 0–2.9 |  |
| claude_per_k (1-sided) | 0 | 0–0 |  |
| llm_glue_per_k (1-sided) | 2.5 | 0–5.2 | frequent glue words rising in 2025-26 models [Juzek 2026] |
| headers_per_k | 19.7 | 6.8–29.8 | Claude uses fewer headers than GPT-4o [Sun 2025] |
| bullet_item_share | 0.384 | 0.013–0.617 | reward models prefer lists 89.5% [Bharadwaj 2026] |
| bullet_word_share | 0.275 | 0.005–0.492 |  |
| bold_per_k | 0.35 | 0–13.2 | Claude uses less bold than GPT-4o [Sun 2025] |
| bold_leadin_share | 0 | 0–0 |  |
| emoji | 0 | 0–1.9 |  |
| tables | 0 | 0–2.9 |  |
| code_blocks | 11.0 | 1.2–50.9 |  |
| images | 4.5 | 1.0–8.8 |  |
| passive_share | 0.156 | 0.048–0.2 |  |
| we_per_k | 2.0 | 0–10.5 | self-mention 0.08 vs 3.20 per 1000 [Jiang & Hyland 2026] |
| i_per_k | 0 | 0–4.1 | self-mention 0.08 vs 3.20 per 1000 [Jiang & Hyland 2026] |
| nominal_per_k | 35.7 | 18.2–50.3 | 1.5 to 2.1x human [Reinhart 2025] |
| mean_word_len | 4.8 | 4.5–5.3 |  |
| ttr500 | 0.49 | 0.383–0.548 |  |

## 9. Genres without a range

- Web page or blog explainer: no corpus. Use `--genre readme` and read only the markdown, punctuation and flag-word rows. A human project page sits further from the README band than READMEs do: one scored 10 of 44 two-sided metrics outside and 3 one-sided flags, where two human READMEs kept out of the ranges scored 3 and 7. Compare with one human page of the same kind if one is available. [textstats validation]
- Internal report or chat answer: no corpus, and the internal register has its own rules (internal.md: sentence cap, no dashes as clause glue, lists only for parallel items). Do not run the checker on internal text. The self-check of internal.md (section 8, short form in its `## Card`) replaces it, and `--sentences` lists each sentence with its word count when a sentence cap needs checking.
- Any genre: run the same check on the previous draft and look at what changed. A change in the tally of one or two metrics means little. [interpretation]

## 10. The exemplar groups side by side

Per-group means of per-paper values, body text from Introduction to References, citations removed, counted with one tool for all three corpora. Pick a voice in voices.md, then read its row as the settings to write to. "dash" is em dash plus spaced en dash plus double hyphen. "mfa" is moreover + furthermore + additionally. "/k" is per 1000 words. Passive is a regex estimate. [E1 corpus] [E2 corpus] [E3 corpus]

| Group | n | median | std | <10 w % | >35 w % | passive % | we /k | ; /k | : /k | ( /k | dash /k | ? /k | however /k | mfa /k |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Laptev group (a): Laptev first author | 4 | 21.2 | 12.4 | 4.6 | 10.0 | 26.3 | 16.3 | 1.6 | 1.3 | 13.6 | 0.4 | 0.1 | 1.2 | 0.7 |
| Laptev group (b): Laptev last author | 4 | 18.8 | 9.8 | 9.4 | 7.5 | 21.2 | 19.8 | 1.7 | 2.6 | 15.9 | 0.2 | 0.2 | 1.0 | 0.4 |
| Laptev group (c): Sivic, Schmid or Zisserman last | 4 | 19.5 | 9.6 | 9.5 | 6.6 | 20.7 | 21.7 | 0.2 | 1.7 | 13.9 | 0.0 | 0.4 | 1.5 | 0.7 |
| Black group | 4 | 18.0 | 9.4 | 9.9 | 5.8 | 20.8 | 16.9 | 3.9 | 2.3 | 12.0 | 0.2 | 0.4 | 0.9 | 0.4 |
| Kanazawa group | 4 | 20.9 | 10.8 | 7.0 | 10.3 | 19.5 | 22.1 | 0.7 | 2.5 | 9.3 | 0.7 | 0.0 | 1.2 | 0.7 |
| Kitani group | 4 | 21.5 | 11.0 | 4.8 | 11.3 | 24.7 | 19.8 | 1.2 | 7.0 | 20.1 | 0.4 | 0.1 | 0.6 | 0.4 |
| V1 plain (He 2016, He 2022) | 2 | 16.0 | 8.3 | 16.9 | 3.5 | 19.5 | 17.9 | 1.2 | 4.2 | 22.6 | 0.9 | 0.2 | 1.0 | 0.3 |
| V2 playful (Torralba 2011, Zhu 2017, Efros 1999) | 3 | 22.0 | 11.0 | 6.2 | 13.4 | 27.3 | 14.2 | 0.6 | 3.9 | 12.9 | 1.3 | 1.3 | 1.6 | 0.3 |
| V3 historical (Girshick 2014, Shi 2000) | 2 | 20.0 | 12.1 | 9.0 | 10.4 | 26.7 | 14.5 | 1.8 | 3.9 | 11.5 | 0.8 | 0.4 | 1.5 | 0.3 |
| V4 measured (Sivic 2003, Carreira 2017) | 2 | 21.5 | 11.9 | 8.3 | 15.2 | 41.8 | 8.9 | 1.6 | 1.8 | 10.5 | 2.7 | 0.0 | 1.3 | 0.2 |
| V5 formal (Ho 2020, Abbeel 2004) | 2 | 24.5 | 17.6 | 4.8 | 24.4 | 29.6 | 18.3 | 1.9 | 3.2 | 24.4 | 0.0 | 0.0 | 1.2 | 0.3 |
| V6 question-driven (Levine 2016, Recht 2019) | 2 | 21.5 | 10.2 | 5.6 | 10.8 | 21.8 | 13.8 | 0.1 | 2.1 | 13.1 | 0.1 | 0.3 | 1.5 | 0.9 |
| V7 reflective (Lipton & Steinhardt 2018) | 1 | 20.0 | 10.9 | 6.5 | 11.0 | 14.6 | 10.5 | 1.6 | 3.3 | 10.9 | 1.3 | 1.8 | 2.0 | 1.4 |
| All 12 Laptev-group papers | 12 | 19.8 | 10.6 | 7.8 | 8.0 | 22.7 | 19.3 | 1.2 | 1.9 | 14.5 | 0.2 | 0.3 | 1.2 | 0.6 |
| All 12 Black, Kanazawa, Kitani papers | 12 | 20.1 | 10.4 | 7.2 | 9.1 | 21.7 | 19.6 | 2.0 | 3.9 | 13.8 | 0.4 | 0.2 | 0.9 | 0.5 |
| All 14 papers of V1 to V7 | 14 | 20.9 | 11.7 | 8.2 | 12.8 | 26.8 | 14.3 | 1.2 | 3.2 | 15.3 | 1.0 | 0.5 | 1.4 | 0.5 |

How to read the table: on almost every column the spread between voices is wider than between the three corpora, which land on similar averages (median 19.8 to 20.9 words, std 10.4 to 11.7, passive in 22 to 27% of sentences). Nearly constant across all rows: "however" 0.6 to 2.0 per 1000 words; moreover + furthermore + additionally at most 1.4 per 1000 words; dashes at most 2.7 per 1000 words. These numbers are body-text values. They do not use the textstats definitions exactly, so compare a draft with them by eye, and with the genre tables above by the checker. [E3 corpus] [interpretation]

The Laptev-group voice sits low on two checker metrics by design. Its sentences seldom open with a connective (`connective_start_share` 0.03 to 0.11 in the four group (a) introductions, against a `paper` median of 0.087), and it uses "we" less (16.3 per 1000 words in group (a) bodies, the lowest of the six author groups above). A short text in this voice can fall below p10 on `connective_start_share` or `we_per_k`. That mark is the voice, not a fault: do not add connectives or "we" to clear it. [E1 corpus] [textstats validation]

## 11. What to do with a flagged metric

1. Ask first whether the text has a point, a reader and the facts. Removing tells from a text with no point gives a clean text with no point. Fix the story and the paragraphs before any count.
2. Find the sentences behind the flag with `--show`, `--sentences` or `--json`. A rate driven by one technical term ("robust", "significant" in its statistical sense) is not a flag.
3. Fix the cause, not the count. For each common flag:
   - `participle_tail_share` high: rewrite the tail as a clause with "because", "while", "by" or "which", or end the sentence and let the consequence follow in the next one. [Best-Paper skill]
   - `connective_start_share` or `conn_additive_per_k` high: delete additive openers. Let old-before-new order and a repeated key noun carry the link. Keep a connective only where the relation is not obvious. [Best-Paper skill]
   - `connective_any_per_k`, `semicolon_per_k` or `share_lt10` low: check for over-correction when the text also reads choppy. State a relation where it is not obvious, and give a real turn its short sentence. In the Laptev-group voice a low `connective_start_share` or `we_per_k` is the voice (section 10).
   - `sent_len_std` or `share_lt10` low, `longest_similar_run` high: put a short sentence at a real turn and let a mechanism take a long one. Never three short pivots in a row. [Best-Paper skill]
   - `em_dash_per_k` or `dash_total_per_k` high: choose the punctuation that states the relation (comma for an aside, colon for an explanation, parentheses, or a new sentence). Zero by rule is off the range too.
   - `triad_per_k` or a contrast flag high: keep a list of three only when there are exactly three things. Keep "not X but Y" only when it corrects a belief the reader holds.
   - A flag-word group high: read the matched terms first. Rewrite the sentences whose listed words carry no meaning. Leave technical senses alone.
   - `hedge_per_k` high: keep the hedges that name a reason or a scope. Delete the rest. `hedge_per_k` very low in an argument: check that interpretations are marked as such.
   - Lists or bold in a paper draft: the paper genres have no band for them, but running paper prose has neither (paper.md). Turn reasoning back into prose.
4. Re-run the checker and re-read the paragraph. If the fix made the text worse to read, undo it.
5. A flag on a text that already reads well, especially a human-written one, is usually not a reason to edit. Over-editing strong text is a failure. A light edit or no edit can be the right output. [slopkit]
