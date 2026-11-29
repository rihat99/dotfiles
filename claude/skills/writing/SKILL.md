---
name: writing
description: >-
  The owner's way of writing prose, in two registers. Internal register:
  REPORT.md files, notes, status messages and chat replies that only the owner
  reads, written exact, bound to evidence and easy to scan on a phone. Public
  register: papers, abstracts, READMEs, docs pages, project pages and blog
  posts, written as natural human prose that selects, argues and has a voice
  chosen for the text. Use whenever text for a person is written, rewritten,
  edited, shortened, polished or reviewed, also for short requests: "a
  paragraph", "an abstract", "rewrite this", "fix the wording", "README",
  "report", "docs page", "web page text", "make it sound less like AI". Also
  governs every REPORT.md and every chat reply that reports results, explains
  a concept or runs longer than a few sentences. Use it together with
  latex-report, explain-html, explain-paper and slides when they produce
  prose. Not needed for code comments, commit messages or a one-line reply.
---

# Writing

Left alone, a language model writes the sentence that is safe in front of any reader. It takes the expected word, covers every item it was given, restates the point in case it was missed, and gives each paragraph the shape of the one before. The result is correct and nobody wants to read it, because it was written for no one in particular.

Text that people read willingly is made the other way round. One writer has something to say to one kind of reader. The writer chooses what that reader needs and leaves the rest out, builds toward the place where the reader's expectation meets what was found, and says the main idea once in words plain enough to repeat. Such a text is uneven because its content is uneven, and it has a voice because somebody made choices.

This page therefore spends most of its lines on what to put into a text: a selection, an argument, a plain statement of the idea, a voice chosen for the occasion. It also names habits to avoid, and they matter less. Removing patterns does not make a text good. A draft that is scrubbed of every machine habit and still has no argument reads flatter than the draft it came from.

Order of authority: the `CLAUDE.md` files first, then the conventions of the venue or the repository that the text belongs to, then this skill. Other skills decide layout and tooling (`latex-report`, `explain-html`, `explain-paper`, `slides`), and this skill decides their prose.

## 1. Pick the register and the one card to read

The reader decides the register. Text that only the owner reads is internal, and text that anyone else reads is public. When the request does not show the reader, treat a chat reply and a file under `agent_notes/` as internal and every other file as public, and say in one line which you assumed.

| Text | Register | Card |
|---|---|---|
| A chat reply that reports work, answers a question at length or explains a concept, and a status message | internal | `references/internal.md`, `## Card` |
| `REPORT.md`, a note under `agent_notes/`, a result summary | internal | `references/internal.md`, `## Card` |
| A paper or a part of one: abstract, introduction, related work, a results paragraph | public | `references/paper.md`, `## Card` |
| A README | public | `references/readme-and-docs.md`, `## Card: README` |
| A docs page: reference, how-to, tutorial, explanation, release notes | public | `references/readme-and-docs.md`, `## Card: docs page` |
| A project page | public | `references/web-page.md`, `## Card: project page` |
| A blog post or an explainer page | public | `references/web-page.md`, `## Card: blog explainer` |
| Prose inside a LaTeX report, an HTML explainer or slides | by its reader | the card of the closest genre |

A card is a section at the top of a genre file whose heading starts with `## Card`. It has at most 90 lines and is complete on its own. A public card gives the length budget, the moves, what good authors leave out, and two or three voices to choose from. The internal card gives the rules, the layout and two worked examples.

**To draft, read this page and one card. Nothing else is required.** Everything below the card in each file, and every other file, is a library. Open it one section at a time, and only when you can name the problem you have (section 6). Do not read the library before a first draft. A writer who carries fifty rules into a draft writes to avoid mistakes, and the text goes flat.

Internal text is exact and plain, with ceilings on sentence and paragraph length, labeled blocks and exact repetition of terms. It has no voice and no rhetoric, and it selects less than public text, because everything that bears on a decision stays. Public text is natural prose for readers whom the owner does not know, in a voice chosen for the text, and the ceilings and the flat tone of the internal register do not carry over to it. The owner is a non-native English speaker, and so are many readers of his papers, so a plain, exact word always beats an ornate one.

