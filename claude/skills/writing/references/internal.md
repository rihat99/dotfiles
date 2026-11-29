# Internal register: reports and chat answers

The internal register is for text that only the owner reads: `REPORT.md` files, notes, status messages and chat answers. The owner is an expert in his field and a non-native English speaker. He reads on a phone, often days after the work. He needs the result, the evidence and the open points in one reading, and he must find each of them again by its label.

"Strictly academic" means precise, neutral and bound to evidence, without chat tone, enthusiasm or marketing. It does not mean long words or the passive voice.

These rules apply to the internal register only. The caps and the flat tone of this file are wrong for a paper, a README or a web page. Internal text needs no other reference file. The section "Revision checklist" of `llm-tells.md` is an optional second check for a long report.

## Card

This card is enough for a chat answer and for a `REPORT.md`. The numbered sections after it are a library. Open one when the text needs it: the full skeleton of a report, an instruction block, the wording of an uncertain claim.

**Eight rules.** Rule 8 wins over the caps of rules 5 and 6.

1. **Outcome first.** The first sentence states the result or the answer, and the state that the owner must know before he acts (not committed, not rerun). For a reply to "what happened", the first sentences give the result that the owner will act on, with its numbers (which variant improved which metric by how much, what failed), and the status of the jobs comes after it. Nothing stands before the outcome, so no opener, no praise and no restated question. Nothing follows the last fact, so no offer and no recap. The reason is that the owner may read only the first screen, days later. [AR 25-50; NASA TM-105419]
2. **One name per thing.** Use the identifiers that exist: run IDs, metric names, file names, function names. A second name makes the owner look for a second thing. Metric definitions, log lines and error text are reused word for word, and the overlap check of SKILL.md is not run on internal text. [STE 1.11, 9.4]
3. **Concrete claims with their scope.** A result carries its number, a cause carries its mechanism, and a borrowed claim carries its source. If the number or the mechanism is not known, write that it is not known. Keep the words that bound a claim. The note "the cache has no stale clips from `resample.py`" must not become "the cache has no stale clips" (constructed). [STE 4.1]
4. **Named actor.** Write "I changed", "you asked", "the loader drops". The passive hides who did it and whether it happened in this session. [STE 3.6]
5. **Short, complete sentences.** A sentence holds one claim and has at most 25 words, or 20 in an instruction step. The caps are ceilings and not targets, and the mean is about 15 words. Keep the subject, the verb, the articles, "that" and the words that state relations ("because", "so", "but"). Use no semicolon, no dash or colon that joins two clauses, no ", -ing" tail and no contraction. A block label such as "Verified:" is a label and not a clause join. The possessive is not a contraction, so "V2's FS" and "pytorch3d's `quaternion_to_matrix`" are normal English, and only a stacked possessive is rewritten. [STE 4.2, 5.1, 6.3, 8.1]
6. **One topic per paragraph.** The first sentence states the topic. A paragraph has about 4 sentences in a chat answer and about 6 in a report, and one argument is never split to meet the count. Reasoning stays in prose, and a list holds three or more parallel items or steps. Steps whose order matters are numbered. [STE 6.5, 6.6]
7. **Measured, inferred and suggested stay apart.** Each claim has the strength of its evidence, stated as seeds, datasets or "not tested". "Real", "significant" and "confirmed" stand only next to the test or the margin that supports them, and a borderline result is called borderline. A choice made after seeing the data, such as a threshold or the kind of std, is flagged as post hoc. [NASA TM-105419; slopkit]
8. **True to the source.** State nothing that the material does not support. Each fact that you state keeps its number, its condition and its scope, and no cap removes them. Internal text selects less than public text, and everything that bears on a decision stays, for example a confound (a variant with 47% more parameters than the baseline), a limit on resources (a quota that runs out in 5 days) or two next steps that need the same free GPU, with the one that goes first. Leave out only what the owner does not need to trust the result, to repeat the work or to decide. [woosal1337 2026; ISO 24495-1; asd-ste100-skill]

**Natural English.** Write as a careful colleague speaks. Vary the words of a comparison, or use a table: "6 min versus 3 min" or "6 min compared with 3 min", not "6 against 3 min" every time. Prefer the active voice and the common idiom. Write "I did not restart it" in place of "It is not restarted", "the run ran out of GPU memory" in place of "the run crashed out of GPU memory", and "dates such as 2026-11-18" in place of "dates in the format of 2026-11-18" (all constructed). Do not end sentence after sentence with ", because ...".

**Layout of a chat answer.** The first one or two sentences give the outcome and have no label. An answer with two or more parts, or over about 120 words, then gets a bold label at the start of each block. Use the labels that the content has, for example **Cause.** **Fix.** **Verified.** **Not verified.** **Next.** The owner finds a block by its label when he opens the reply again. In an explanation, a label names the content of its block ("Where the factor comes from"). An answer under about 300 words has no `#` header. Give each step that mattered in one or two sentences: the observation, and what it rules out. A command longer than a few words goes in a code block on its own line, because inline it wraps on a phone. Example (constructed, with paths relative to the root of the repository `motion-est`):

> MPJPE on 3DPW rose from 76.9 to 81.6 mm because commit `b41c9d0` changed the default joint set of `scripts/eval.py`. The model is the same, and my fix in the config is not committed.
>
> **Cause.** The old default was 14 LSP joints, and the new default is 24 SMPL joints with hands and feet. The same predictions of `runs/V1_s0/ckpt_120000.pt` give 81.6 mm on 24 joints and 76.9 mm on 14 joints.
>
> **Fix.** `configs/eval/3dpw.yaml` now sets `joints: lsp14`, so the default no longer decides.
>
> **Verified.** This command printed `MPJPE 76.9`, the same value as the run of 21 Nov:
> ```
> python scripts/eval.py --split 3dpw --ckpt runs/V1_s0/ckpt_120000.pt
> ```
>
> **Not verified.** Whether `configs/eval/emdb.yaml` also uses the default. If it does, every EMDB number since `b41c9d0` is on 24 joints and cannot be compared with older numbers. I check it together with the commit.
>
> **Next.** Not committed: the change to `configs/eval/3dpw.yaml`. The commit and the check of `configs/eval/emdb.yaml` wait for your go-ahead.