## 2. The shared base

Eight rules hold in both registers. The first four say what to do, and they carry most of the weight.

1. **Select.** A text is a selection from what you know. Decide what this reader needs in order to follow the argument or to act, and leave the rest out or for a later section. Your notes are not the outline, and the card gives a budget to stay inside. A reader who is handed everything has to do the selecting alone.
2. **Argue.** A text moves the reader from a question to an answer. Know its turn before you write: the place where what the reader expects meets what you found, as in "X is usually treated as a nuisance. Here it is what makes the method work" (schematic). A published introduction turns in one sentence: "The surprise is that a vertex-based, skinned, model such as SMPL is actually more accurate than a deformation-based model like BlendSCAPE trained on the same data." [E2: Loper 2015 §1] Each paragraph advances the argument by one step, and its first sentence says which. A text without a turn is a list of true statements.
3. **Say the idea plainly, once.** State the main idea in the plainest words that are still exact, at the place where the reader is ready for it, as a sentence that a reader could repeat to a colleague: "An approximation can be obtained using various clustering techniques, but we choose not to construct a model at all." [E3: Efros 1999 §1.2] Do not restate it in every section. Each claim has one home. The abstract, the introduction and the conclusion state the main claim at different depth, and nothing else repeats.
4. **Your own words.** Prose that was composed for another place (a sentence of argument, description or framing in your notes, a fact sheet, the request or an exemplar) does not move into your text. Write each such sentence for its place here, because a sentence lifted from notes was written for another place, and it shows. Facts are different. A plain statement of fact, a definition, a standard technical statement, a name, a number, a command or a quoted error may match its source word for word, and when the source already has the plainest exact phrasing, keep it. Rewording "It works on Linux, macOS and Windows" into "It is available for Linux, macOS and Windows" (constructed) adds words and nothing else.
5. **One term per thing.** A new word for the same thing makes the reader look for a new thing. In public text this rule binds technical terms, and ordinary words may vary.
6. **Concrete claims, sized to the evidence.** A claim carries its number, its mechanism or its source, and no verb is stronger than the evidence. Keep the scope words: "on this dataset", "in two of three runs", "by this change". The sentence "the fix does not change the results" claims more than "the fix does not change the results on 3DPW" (constructed). Sizing works in both directions: a paraphrase keeps the strength of its source, so "not understood" does not become "nobody knows", and a tie is stated as a tie.
7. **True to the source.** State nothing that the source material does not support, and build nothing that looks like a fact: no URL, citation, BibTeX entry, badge, number, command or example that you were not given. Three things count as given. A command from the material is used exactly as it stands. A canonical URL follows from a given identifier (`arxiv.org/abs/<id>` from an arXiv id, `doi.org/<doi>` from a DOI, a path inside the repository). Simple arithmetic on given numbers (a difference, a ratio, "more than doubles") is allowed when both inputs are in the text or the material, and nothing else is derived. When you revise an existing text, keep every number, condition and qualifier that it has. This rule governs what you state. It does not ask you to state everything you were given, which rule 1 decides.
8. **No decoration.** No sentence, bold, heading, list or closing line exists to make the text look organized, important or friendly.

The point of a paragraph comes first, in both registers. A whole public text may open with up to one short paragraph that sets the problem, and the problem must be in view within three sentences. Internal text opens with the outcome, the result that the owner acts on with its numbers, before any status of jobs, and it states its turn as a plain fact.

Two guards apply to public text. The first is to aim inside the human range and not at zero: a text with no dash, no connective, no long sentence and no hedge is as marked as a text with too many. The second is never to "humanize". A fake aside, an invented detail, a run of staccato fragments or a deliberate error is a new formula, and an invented detail is also a false statement.

Four habits survive in most drafts, and step (g) is the place to look for them: a colon that stages a reveal ("The reason is simple: ..."), "even" used for emphasis, a paragraph that reports six numbers in a row, and one sentence formula repeated down a page ("To X, use Y:").

The registers and genres differ on the points below. The table is a lookup, and the cards give the reasons.

| Point | Internal | Paper | README, docs | Web page, blog |
|---|---|---|---|---|
| Opening | the result or the answer, with its numbers, before the status of jobs | the problem in view within three sentences | what it is, then a runnable example | one everyday sentence |
| Length | by content, in labeled blocks, paragraphs of about 4 sentences in a reply and about 6 in a report | Abstract: one paragraph, 100–170 words, the headline result as one or two numbers. Introduction: 450–850 words, 3–4 result numbers at most. Targets with about 15% slack. | decided by the tool, and the reference is linked, not copied | project page 300–800 words |
| Spelling | either, consistent | American, unless the venue or the existing text is British | as paper | as paper |
| Person | "I" for your work, "you" for the owner | "we" | "you", and the imperative for steps | "we" for the authors, "you" for the reader |
| Contractions | none | none | allowed, except in reference pages | yes |
| Em dash | none as clause glue | none by default | rare | about 3 per 1000 words at most |
| Semicolon | none | rare | rare | allowed |
| Passive | only when the actor is unknown or does not matter | normal where the actor does not matter, about 20–25% of sentences | not in instructions | natural |
| Sentence length | ceiling of 25 words, 20 in a step, and not a target | no cap, median about 20, spread about 10 | short | varied |
| Lists and apparatus | a list for 3 or more parallel items, numbered steps when the order matters, bold for block labels, a long command in a code block | contributions in prose, and a markdown draft has `#` section titles only: no footnote, rule, bold, inner heading or author block | steps and options as lists, no bold tagline | few |
| Connectives | plain: but, so, because, then | about 6–7 per 1000 words anywhere in the sentence, about 3–4 per 1000 sentence-initial, no additive opener as glue | few | natural |
| Trailing ", -ing" clause | none | about 1 sentence in 40, and only with a number or a specific inference | rare | rare |
| Praise words for own work ("novel", "state-of-the-art", "robust") | none | only with the concrete fact in the same sentence | only with a number | only with a number |
| Limits | a "Limits" block in a report, each "Not verified" item with its consequence and its next action | stated plainly, each with its cause, before the closing sentence | where the tool is the wrong choice, when you know it | one plain line |
| Humor, personality | none | restrained | light | welcome when it is the author's own |

## 3. Write a new text

Scale the procedure to the text. For anything under about 300 words (an abstract, one paragraph, most chat replies), steps (a) to (e) are a few lines of thought, and the work is in the draft and the reading. For a section, a README or a report, write steps (a) to (e) down in your working notes before the first sentence. Working notes are your reasoning or a scratch file, never the deliverable, and none of the steps appears in the text.

- **(a) Reader.** Name who reads the text, what they already know and how they read it. A reviewer has many papers and little time. A user of a library wants to install it and run something. The owner reads on a phone, days later.
- **(b) The point and the turn, in two sentences.** The first says what the reader should know or do at the end. The second is the turn of rule 2. If you cannot write them, the problem is not in the prose. Find the missing result or decision, or ask the owner.
- **(c) Select within the budget.** Take the budget from the card, then go through your material and keep what the reader needs in order to follow the argument or to act. Good introductions leave most numbers to the experiments, and a small tool gets a small README. What you leave out is not lost, because a later section, the reference documentation or your reply to the owner can hold it.
- **(d) Outline.** Write one line per paragraph, and make each line the step that its paragraph adds. Read in order, the lines give the argument without the paragraphs.
- **(e) Voice.** For public text, pick one of the voices on the card and write it down in one line of your notes: sentence length, person, the stance toward prior work, one device if the text needs one. Text that extends the owner's own text matches that text. Internal text has no voice, and its card fixes the layout.
- **(f) Draft.** Write from the outline and not from the notes, so that each sentence is made for its place.
- **(g) Read it as the reader, and fix top-down.** Start at the first line, without your notes. Then read only the first sentence of each paragraph: together they are the argument, or the text is still a list. Fix the argument first, then the paragraphs, then the sentences, then the words. The order matters, because a polished sentence in a paragraph that gets cut is wasted work, and no word edit repairs a missing point. When you can name what is wrong, section 6 says where to look.
- **(h) Check against the source.** Every stated fact is supported, nothing was built, and the scope words are still there. Recompute a value that you copied when one line can check it.