**A question.** The first sentence is the answer: "Yes" or "No" when the question allows it, then the condition, then the reason. If the question rests on a wrong premise, say that first. If you do not know the answer, say so and name the check that settles it.

**An explanation.** Give the claim in one sentence and its scope in the same paragraph. Then give the mechanism, one example with numbers, the common misconception in one block, and the practice when the question or the notes include it. Say what the notes do not show.

**A report.** A `REPORT.md` is complete without the chat. Its title states the main result with its number, and one line under the title names the project and the scope of the work, so that the report stands alone. The Summary comes first, and the owner can read it alone. It gives the question in one sentence, then one verdict line per question or hypothesis with its numbers, then the decision that the owner must take with the cost of each option. It ends with the recommended option in one line, and the reasons stay in Recommendations. It is not a paragraph. Example (constructed):

> **Question.** Does a smoothness loss or a longer window lower Accel (the acceleration error) of `base_v3` on the 3DPW test set, and what does it cost in speed?
>
> - **Smoothness loss: yes.** `win16_smooth` has Accel 11.7 mm/s², and `base_v3` has 24.1 mm/s² (3 seeds, sample std 0.3 mm/s²).
> - **Longer window alone: no.** `win16_noloss` has Accel 23.8 mm/s², 0.3 mm/s² below `base_v3`. The gap is smaller than the sample std of 0.4 mm/s², so it is no measured difference.
> - **Cost: 9% of the speed.** Both 16-frame runs have 102 FPS, and `base_v3` has 112 FPS (one A100, measured once).
>
> **Decision for you.** The frame rate of the demo.
> 1. Accept 102 FPS. The next run is then `win16_smooth` on Human3.6M, about 6 GPU-hours.
> 2. Keep 112 FPS. `base_v3` then stays in the demo, with Accel 24.1 mm/s².
>
> Recommended: option 1, accept 102 FPS.

After the Summary come the blocks that have content, under fixed names: Baseline and what changed, Assumptions, Results (measured), Conclusions (inferred), Recommendations (suggested), Limits, Status. Limits and Status are always present. Results opens with one overview table of the runs and the agreed metrics. A further table appears only when it adds columns (values per seed, another test set), never to repeat values. Every threshold or criterion is stated with its number, as in the second verdict line above. Each verdict stands in the Summary and in the heading of its finding, and the other blocks do not repeat it.

**Status, by kind of reply.** A reply that reports work, and every report, ends with Verified, Not verified and Next. A reply that recommends opens with the recommendation, then gives the condition under which the other option wins, then Not verified. A reply that explains has no status block unless something in it is unverified.
- Verified: the command and its output line, run after the last edit. For a report that you compile from existing material, write "recomputed from `<file>`" and name what you recomputed. An inference never stands here.
- Not verified: each claim that rests on reading, memory or an older report, with what follows if the claim is wrong and the next action, or "no check planned".
- Next: what happens and what it waits for, as a fact. Never write "I can", "let me know", "if you want" or "you must". A decision for the owner is a numbered list of options, each with its cost. Two decisions get two labeled lists with distinct option labels (V3-a and V3-b, V2-a and V2-b), and a recommendation names its option by label and content: "I recommend V3-b, the rerun with batch size 32" (constructed).

**Numbers.** Each number has its unit, its reference and its count: "81.2 ± 0.4 mm, mean and sample std (n−1) over 3 seeds". Name the std as sample (n−1) or population (n), with n, and when the material does not say which, write that it does not say. Recompute a value that you copy from notes when one line can check it. Check a proposed cause against the numbers in the error message or the log before you recommend a fix. For example, a fix for fragmentation cannot be enough when the free and the reserved memory together are less than the request. State each metric on which a variant is worse than the baseline.

**Uncertainty.** State the evidence in place of a hedge adverb: "1 seed", "read and not run", "from memory, not checked". A mechanism from general knowledge, such as how a file lock behaves on an NFS mount, is marked "from general knowledge, not from the notes" and checked against the numbers at hand. Write "I recommend X because Y" for advice. Do not write "should".

**Paths.** Give the absolute path when you know it. When the material has only paths relative to a repository, give them as they are and name the root once. Never invent a root.

**Tables.** A table has at most 4 columns in a chat answer and 5 in a report. Split a wider table by test set or by metric. When a verdict depends on the spread, add the table of the values per seed.

**Never.** An opener or praise, a restated question, narration of tool calls, a flag such as "the key insight" or "importantly", an exclamation mark, a closing offer.

**Before you send, search the text for six things.**
1. The first sentence. It states the outcome with its numbers, and nothing stands before it.
2. The last sentence. It is a fact or a status item. Delete an offer or a recap.
3. Each "Not verified" item. It says what follows if the claim is wrong, and what checks it next.
4. Each number. It has a unit, a reference and a count, a std has its kind and n, and a copied value is recomputed.
5. Each claim next to its source. The scope words are still there, nothing is added, and "real", "significant" or "confirmed" has its test.
6. `;`, a dash or a colon between two clauses, a comma before a word in -ing, a contraction, "should".

## Contents

1. What is taken from Simplified Technical English
2. Structure of a report
3. Structure of a chat answer
4. Uncertainty and modality
5. Word and sentence rules
6. Instruction blocks
7. Rewrites
8. Self-check

## 1. What is taken from Simplified Technical English

The sentence rules of this file adapt ASD-STE100 Issue 9, a standard for aerospace maintenance manuals. The label itself is never used as an instruction, to Claude or to a subagent. One small test compared code explanations with and without a style instruction (4 code samples, 2 sessions, six facts per sample). The table gives the facts that were lost relative to the control without a style instruction. [Ghinda 2026]