## 4. Revise an existing text

1. Read the whole text for meaning before any edit. Note its point, its reader and its voice, and list what it must still state afterwards: numbers, names, citations, conditions, hedges. If you cannot state its point, tell the owner before you edit, because a cleaned text without a point still has none.
2. Decide how much to change. A text that reads well gets a light edit, and "leave it as it is" is a valid result. The voice of a human author stays. Change what hurts the reader and leave what merely differs from your habits.
3. Work top-down, as in step (g). Rebuild a sentence whose structure is bad, because a word swap keeps the structure.
4. Keep the strength of every claim, and add no cause, number, frequency or example that the text does not contain. When a passage is vague because a fact is missing, ask for the fact or name the gap in your reply.
5. Do not trade one formula for another. Removing a habit must not bring in fragments, a fake aside, an invented detail or a new repeated shape.
6. Compare the list of step 1 with the result. Every item is present and unchanged.

The revised text reads as if it was written once. It carries no "now", "updated" or "previously", and no list of changes.

## 5. Review without rewriting

When the owner asks for a review, comments or feedback, report findings and leave the text alone. Group the findings by level, the argument first, then paragraphs, sentences and words, with the finding that matters most at the top of each level. A finding has the quoted span, a proposed revision and one line of reason. Report a repeated problem once, with a count and two or three places. Report what a careful human editor would mark, because ten findings that matter are worth more than forty. Say in a line or two what already works, so that the author keeps it.

## 6. The library: open a section when you can name the problem

All files are in `references/`. A section number is the number in the contents list of its file.

| Problem or need | Where to look |
|---|---|
| The text has no clear point, or its parts do not add up to a story | `story.md` §1 "Before writing", §4 "The through-line", §9 "Tests of the story" |
| The opening is generic or slow | `story.md` §3 "Openings" |
| The text is too long, or gives everything the same weight | `story.md` §5 "Proportion and omission" |
| The ending recaps or promises | `story.md` §7 "Endings" |
| The text reads as a list of statements | `paragraphs-and-flow.md` §3 "Coherence inside a paragraph", §4 "Links between paragraphs" |
| A paragraph has no shape, or ends by restating itself | `paragraphs-and-flow.md` §1 "What a paragraph is for", §2 "Paragraph shapes" |
| A sentence is hard to read | `sentences.md` §2 "Who does what", §3 "Where information goes", §12 "Revising one sentence" |
| The rhythm is monotonous or choppy | `sentences.md` §4 "Length and rhythm" |
| Too many ", -ing" tails, staged contrasts or dashes | `sentences.md` §7, §8 and §9 |
| A word is inflated, vague or hedged by habit | `words-and-phrases.md` §2 "Word choice", §4 "Instead of this, write that" |
| The text sounds machine-written, or the owner asks for "less like AI" | `llm-tells.md`, the section "Revision checklist", then the level it points to. The word lists are in `llm-word-lists.md`. |
| A model for a gap, a key idea, a result sentence, a limitation or a caption | "Excerpt bank by function": `exemplars-laptev.md` §4, `exemplars-papers.md` §2 |
| The outline of a good abstract or introduction | `exemplars-laptev.md` §5 and §6, `exemplars-papers.md` §3 and §4 |
| A voice beyond the card, a named author, a co-author's draft to match | `voices.md` §2, §3 and §5 "How to choose" |
| A part of a paper that the card does not cover: title, method, experiments, conclusion, captions, rebuttal | `paper.md`, the section of that part |
| A research-code README, a tutorial, a how-to or release notes in detail | `readme-and-docs.md`, the section of that genre |
| Captions, media and links of a project page, or the build of a blog explainer | `web-page.md`, "Project page: rules" and "Blog explainer: rules" |
| A long report, an instruction block, the wording of an uncertain claim | `internal.md` §2 "Structure of a report", §6 "Instruction blocks", §4 "Uncertainty and modality" |
| A normal rate for a dash, a connective or a sentence length | `ranges.md` |
| What a source tag such as `[STE 6.3]` stands for | `sources.md` |

An exemplar is a model of form and never text to reuse.

## 7. Two small tools

Neither tool can tell a good text from a bad one. In one comparison a generated draft had 3 of 35 counts outside the human ranges, and the published human text on the same subject had 8.

`scripts/textstats.py` counts features of a text and prints each count next to the range of human texts of the same genre, with `.` inside the range, `<` below it and `>` above it.

```bash
python3 ~/.claude/skills/writing/scripts/textstats.py FILE --genre paper
```

Run it only on public text of 500 words or more, and never on an abstract alone, where the counts are noise. The genre keys are `paper` (an abstract plus introduction, or an introduction of 500 words or more), `paper_body` (a whole paper body), `paper_body_500` (one section or a passage of a body) and `readme` (a README or a docs page, and for a web page only the markdown and punctuation counts). Internal text has no ranges, and its card ends with its own six-point search.

Read the output for two things. One is a habit you did not choose: a `>` on dashes, triads, ", -ing" tails or sentence-initial connectives, or on bold and bullets in a README. The other is over-correction, and there a `<` on punctuation, connectives or the spread of sentence length is worth a look only when the text also reads choppy. Marks that follow from the card's own rules or from the chosen voice (few colons, few sentence-initial connectives, a low "we" rate, short words, fewer passives) are left alone, and the Laptev-group voice, for one, sits low on `connective_start_share` and `we_per_k`. The flag-word groups and the contrast family are marked only above the range, because a low count of such words is no fault. The paper genres have no ranges for bullets, bold or headings, so the card decides those. A range runs from the 10th to the 90th percentile of the human texts, so a typical human text has marks on about one count in five and a text with no mark is not the goal. Add `--show` to see what lies behind each `>`: the matched words of a flag-word group, and the matched sentences for ", -ing" tails, triads and the contrast family. Go to the passage behind a mark, read it, and change it only if it reads badly.

`scripts/overlap.py` lists every run of 8 or more words that a text shares with a reference. Numbers, timestamps, paths, flags and code do not count toward a run, and stock phrases such as "in this paper we show that" are exempt.

```bash
python3 ~/.claude/skills/writing/scripts/overlap.py TEXT REFERENCE [REFERENCE ...]
```

It has two uses only. Run against an exemplar file, it catches a copied model sentence. Run against the notes or the fact sheet of a public text, it shows places to look, and a hit is rewritten only when the sentence was lifted as prose, while a plain fact, a definition or a name stays as it is (rule 4). It is not run on internal text.

## 8. Deliver the text and nothing else

The file or the pasted text contains the text only. It carries no scaffolding label ("Hook", "Gap", "Claim"), no outline marker and no note to yourself, and the block labels of the internal register are the one exception. It gives no account of the process: no "as requested", no "updated version", no word about this skill or its tools. It does not echo the request either. A sentence in the request that tells you how to write is an instruction to follow, not content to print.

A public deliverable has no `[TODO]`. When a fact is missing, leave the item out and name it in your reply to the owner. Only when the text cannot stand without the item does one short `[TODO: what is missing]` stay, and the reply points to it. A placement marker for an image or a video is allowed when the request asks for one.

Notes for the owner go in the chat reply, in the internal register: what you wrote or changed and why, which items are open, and what you did not verify.