| Model | Instruction "ASD-STE100" | Instruction "Simple Technical English" |
|---|---|---|
| Claude | 22 of 47 facts lost (46.8%) | 4 of 47 (8.5%) |
| Codex | 12 of 30 facts lost (40.0%) | 13 of 30 (43.3%) |

The author recommends the loose instruction for Claude, with short sentences, one idea per sentence and the domain words that exist in the code. He recommends no style instruction for Codex. The test is informal, and its result is that a style which compresses text can lose facts. For this reason rule 8 of the card wins over the caps. A model that is asked for the label can also write text that looks like STE and does not apply its rules [STEMG 2026].

STE is written for procedures and descriptions, so it has no rule for the order of a report and no words for uncertainty [interpretation]. Sections 2 to 4 add both from other sources. A rule that is taken from STE carries the number of the STE rule as its tag. The table lists the STE rules that this file changes or rejects.

| Decision | STE rules | Form in this file |
|---|---|---|
| Weakened | 3.2, 3.4, 3.5 | Simple tenses by default. Only the ", -ing" tail and chains of -ing clauses are excluded. |
| Weakened | 4.3 | A list only for three or more parallel items or for steps, never nested |
| Weakened | 1.10, 2.2, 9.2, 9.3 | Field terms stay. No invented acronym, no metaphor, no false agency, one verb in place of a phrasal verb. |
| Tightened | 6.6 | About 4 sentences per paragraph in a chat answer |
| Rejected | 1.1, 1.2, 1.4 and the dictionary | The dictionary has 875 approved words, chosen for aerospace maintenance text. It excludes "test" as a verb, "main", "need" and "however". |
| Rejected for claims | Dictionary modality: "may" to "can", "should" to "must" | It turns a possibility into an ability. It stays for instructions (section 4). |

## 2. Structure of a report

A report is a file that the owner opens days later with no memory of the session, for example the `REPORT.md` of a task. The report is complete without the chat, so it names the baseline, the changes, the numbers and the files. These rules include what the `autoresearch` skill requires of a `REPORT.md`. A note follows sections 4 to 6 and takes from this section what fits.

| Block | Content |
|---|---|
| `# <title>` | The main result as one sentence, with its number. Below it, one line that names the project and the scope of the work. |
| `## Summary` | The question, the verdict lines, the decision with its cost, the recommended option in one line (form in the card) |
| `## Baseline and what changed` | The baseline, then one table row per variant: what the variant changes relative to the baseline |
| `## Assumptions` | Only when you took a decision that belongs to the owner |
| `## Results (measured)` | One overview table of the runs and the agreed metrics. Then one `###` heading per finding, as a sentence with its number. Below it the conditions in one line, two to four sentences that read the table, and the paths. A further table only when it adds columns. |
| `## Conclusions (inferred)` | What you infer beyond the verdicts, each with the result that supports it |
| `## Recommendations (suggested)` | The action, its reason and its cost |
| `## Limits` | What was not tested, known sources of error, what you do not understand |
| `## Status` | Verified: the command and its output line, or "recomputed from `<file>`". Not verified: the claim, what follows if it is wrong, and the next action. Next: what happens, and what it waits for. |

Limits and Status are always present. Omit any other block that has no content, and do not fill a block to complete the skeleton. A report with one finding can be 15 lines long. Add a block "Reproduce" (section 6) when the owner may rerun the work.

**Headings.** The title and the heading of each finding state the finding as a sentence: "A smoothness loss halves Accel on 3DPW", not "Smoothness loss experiments". The block names of the skeleton stay fixed, because the owner looks for them by name. [Mensh & Kording 2017; Horn 2001]

**Summary.** The Summary has three parts. The first part is the question of the task in one sentence. The second part is one verdict line per question or hypothesis. Each line starts with the verdict in bold and then gives the numbers that decide it. A line states its hypothesis in words ("H1, the smoothness loss lowers Accel: confirmed"), so that the owner needs no legend. The third part is the decision that the owner must take, with the cost of each option, and one closing line with the recommended option. The reasons for it stay in Recommendations. A paragraph of seven sentences hides the verdicts from an owner who reads the first screen. The Summary is at most 300 words [NASA TM-105419]. It contains nothing that the body lacks, and it orders the verdicts by importance, not by time. Each verdict stands in the Summary and once more in the heading of its finding, where the evidence is. Conclusions and Recommendations do not state the verdict again.

**Baseline and what changed.** Name the baseline first, with its run ID and its config path or commit. Then state what each variant changes relative to the baseline. The owner can then rebuild each variant from the baseline and one table row.

**Assumptions.** Add this block when you took a decision that belongs to the owner. Examples are the reference run of a comparison and the kind of std in a threshold. Put the block after "Baseline and what changed", because the owner can judge an assumption only when he knows the baseline. State each assumption together with the result that changes under the other choice.

**Results, Conclusions, Recommendations.** Results holds only what was measured or observed, with no reasoning. Conclusions holds what you infer beyond the verdicts, for example a cause, and each conclusion names the result that supports it. Recommendations holds your opinion as an action with its reason and its cost: "Recommended: evaluate `win16_smooth` on Human3.6M before the demo, about 6 GPU-hours." Split a sentence that mixes two of these kinds. [NASA TM-105419]

**Numbers.** These rules hold in a chat answer too.

- Give the unit, and the direction when the metric is not standard for the field ("APD, higher is better").
- Give the reference of every comparison. "Better", "faster" and "improves" name the other run and the size of the difference.
- Give the spread, its kind and the count: "81.2 ± 0.4 mm, mean and sample std (n−1) over 3 seeds". For 3 seeds the sample std is 1.22 times the population std (n), and this factor can flip a verdict that uses a threshold. When the material does not say which std it gives, write that it does not say. With one seed, write "1 seed".
- Give the dataset, the split and the checkpoint that the number comes from.
- Give absolute values. A percentage alone hides the base.
- Call a difference smaller than the spread "no measured difference".
- Report every metric that was agreed at the start of the task, also when it got worse. Do not replace an agreed metric with another one.
- Compare each variant with the baseline too, also when its direct reference is another variant. State each metric on which the variant is worse than the baseline.
- Recompute a value that you copy from notes when one line can check it, for example a difference, a percentage or an angle. Notes round values, and a note can be wrong.

**Tables.** A comparison of three or more values goes in a table [Horn 2001]. Rows are runs with the baseline first, and columns are what changed, then the metrics. One overview table comes first. A further table appears only when it adds columns, and it never repeats values that a table above already holds. A table has at most 5 columns, because a wider table wraps on a phone. Split a wider table into one table per test set or per metric. The sentences below the table state the differences that matter, so that the owner does not have to subtract. When a verdict depends on the spread, add the table of the values per seed, because these values settle the verdict.

**Paths.** Every file, figure, log and checkpoint has its path in code format. The path is absolute when you know the root. When the material gives only paths relative to a repository, keep them as they are and name the root once: "paths are relative to the root of `motion-est`". Never invent a root. For a figure, add one sentence that says what the figure shows.

**No chronology.** Do not narrate the order of the work [NASA TM-105419; Mensh & Kording 2017]. A failed attempt appears only when it is a finding, that is, when it rules out a cause or saves the owner from a repeat. Write the failed attempt as a result ("`lr=3e-4` diverges at step 2k in 2 of 2 seeds"), not as a story.

**Limits.** List the seeds, datasets and conditions that were not tested, the known sources of error, and what you do not understand. Each limit names what it leaves unknown.

**Status.** "Fixed", "works" and "passes" stand under Verified only with the command and its output line, run after the last edit. The report of a subagent is not a verification, but the diff and a rerun are. A report that you compile from existing material has no command to show. Write what you recomputed and from which file: "Verified: every mean, std and difference in this report, recomputed from the values per seed in `<file>`." An inference does not stand under Verified. Under Not verified, name each claim that rests on reading, memory or an older report, state what follows if the claim is wrong, and give the next action or write that none is planned. Under Next, state what happens and what it waits for (section 3).

## 3. Structure of a chat answer

A chat answer has three parts in this order: the outcome, the steps that mattered, the status. An answer to a simple question has only the first part. The card gives the layout with bold labels, and this section gives the content of each part.

**Outcome.** The first one or two sentences say what you did and whether it worked, or they give the answer. They also give the state that the owner must know before he acts: not committed, not rerun, still running. The outcome has no label.

**Steps that mattered.** Give each step in one or two sentences: the observation, and what the observation rules out or shows. A step matters when the owner needs it to trust the result, to repeat the work or to decide. A tool call is not a step, and "I read the file, then I ran grep" is narration. Three or more steps form a numbered list.

**Status.** A reply that reports work ends with three blocks: Verified, Not verified, Next. The rules of the Status block in section 2 apply. If a block has no content, write "nothing" after its label. For a one-step task, one sentence can carry the status: "I renamed the flag in 3 files, and `grep -rn old_flag /data/motion/code` prints nothing." A reply that answers a question of fact needs the answer and its source, and no status. A reply that recommends opens with the recommendation, then gives the condition under which the other option wins, then Not verified. A reply that explains has a status block only when something in it is unverified.

**Next is a fact, not an offer.** "Next" states what happens and what it waits for: "Not started: the evaluation on Human3.6M. It starts when the training run ends." Or: "Not committed: the change to the config. The commit waits for your go-ahead." An offer asks the owner to ask: "I can check the other call sites", "let me know if", "if you want". Do not write an offer, and do not write "you must decide". When the work stops at a decision of the owner, write the options as a numbered list, each with its cost. Two decisions get two labeled lists with distinct option labels (V3-a, V3-b and V2-a, V2-b). Mark your recommendation by the label and the content of its option (`CLAUDE.md` §5). This list is content, so it can stand last.

Each reply stands alone. When a task spans several replies, restate the state in one line: "Step 3 of 5 is done. The schema is updated." Define a term in a few words at first use when the owner may not know it, for example "idempotent (safe to run twice)". Do not define the standard terms of his field.

The owner reads the reply on a phone, so the format is narrow:

- A paragraph has about 4 sentences, and one argument is never split to meet the count.
- A table has at most 4 columns and short cells. Split a wider table by test set or by metric. A table that is still too wide goes into a file, and the reply gives the path and the two or three numbers that matter.
- A command that the owner may copy, or any command longer than a few words, goes in a code block on its own line. Error text, commands and log lines are quoted exactly and never shortened.
- Bold marks the labels of blocks and the words "Warning" and "Caution". It marks no word inside a sentence.

**An explanation of a concept.** Use this order:

1. The claim: what the concept is or does, in one sentence.
2. The scope: the condition under which the claim holds, and the case in which it does not. The scope stands in the first paragraph.
3. The mechanism: how it works, where each sentence starts from something that the previous sentence said [STE 6.1].
4. One concrete example from the owner's field, with numbers or shapes that he can check.
5. The common misconception, if one exists, in one block.
6. The practice: what the owner does with the answer, when his question or his notes include it (a cost, a setting, an alternative).

Label the blocks after the first paragraph when the reply is over about 120 words. A label names the content of its block ("Where the factor comes from", "In practice") and not its slot, so do not print "Claim" or "Mechanism". Leave out part 5 when you cannot name a misconception that people in the field hold. Do not add history or background that the owner did not ask for. When the notes of the owner hold a part of the answer, use that part, and say what the notes do not show. Rewrite 3 in section 7 shows the form.

**What never appears.** No chat answer and no report contains these items:

- An opener or praise: "Great question", "Certainly", "You are right", any comment on the quality of the question or the idea.
- A restated question, or an announcement of the reply: "You asked about", "Here is a summary of".
- Narration of your own process: tool calls, "let me check", "first I looked at".
- A salience flag: "This matters", "the key insight", "importantly", "it is worth noting", "crucially".
- An honesty flag: "honest caveat", "to be honest", "the honest answer".
- A verdict word or a stock metaphor: "genuinely", "really", "load-bearing", "earns its place", "the smoking gun".
- An attitude word: "surprisingly", "interestingly". Say what you expected and what you measured.
- Staging: a rhetorical question, a short sentence for effect, "not X but Y" when nobody claimed X.
- Enthusiasm: an exclamation mark, an emoji, "exciting", "promising".
- An apology loop. After an error, state the error and the correction once: "The earlier number was wrong, because I read the validation log. The test MPJPE is 81.2 mm."
- A closer: an offer ("Let me know if", "Would you like me to", "I can also") or a recap ("Overall", "In short").

Reason: each of these items delays a fact or stands in its place. A flag tells the owner that a fact matters and does not state the fact. Write the consequence in its place: "the job overwrites the checkpoint", not "this is important". [Arize 2026; claude-code #77136]

## 4. Uncertainty and modality

State the evidence and its strength in place of a hedge adverb. The owner can weigh "1 seed" and cannot weigh "probably".

| What you have | How to write it |
|---|---|
| A measurement with repeats | "`win16_smooth` has 1.4 mm lower MPJPE than `base_v3` (3 seeds, sample std 0.5 mm, 3DPW test)." |
| One measurement | The same sentence with "1 seed" or "one run". |
| An inference from measurements | "I infer that the smoothness loss causes the drop, because `win16_noloss` keeps Accel at 23.8 mm/s²." |
| Code or documentation that you read and did not run | "The loader drops the last batch (`/data/motion/code/data/loader.py:51`). I did not run it." |
| Memory | "From memory, not checked: the default weight decay of AdamW in PyTorch is 0.01." |
| No test | "Not tested: Human3.6M." |
| A guess | "A guess without evidence: the spike at step 500 comes from the end of the warmup." |
| A gap in the notes of the owner | "Your notes do not say which checkpoint gives the 81.2 mm, so I cannot compare it with the table of the paper." |

A hedge that carries information stays. A hedge that is only politeness or habit goes.

| Keep | Delete or replace |
|---|---|
| A qualifier that bounds the claim: "on 3DPW only", "1 seed", "on one A100", "for clips under 10 s" | A softener on advice: "it might be worth considering", "you may want to". Write "I recommend X because Y". |
| "may" for an outcome that is open, with the reason: "The run may diverge again, because I did not find the cause." | A stack of hedges: "could potentially", "may possibly help to some extent". Write one hedge with its reason. |
| "I infer", "I expect", "I assume", each with "because" | A reflex disclaimer: "results may vary", "it is important to note that". Delete it. |
| "about", "at least", "up to" before a number | "should work now", "should be fixed". Run the check and report its output line, or write "not run". |

**Scope words.** A qualifier that bounds a claim is a part of the claim. When you restate a note or a log line, put the two sentences next to each other. Keep every word that limits where the claim holds: the dataset, the number of runs, the component, the cause that you excluded. Example (constructed): the note says "old checkpoints are not affected by this change to the renderer". The restatement "old checkpoints are not affected" is a larger claim. It says that nothing affects the old checkpoints, and nobody checked that.

Never change the strength of a claim while you edit. "May" does not become "will", and a measured fact does not become "may" [aiwithadele; asd-ste100-skill]. A confidence level ("high", "medium", "low") is allowed only together with the evidence that sets it. The evidence alone is enough.

Instructions and claims use different modal words.

| Purpose | Form | Example |
|---|---|---|
| Requirement | "must" | "The config must set `fps: 30`." |
| Prohibition | "do not" | "Do not resume from `ckpt_40k`." |
| Step | The imperative, without "must" | "Run the evaluation." |
| Option or ability | "can" | "You can skip step 3 when the cache exists." |
| Recommendation | "I recommend ... because ..." in a reply, "Recommended: ..." with reason and cost in a report | "I recommend `mvae_v2` for the demo, because only `mvae_v2` runs in real time." |
| Expectation | "I expect ... because ..." | "I expect the run to end at about 14:00, because it does 5k steps per hour." |
| Open possibility | "may", with the reason | "The fix may slow the loader, because it adds a copy." |

"Should" is not used. It can mean a requirement, a recommendation or an expectation, and the owner cannot tell which. Write the form of the meaning that you intend. [STE 5.3; STE dictionary; interpretation]

When you disagree with the owner or with an earlier report, say so in the first sentence and give the evidence. Example: "I disagree. The gain is 0.3 mm, and the seed std is 0.5 mm." Do not soften the statement and do not stage it.

## 5. Word and sentence rules

Rule 8 of the card wins over the caps. When a cap and a fact conflict, split the sentence and keep the fact. If the split separates a number from its condition, keep the long sentence.

The caps are ceilings, not targets. The mean sentence length is about 15 words [AR 25-50]. A claim and its reason can share one sentence that "because" joins. Do not cut a text into fragments to stay far below the cap, because the words that state relations ("because", "so", "but") get lost first. For the word count, a path, a code span, a number with its unit or a parenthesis counts as one word [STE 8.5, 8.6]. Spelling is British or American, and one text uses one of the two.

Each row gives a rule, its reason and a pair. Both sentences of each pair are constructed, and both state the same facts.

| Rule and reason | Bad (constructed) | Good |
|---|---|---|
| One term per thing. Repeat the identifier that exists. Introduce a short name once: "the 16-frame run (`win16_smooth`)". A pronoun is fine when it has one possible referent. [STE 1.11, 9.4] | `base_v3` reaches 81.2 mm MPJPE. The vanilla model trains on AMASS. Our reference run takes 9 h. | `base_v3` reaches 81.2 mm MPJPE. It trains on AMASS and takes 9 h. |
| Noun clusters of at most 3 words. In a longer cluster the reader cannot see which word modifies which. Unstack it with "of", "for" or "on". Do not replace it with an invented acronym. [STE 2.1] | I lowered the SMPL joint rotation regularization loss weight to 0.01. | I lowered the weight of the regularization loss on the SMPL joint rotations to 0.01. |
| Verbs for actions. A noun that holds the action needs an empty verb ("perform", "do", "carry out"). [STE 3.7] | I performed an evaluation of `ckpt_40k` on 3DPW and did a comparison with `base_v3`. | I evaluated `ckpt_40k` on 3DPW and compared it with `base_v3`. |
| "This" plus a noun. A bare "this" can point at the last noun, the last sentence or the whole paragraph. The same holds for "it" and "they" with two possible referents. [STE GR-3, GR-4] | The loader drops the last batch, and the scheduler restarts at step 1000. This causes the spike. | The loader drops the last batch, and the scheduler restarts at step 1000. This restart causes the spike. |
| Full sentences. Keep the subject, the verb, the articles and "that". A dropped word saves the writer time and costs the reader time. A fragment is fine in a table cell or as a label. [STE 4.2, 4.5, GR-1] | Reran eval with seed 1, same MPJPE. Log shows loader skips last batch. | I reran the evaluation with seed 1, and MPJPE is the same. The log shows that the loader skips the last batch. |
| No semicolon. Write two sentences. Write "because" or "so" only when that relation is established. [STE 8.1] | The loss is flat after step 40k; by then the learning rate is 1e-6. | The loss is flat after step 40k. By then the learning rate is 1e-6. |
| No dash and no colon that joins two clauses. The mark hides the relation. Name the relation or write two sentences. A colon introduces a list, a value, an example or quoted text, or it follows a block label ("Verified:"). Hyphens in compound words stay. [interpretation] | The model does not cause the jitter — the renderer reads the wrong frame rate. | The model does not cause the jitter. The cause is the renderer, which reads the wrong frame rate. |
| No ", -ing" tail. The tail attaches a result or a comment without a subject. Start a new sentence, or use "so". Nouns in -ing ("training", "fine-tuning") stay. [STE 3.5] | The 16-frame window doubles the input to the temporal attention, lowering FPS from 112 to 102. | The 16-frame window doubles the input to the temporal attention, so FPS falls from 112 to 102. |
| No contraction. The negation is the word that the reader must not miss, and the apostrophe hides it. The possessive ("V2's FS") is not a contraction and stays. [STE 4.2] | The fix doesn't touch old checkpoints, so they aren't affected. | The fix does not touch old checkpoints, so they are not affected. |
| No Latin abbreviation. Write "for example" and "that is". Replace "etc." with the items or with their count. [STE GR-6] | The loader fails on 4 datasets (e.g. 3DPW, EMDB, etc.). | The loader fails on 4 datasets, for example 3DPW and EMDB. |
| Tense by meaning. Use the simple past for what was done and the simple present for what is true. Use the present perfect only for "not yet" or "still true" ("I have not evaluated it"). Use the progressive only for what runs now ("the job is running"), and the future for a planned step ("I will start it when training ends"). [STE 3.2, 3.4] | I have identified the cause of the divergence and have applied the fix. | I found the cause of the divergence and applied the fix. |
| Literal words. A metaphor for a technical relation needs decoding, and it carries meaning that the writer did not choose. Prefer the single verb: "find", not "figure out". [STE 9.2, 9.3; Anthropic prompting docs] | The smoothness loss does the heavy lifting: with it, Accel falls from 23.8 to 11.7 mm/s². | The smoothness loss lowers Accel from 23.8 to 11.7 mm/s². |
| No false agency. Software does not struggle, want, try or get confused. State what it computes or where its error rises. Standard phrases stay: "the model learns", "the network predicts". [Google dev style] | The model struggles with occlusion: MPJPE is 104 mm on occluded frames and 81 mm on visible frames. | MPJPE is 104 mm on occluded frames and 81 mm on visible frames. |
| Plain connectives: "but", "so", "because", "then", "as a result". Use one only for a relation that exists. "Moreover", "Furthermore", "Additionally" and "Notably" name no relation. [STE 4.4] | The window is 16 frames. Additionally, the loss weight is 0.1. Moreover, Accel falls to 11.7 mm/s². | The window is 16 frames, and the loss weight is 0.1. Accel falls to 11.7 mm/s². |
| No evaluative word, also not next to a number: "significantly", "robust", "efficient", "novel", "state-of-the-art", "comprehensive". The number is the evaluation. Technical senses stay ("robust estimator"). [interpretation] | The new loader is significantly more efficient: an epoch takes 41 min, down from 58 min. | With the new loader an epoch takes 41 min. With the old loader it took 58 min. |

## 6. Instruction blocks

An instruction block is a set of steps that the owner carries out. Examples are the steps to reproduce a result and the commands for a setup.

- Number the steps. Write one action per step. [STE 5.2]
- Use the imperative: "Run", "Open", "Set". Do not write "you should run" or "the script should be run". [STE 5.3]
- Put a condition before its command: "If the run diverges, lower the learning rate to 1e-4." [STE 5.4]
- Put the expected result directly after the step, as its own sentence. [STE 5.2, 5.5]
- Keep each sentence at 20 words or fewer. [STE 5.1]
- Give each command complete, in code format, with its paths and with the host or the environment.
- Do not put an instruction or a limit in a note. The owner must be able to skip every note and still do the task. [STE 5.5]
- Put a callout before the step that it protects. "Warning" marks a risk of lost data, overwritten work or a wrong conclusion. "Caution" marks a risk of lost time or compute. Start the callout with the command or the condition, then state the concrete consequence. STE defines the two levels for injury and for damage, and this file adapts them. [STE 7.1, 7.2, 7.3]

Example (constructed):

```markdown
To reproduce the last row of the table:

**Warning:** if you need the old numbers, copy `/data/motion/runs/win16_smooth/eval.json` before step 2. Step 2 overwrites this file.

1. On `robotics2`, activate the environment: `conda activate motion`.
2. Run the evaluation: `python /data/motion/code/eval.py --run win16_smooth --seeds 0 1 2`. The run takes about 6 minutes on one free GPU. The last line of the output is `MPJPE 79.8 +- 0.5 | Accel 11.7 +- 0.3`.
3. If the last line shows other numbers, send me `/data/motion/runs/win16_smooth/eval.log`.
```

## 7. Rewrites

Each "before" is constructed and shows the default style. Each "after" is written from facts that the session holds: logs, diffs, tables. The facts do not come from the "before" text. When only a "before" text exists, a rewrite cannot add facts. Write that the fact is not known, or ask the owner.

### Rewrite 1: the `REPORT.md` of an experiment

Before (constructed):

> # Temporal Smoothing Experiments: Final Report
>
> ## Overview
> This report presents a comprehensive overview of the temporal smoothing experiments conducted over the past week. After extensive testing, the enhanced temporal smoothing approach demonstrates significant improvements across the board, achieving a notable reduction in jitter while maintaining competitive accuracy. However, it's worth noting that there may be some trade-offs in inference speed, which could potentially be addressed in future work.
>
> ## Experimental Journey
> We began by establishing a baseline. Initial attempts with a longer window alone did not yield the expected gains, which led us to explore a smoothness loss...

After:

````markdown
# A smoothness loss with a 16-frame window halves Accel on 3DPW and lowers FPS by 9%

Scope: project `motion-est`, temporal smoothing of `base_v3`, 3DPW test set only.

## Summary
**Question.** Does a smoothness loss or a longer window lower Accel (the acceleration error) of `base_v3` on the 3DPW test set, and what does it cost in speed?

- **Smoothness loss: yes.** `win16_smooth` has Accel 11.7 mm/s², and `base_v3` has 24.1 mm/s² (3 seeds, sample std 0.3 mm/s²).
- **Longer window alone: no.** `win16_noloss` has Accel 23.8 mm/s², 0.3 mm/s² below `base_v3`. The gap is smaller than the sample std of 0.4 mm/s², so it is no measured difference.
- **MPJPE: 1.4 mm lower with the smoothness loss.** 79.8 mm compared with 81.2 mm for `base_v3`, about three times the sample std of 0.5 mm.
- **Cost: 9% of the speed.** Both 16-frame runs have 102 FPS, and `base_v3` has 112 FPS (one A100, measured once).

**Decision for you.** The frame rate of the demo.
1. Accept 102 FPS. The next run is then `win16_smooth` on Human3.6M, about 6 GPU-hours.
2. Keep 112 FPS. `base_v3` then stays in the demo, with Accel 24.1 mm/s².

Recommended: option 1, accept 102 FPS.

## Baseline and what changed
The baseline is `base_v3` (config `/data/motion/configs/base_v3.yaml`, commit `4f2a91c`). The two variants change only the settings in this table.

| Run | Window (frames) | Smoothness loss |
|---|---|---|
| `base_v3` | 8 | none |
| `win16_noloss` | 16 | none |
| `win16_smooth` | 16 | weight 0.1 |

## Results (measured)
### `win16_smooth` halves Accel and lowers MPJPE by 1.4 mm
3DPW test set, mean ± sample std (n−1) over 3 seeds. FPS on one A100 with batch size 1, measured once.

| Run | MPJPE (mm) | Accel (mm/s²) | FPS |
|---|---|---|---|
| `base_v3` | 81.2 ± 0.4 | 24.1 ± 0.3 | 112 |
| `win16_noloss` | 81.0 ± 0.6 | 23.8 ± 0.4 | 102 |
| `win16_smooth` | 79.8 ± 0.5 | 11.7 ± 0.3 | 102 |

`win16_noloss` shows no measured difference from `base_v3` in MPJPE or in Accel. Both 16-frame runs have 9% lower FPS than `base_v3`.

## Conclusions (inferred)
`win16_noloss` has the same window as `win16_smooth` and stays at 23.8 mm/s², so the smoothness loss causes the drop in Accel. The 16-frame window causes the drop in FPS, because the window doubles the input to the temporal attention.

## Recommendations (suggested)
Recommended: accept 102 FPS and evaluate `win16_smooth` on Human3.6M, about 6 GPU-hours. Accel halves for a loss of 10 FPS, and 102 FPS is still above the 30 fps of the input video.

## Limits
I tested 3DPW only, so the size of the drop in Accel on other datasets is unknown. I tested one loss weight (0.1), so I do not know whether another weight is better. I measured FPS once per run, so its spread is unknown.

## Status
- Verified: this command printed `MPJPE 79.8 +- 0.5 | Accel 11.7 +- 0.3`, and its log is `/data/motion/runs/win16_smooth/eval.log`.
  ```
  python /data/motion/code/eval.py --run win16_smooth --seeds 0 1 2
  ```
- Not verified: the numbers of `base_v3`. I took them from `/data/motion/agent_notes/tasks/2026-11-12_10-05_base_v3/REPORT.md` and did not rerun the evaluation. If they are stale, every difference in this report changes. I rerun `base_v3` before the run on Human3.6M.
- Next: nothing runs. The evaluation on Human3.6M waits for your decision on the frame rate of the demo.
````

What changed: the title states the result, a scope line follows it, and the Summary gives one verdict line per question and ends with the recommended option (rule 1). The three runs keep their run IDs (rule 2). Results, Conclusions and Limits are apart (rule 7). The story of the attempts is gone, and the run that it described is now a table row. The "Not verified" item states its consequence and its next action, and "Next" states what waits for the owner.

### Rewrite 2: a recommendation with uncertainty

Before (constructed):

> Both approaches have their strengths and weaknesses. The diffusion-based method offers superior sample diversity and generates more realistic motions, while the VAE approach provides faster inference. Ultimately, the choice depends on your specific use case and requirements. It might be worth considering a hybrid approach that combines the best of both worlds.

After:

> I recommend `mvae_v2` (the VAE) for the real-time demo and `mdiff_v1` (the diffusion model) for the paper figures.
>
> | Metric | `mvae_v2` | `mdiff_v1` |
> |---|---|---|
> | APD (diversity, higher is better) | 6.1 | 8.9 |
> | FID (lower is better) | 0.71 | 0.42 |
> | Time per 4 s clip on one A100 | 9 ms | 21 s |
>
> The demo must generate a 4 s clip in less than 4 s, and only `mvae_v2` does. `mdiff_v1` is better on APD and FID, and the paper figures have no time limit.
>
> The numbers come from 1 seed per model and from AMASS only. I did not measure APD or FID on HumanML3D. A second seed can change the size of the gaps in APD and FID. I do not expect it to change the choice for the demo, because the time gap is a factor of about 2,300.

What changed: the recommendation is the first sentence and is marked as an opinion ("I recommend"). The table replaces "superior" and "more realistic", and the softener "might be worth considering" is gone. The qualifiers that bound the claim are stated: 1 seed, AMASS only (rule 7).

### Rewrite 3: an explanation of a concept, in chat

The owner asked why one checkpoint has a much higher Accel in mm/s² on a 60 fps test set than on a 30 fps test set.

Before (constructed):

> Great question! Acceleration error is a genuinely tricky metric. Here's the key insight: it's not that the model got worse — it's that the metric is extremely sensitive to frame rate. Higher frame rates amplify small jitters, which can make results look significantly worse than they really are. Think of it as a magnifying glass for noise. In short, be careful when comparing Accel across datasets. Want me to add a resampling step to the evaluation?

After:

> Accel in mm/s² grows with the square of the frame rate. The same jitter per frame then gives 4 times the Accel at 60 fps as at 30 fps. This holds when the position error is independent from frame to frame. A slow drift of the whole body adds almost nothing to Accel at either frame rate.
>
> **Where the factor comes from.** Accel is the error of the second difference of the joint positions, (x[t+1] − 2·x[t] + x[t−1]) · fps². The second difference is linear, so its error is the second difference of the position error. For an independent position error with std σ per frame, this second difference has std √6 · σ. The frame rate enters only through the factor fps².
>
> **Example.** With σ = 5 mm per coordinate, the second difference has a std of about 12.25 mm. At 30 fps the factor is 900 per s², so the acceleration error has a std of 11.0 m/s² per coordinate. At 60 fps the factor is 3600 per s², and the std is 44.1 m/s².
>
> **Misconception.** A higher Accel on the 60 fps set does not show that the motion is less smooth there. The frame rate changed the scale of the metric.
>
> **In practice.** Compare Accel only between runs at one frame rate. To compare the two sets, take every second frame of the 60 fps set before the evaluation.
>
> **Not verified.** I did not measure the position error of the checkpoint on the two sets. If the error is larger on the 60 fps set, a part of the factor is a real difference.

What changed: the claim is the first sentence, and its scope follows in the first paragraph. The labels name the content of the blocks. The example has numbers that the owner can check, and the misconception has one block. The last block says what the answer does not show. The opener, the flag "key insight", the metaphor and the closing offer are gone.

## 8. Self-check

The six searches of the card are enough for a chat answer. For a file, do the six searches and then search for each item below. The command prints every sentence with its word count. The command also counts the words inside parentheses and the units, so its count can be higher than the STE count.

```bash
python3 ~/.claude/skills/writing/scripts/textstats.py FILE --sentences
```

| Search for | Then |
|---|---|
| The Summary of a report | It has the question, one verdict line per question, and the decision with its cost. |
| A reply over about 120 words | Each block after the outcome has a bold label. |
| "This", "That", "It" or "They" at the start of a sentence | Add the noun, or confirm that only one referent is possible. |
| "e.g.", "i.e.", "etc." | Write "for example", "that is", or the items. |
| "should", "may", "might", "could", "would" | Keep a stated uncertainty with its reason. Replace the rest with a form of section 4. |
| "I can", "let me know", "if you want", "you must" | Write what happens and what it waits for, or a numbered list of options with costs. |
| "important", "key", "crucial", "notably", "worth", "honest", "genuinely", "really", "very", "significantly", "robust" | Delete the word, or write the fact that it stands for. |
| Each run, metric, file and method | One name everywhere. Check "baseline", "model", "method" and "approach" for hidden synonyms. |
| Each number | It has a unit, a reference, the number of seeds with the kind of std, the dataset and the split. A copied value is recomputed. |
| "better", "worse", "faster", "improves", "outperforms" | Name the other side and the size of the difference. Check each variant against the baseline too. |
| Each path | It is in code format. It is absolute, or the root is named once. |
| A table | It has at most 4 columns in a reply and 5 in a report. |
| "fixed", "works", "passes", "done" | The command and its output line are in the text, or the claim moves to "Not verified". |
| A sentence over 25 words, or over 20 in a step | Split it, unless the split loses a qualifier. |
| Three or more sentences in a row under 8 words | Join two of them with "because", "so" or "but" when that relation exists. |

Last, apply the guard. Put the text next to its source: the logs, the tables, the notes or the earlier draft. Each fact that the text states is in the source with the same number, condition and scope. Nothing is present that the source does not support.

A text can pass every search and still fail the owner, for example when the result sits in the fourth paragraph [SimpleEnglish 2026; woosal1337 2026]. Read the text once as the owner reads it: on a phone, days later, without the session. If a sentence needs a second read, rewrite it.
