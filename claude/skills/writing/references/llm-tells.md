# LLM tells: patterns that make text read as machine-written

A catalog for revising drafts: public text first, internal text too. Each entry says what to write instead. Use it after the draft has a point and an outline. It does not replace them. The word and phrase lists behind level 1 are in `llm-word-lists.md`.

## Contents

1. The cause
2. How to use the catalog
3. Level 5: document and story
4. Level 4: paragraph and formatting
5. Level 3: sentence
6. Level 2: phrase
7. Level 1: word
8. Genre notes
9. Claude-specific patterns
10. Caveats
11. Revision checklist

## Most important points

1. Fix upstream first. Removing tells does not make a text good. Know the point, the reader, the facts and the turn of the argument before you touch words.
2. Revise top-down, from level 5 (story) to level 1 (word). Structural tells survive word-level edits, and a structural fix often removes the small tells with it.
3. Tier A: fix on one sighting. Tier B: fix when it repeats, clusters or carries the main point. Tier C: compare with the human rate and never fix a single instance.
4. Rewrite the sentence around its claim. A synonym in the same slot keeps the empty slot.
5. Aim inside the human range, not at zero. Over-correction is a tell too and is forbidden.
6. After every rewrite, check that no number, name, citation or hedge strength changed.
7. A listed word or shape is a reason to check. It is never proof of machine authorship and never a ban.

## 1. The cause

A language model picks the continuation that fits the widest range of readers and topics. Three habits follow, and every entry below is one of them. [humanizer; Wikipedia AISIGNS]

- Generic choice. Rare, specific facts give way to common, positive descriptions: "the inventor of the first train-coupling device" becomes "a revolutionary titan of industry". The text gets less specific and more emphatic at once. [Wikipedia AISIGNS]
- Staging instead of stating. Where the model has no fact to add, it adds weight: a contrast nobody asked for, a reveal, a significance claim, a closing line that repeats the point. [humanizer]
- Uniformity. On a corpus that mixes six registers (HAP-E), sentence length varies less in model text: median coefficient of variation 0.40–0.44 for GPT-4o, GPT-4o mini and Llama 3 Instruct against 0.65 for matched human text, in the same direction in each register. Papers are different: there the human median is itself 0.42–0.48 (`ranges.md`), so low variation is not a marker of a paper. Sections and introductions take one shape: generated research introductions realise every rhetorical move where human authors skip some. [avoid-ai-writing; Reinhart 2025; Sadallah 2026; textstats validation]

The grammar comes from instruction tuning. Base models write at human rates. Instruction-tuned models use present participial clauses at 2–5 times and nominalisations at 1.5–2 times the human rate, which produces the noun-heavy prose with trailing "-ing" clauses. [Reinhart 2025; Nieth 2026] Preference models favour lists, length, jargon and vague coverage more than human raters do. [Bharadwaj 2026]

Word tells shift with each model release. "Delve" and "intricate" fell after they were publicised in 2024, while "significant" and "additionally" kept rising. [Geng & Trotta 2025] Structural tells persist: in one study of fiction, narrative features still separated AI from human stories at about 94% macro-F1 after professional stylistic rewriting. [StoryScope 2026] The catalog therefore starts with the whole text and ends with words.

## 2. How to use the catalog

| Tier | Meaning | Action |
|---|---|---|
| A | A careful writer almost never uses it on purpose in this genre | Fix on one sighting |
| B | Normal once. A tell when it repeats, clusters, or carries the main point | Fix the repeats. Keep one instance where it does real work |
| C | Normal in good human text at its human rate | Compare the rate with `ranges.md` or `scripts/textstats.py`. Never fix one instance |

Fix the argument and the selection first. Removing these patterns does not make a text good. A text with no pattern and no argument reads flat: correct, even, and forgettable. Decide what this reader needs, what the text claims and where it turns, and only then revise the surface. [interpretation] Before a surface edit, write down the point of the text in one or two sentences, who reads it, and which facts you have. A hollow paragraph rewritten by rules "becomes a clean, short, well-punctuated hollow paragraph". [asd-ste100-skill] Cut it, or leave the gap out of the text and name the missing fact in the reply to the owner. Never invent the fact.

Revise top-down. Level 5 first, level 1 last. When the order of paragraphs changes, many sentence-level tells disappear with the sentences that carried them. Restructure the sentence instead of swapping a word. Replacing "delve into" with "dig into" keeps a sentence that says nothing. Ask what the sentence claims, then write that claim with a named subject and a plain verb. When only the famous words are removed, near-synonyms take their place. [Geng & Trotta 2025]

Aim inside the human range, not at zero. A text with no dash, no connective, no long sentence and no hedge is as marked as the opposite. Each style rule has two sides. No connectives gives choppy prose, and short pivot sentences everywhere give a blog tone. [Best-Paper skill] Zero-dash prose with only commas and periods is now its own sign of AI writing. [Wikipedia AISIGNS] Per-genre ranges are in `ranges.md`.

Over-correction is a tell and is forbidden. Never add any of these to make a text "sound human":
- staccato fragments ("Not a detail. A design decision.")
- fake asides and invented first-person experience ("in my experience", "I'll admit", "(yes, really)")
- invented specifics: a number, name, date or anecdote that is not in the source, since "a fabricated specific is worse than the vague phrasing it replaced" [avoid-ai-writing]
- zero dashes and zero connectives as a rule
- uniform plainness: every sentence the same short subject-verb-object shape
- deliberate errors, typos or slang

One stress test of a popular humanizer skill found "generic AI phrasing replaced by a recognizable *humanizer* voice of fragments and staccato rhythm". [avoid-ai-writing] Capped lists and clipped fragments are a formula of their own. [slopkit]

Preserve facts and modality. After each rewrite, compare with the source: numbers, names, dates, citations, quotes, and the strength of each claim. "May have failed" stays "may have failed". [humanizer; asd-ste100-skill] Leave alone: quotations, titles, proper names, established technical terms, and passages that discuss a pattern instead of using it. [humanizer] Text that already reads well needs a light edit or none. [slopkit]

Entry format below: name (tier), the mechanism, and what it looks like; then "Instead" with a before → after example; then "Not a tell when". Bad examples are constructed and marked "(constructed)" unless a source is given. After-examples keep every fact of the before. Where an after needs a fact the before lacks, the entry says that the fact must come from the source.

## 3. Level 5: document and story

**L5.1 No through-line** (A). The model writes one self-contained block per point, so no paragraph depends on the one before. Each sentence reads well, so this survives sentence-level cleanup. [humanizer] Looks like: body paragraphs that can swap places without loss, or prose that counts instead of arguing ("The first limitation is ... The second limitation is ..."), a "listicle in a trench coat". [tropes.fyi]
- Instead: before drafting, write one point sentence per paragraph. Each one answers a question the previous one raised. Test: swap two body paragraphs. If nothing breaks, there is no argument yet. [avoid-ai-writing] Outline "(1) Background. (2) Our architecture. (3) Results. (4) Limitations." (constructed) → "(1) Feet slide because the model has no contact information. (2) A contact head supplies it. (3) With the head, sliding drops from 1.9 to 0.4 cm. (4) The head fails on stairs, where contacts are ambiguous." (facts taken from the source material)
- Not a tell when: reference material whose parts are independent by design, such as an API list or a FAQ.

**L5.2 Every rhetorical move realised** (B). The model fills the whole template, while a human author selects. In linguistics research introductions, human authors use on average 2.67 of 3 moves, and 28% omit a whole move. Where the original states no explicit gap or niche, 86–96% of generated versions (GPT-5.5, Claude Opus 4.8 and others) add one. [Sadallah 2026] Looks like: an introduction with every move in order (background, gap, method, results, contributions, outline), a "However, existing methods fail to ..." sentence where nothing failed, or sections that each give a definition, three points and a synthesis.
- Instead: keep the moves this reader needs for this claim. Leave an obvious gap implicit. Drop the outline paragraph: 4 of 55 award papers (2021–2025) have one. [Best-Paper skill] Example: "The rest of this paper is organized as follows. Section 2 reviews related work. Section 3 presents our method." (constructed) → delete it, or give each section its reason in one clause.
- Not a tell when: the venue prescribes the structure (a structured abstract, a grant template).

**L5.3 Generic opening** (A). The most probable first sentence is the one that fits every text on the topic. Looks like: "In recent years, X has attracted increasing attention.", "With the rapid development of deep learning, ...", "In today's fast-paced world, ...", "Human motion generation plays a crucial role in many applications." (constructed)
- Instead: open with the specific setting, a number or the problem. If the first sentence could open any paper in the field, delete it. [Lipton 2018] Example: delete "In recent years, human action recognition has attracted increasing attention." (constructed) and start with the specific claim, as in "Common images and videos primarily focus on people. Indeed, about 35% of pixels in movies and YouTube videos as well as about 25% of pixels in photographs belong to people [19]." [E1: Vu 2015 §1]
- Not a tell when: a survey or textbook chapter must define the field for newcomers. Even then, the second sentence is specific.

**L5.4 Mirror-structured sections** (B). One template per section: uniformity at document scale. [Imbad0202] Looks like: each section opens with a definition, gives three points and ends with a synthesis sentence. Each subsection carries the same headers ("Overview", "Key components", "Summary"), and each list has exactly three items.
- Instead: give each section the shape its content needs. A result can take one paragraph and a method six. Vary where the claim enters a paragraph. Example: three subsections that each end "Overall, this component improves performance." (constructed) → delete the sentence in all three. Where the source has a number for a component, end that subsection on the number.
- Not a tell when: reference documentation, where one fixed structure per entry (parameters, returns, errors) helps lookup.

**L5.5 Fractal summaries** (B). "Say what you will say, say it, then say what you said" helps the writer more than the reader. [Pinker 2014] The same template runs at paragraph scale: say it, then say that you said it. [Shankar 2025] Looks like: "In this section, we will explore ...", "As we have seen in this section, ...", "In conclusion" or "In summary" recaps, a conclusion that restates every point (all ChatGPT essays in one study opened their conclusion with "In conclusion" [Herbold 2023]), and paragraphs that end on "This highlights the importance of temporal context." (constructed), "By following these steps, we achieve better performance." [Shankar 2025] or a final "Overall, ..." or "Ultimately, ..." that repeats the verdict.
- Instead: state the main claim once, early. End a section or a paragraph on its last new fact, or on a consequence that hands over to the next one, such as "We use this property to combine classifiers in Section 5." [E1 corpus] A closing summary must add a decision, a limit or a next step. Example: "... sliding drops from 1.9 to 0.4 cm. This demonstrates the importance of contact modelling." (constructed) → "... sliding drops from 1.9 to 0.4 cm."
- Not a tell when: the summary block at the top of a long report, a paper conclusion that adds limits and next steps, or a last sentence that states an inference the facts do not make obvious.

**L5.6 Upbeat closing** (A). Tuning pushes toward positive affect. Expert readers describe AI conclusions as "repetitive and overly optimistic summaries", while human conclusions "end more abruptly and less tidily". [Russell 2025; Tian 2024] Looks like: "This work paves the way for ...", "opens new avenues", "the future looks bright", "a step toward truly intelligent systems".
- Instead: end on the last concrete fact, a named limitation with its cause, or one specific next step. Example: "In conclusion, this work paves the way for a new paradigm in video understanding." (constructed) → a flat ending of the kind "We presented a method for object detection that combines AdaBoost learning with local histogram features. While being conceptually similar to [15] our method provides a number of extensions that significantly improve the results of object detection." [E1: Laptev 2009 §7]
- Not a tell when: the vision paragraph of a grant proposal, tied to a feasibility argument. [academic-humanizer]

**L5.7 "Despite these challenges" formula** (A). A fixed schema: positive words, then "faces several challenges", then "Despite these challenges, X continues to thrive". Mentioning problems is fine. The formula is the tell. [Wikipedia AISIGNS] Looks like: a "Challenges and Future Directions" section with generic items (data scarcity, computational cost, generalization), "may not generalize to all scenarios", "Future work will explore further improvements."
- Instead: name each limitation with its cause and, where one exists, a concrete fix. Example: "Despite these challenges, our method offers a promising direction for future research." (constructed) → the specific limit, as in "Our method may also fail to recognize spatially co-occurring objects (e.g., person on a chair) since patches with multiple objects are currently excluded from training. This issue could be addressed by changing the training objective to allow multiple labels per sample." [E1: Oquab 2014 §4]
- Not a tell when: a survey section that analyses named open problems with citations.

**L5.8 Answer last** (tier A in replies and reports, tier B elsewhere). The model re-explains what the reader already knows before it reaches the decision. Each sentence reads fine, so the order survives cleanup. [humanizer] Looks like: a reply that restates the question, walks through the diagnosis and puts the verdict in its last line, or a report whose result first appears on page two.
- Instead: lead with the outcome (number, verdict, decision). Keep only the reasoning that would change whether the reader agrees. [humanizer; Anthropic Opus 5 guide] Example: "I looked at the training logs and compared the configs of the two runs. The learning-rate schedules differ, and the cause of the divergence is the warm-up length." (constructed) → "The divergence comes from the warm-up length. I compared the logs and configs of the two runs, and their learning-rate schedules differ."
- Not a tell when: a tutorial or explanation where the reader needs the steps to understand the result.

**L5.9 Changelog-style rewriting** (A). Assistants write in the context of the edit they just made, so the prose anchors to the diff. A person documenting later writes from the artifact. [avoid-ai-writing] Claude does this when it revises a report. [slhck 2026] Looks like: "This function was added to replace the previous approach of iterating through all items". A revised report that opens with a "What changed in v3" table, uses labels such as "Revised", "Retracted" or "What holds up / What was wrong", writes "it does not survive contact with the source data", or has titles like "Finding X: the cause was misstated". [humanizer; slhck 2026]
- Instead: describe the thing as it is now, for a reader who never saw the earlier version. History goes into a changelog or commit message, and only if someone needs it. Example: "This function was added to replace the previous approach of iterating through all items, which caused O(n²) performance." [humanizer] → "This function looks up items in a hash map, at O(1) per lookup. Iterating through all items would cost O(n²)."
- Not a tell when: release notes, changelogs, commit messages, and replies that report what changed. There the change is the subject.

**L5.10 Brief or process leaking into the artifact** (A). The model writes for the person who gave the instructions and forgets that the artifact has a different reader. [slopkit; Best-Paper skill] Looks like: "As requested, this README is concise.", "the provided results", "according to the input", "anything we could not confirm is flagged rather than guessed", move labels in the text ("Gap.", "[intro.insight]", "History → gap"), "the table below compares" for a table the reader can see. [humanizer; Best-Paper skill]
- Instead: do what the brief asks and leave the brief out of the text. Write the claim and cite the evidence in brackets. Example: "Based on the provided evaluation results, our method achieves 41.2 mm MPJPE." (constructed) → "Our method reaches 41.2 mm MPJPE." Cite the table that holds the number.
- Not a tell when: the text is a reply to the person who wrote the brief, or a data section that must say where the data came from.

## 4. Level 4: paragraph and formatting

**L4.1 Uniform paragraph length** (C). Breaks follow a rhythm instead of the thought. ChatGPT paragraphs are shorter than those of human scientists (GPT-3.5, *Science* Perspectives), and expert readers flag "paragraphs of similar length". [Desaire 2023; Russell 2025] Looks like: every paragraph three or four sentences long, a break that cuts one argument in two, one-sentence paragraphs for emphasis in a paper.
- Instead: break where the thought turns and let length follow content. In ten pre-2023 vision papers with reliable counts, paragraphs run 57–135 words on average. [E1 corpus] Example: three paragraphs of three sentences, the second break placed inside one argument (constructed) → join the two halves of the argument and keep the short paragraph that holds one result.
- Not a tell when: READMEs and web pages, where short paragraphs are normal (see `readme-and-docs.md`).

**L4.2 Bullets for reasoning** (tier A in reports, papers and explanations, tier B elsewhere). Preference models prefer structured responses 89.5% of the time, while human preference labels do not favour them. [Bharadwaj 2026] A list hides the relations (because, but, so) that make an argument. Looks like: a causal chain or a comparison with caveats split into bullets, bare noun-phrase bullets ("Stable training / Better generalization / Lower cost"), 8 or more bullets in under 200 words. [avoid-ai-writing]
- Instead: write connected prose when items depend on each other. Keep lists for parallel, independent items (steps, options, parameters). Example: "- Faster training - No contact labels - Works on video" (constructed) → "The model trains faster, needs no contact labels and works on video." If the source says that one item causes another, write the relation: "Because it needs no contact labels, the model can train on video."
- Not a tell when: numbered steps, options, parameters, or a list the reader asked for. None of 12 pre-2023 Laptev-group introductions lists its contributions as bullets. [E1 corpus]

**L4.3 Bold lead-in bullets** (A). Inherited from READMEs, slide decks, listicles and sales pitches. "Almost nobody formats lists this way when writing by hand". [tropes.fyi] Claude Opus 5.5 uses about 2.5 times as many as Opus 5. [Arize 2026] Looks like: "- **Performance:** Performance has been enhanced through optimized algorithms."
- Instead: when the label repeats the sentence, drop the list and write the sentence. Example: "- **User Experience:** The user experience has been significantly improved with a new interface. - **Performance:** Performance has been enhanced through optimized algorithms. - **Security:** Security has been strengthened with end-to-end encryption." → "The update adds a new interface, faster algorithms, and end-to-end encryption." [humanizer]
- Not a tell when: the bold term is the thing a reader looks up (a parameter or UI name), or a run-in paragraph head in a paper ("**Contributions.**").

**L4.4 Headings by rule** (B). Structure applied by rule. Markdown formatting alone identifies the source among five chat models 73% of the time [Sun 2025], and chatbots "strongly tend to capitalize all main words" in headings. [Wikipedia AISIGNS] Looks like: more than three headings in under 300 words [avoid-ai-writing], a heading on a chat answer, generic headings ("Overview", "Key Points", "Key Takeaways", "Conclusion"), a heading restated in the first sentence ("## Performance / Speed matters."), a heading written for effect ("The decision, on one screen") [humanizer], title case as in "Impact of Technology and Digitalization" [Wikipedia AISIGNS] or "## Key Features And Benefits" (constructed).
- Instead: no headings in short answers. In long text, headings name what the section holds ("How the six options compare"), and the text still reads correctly with them removed. [GOV.UK] Use sentence case in markdown documents, READMEs and web pages. Examples: "## Overview" above a two-paragraph reply (constructed) → no heading, and the first sentence gives the answer. "## How It Works" (constructed) → "## How it works".
- Not a tell when: reports and docs long enough that readers navigate by headings, a paper title, or section titles in a venue template that uses title case.

**L4.5 Emoji** (A). Decoration that carries no information and signals a template. [Wikipedia AISIGNS; slategit 2026] Looks like: "## 🚀 Features", "## 📦 Installation", "✅ Complete quarterly report", an emoji at the start of each bullet.
- Instead: delete them. The heading text carries the meaning. Example: "## 🚀 Getting Started" (constructed) → "## Getting started".
- Not a tell when: the project's existing docs use emoji as a convention, or the user wrote with emoji first. [Anthropic system prompts]

**L4.6 Over-signposting** (B). Metadiscourse announces the content or the point instead of giving it. [Williams & Bizup 2015; Pinker 2014; humanizer; academic-humanizer] Looks like: "In this section, we will discuss ...", "Let me walk you through ...", "As we will see, ...", "Below is a breakdown of ...", an outline paragraph that only lists section numbers, and at sentence level "It is worth noting that", "It should be emphasized that", "Notably," "Importantly," "Interestingly," at sentence start, "Let's dive in", "Here's what you need to know".
- Instead: start with the content: "Avoid writing: 'In this section we do the following…'. Just do the following." [Black 2024] Keep a signpost when it tells the reader what the section does in one sentence, as in "This section describes an automatic procedure for collecting annotated video data for human actions from movies." [E1: Laptev 2008 §2] A sentence-initial emphasis adverb is fine once per section when a number or contrast follows. [Best-Paper skill] Examples: "In this section, we will discuss the background information related to the topic of the report." [Wikipedia AISIGNS] → delete it and start with the first background fact. "It is worth noting that the model was never trained on stairs." (constructed) → "The model was never trained on stairs."
- Not a tell when: one sentence that names a section's job, a short roadmap inside a long section [E1 corpus], or an adverb that carries a real contrast, as in "Interestingly, HoGs perform better than HoFs for all real-world actions except for answering the phone." [E1: Laptev 2008 §4.1]

## 5. Level 3: sentence

**L3.1 Uniform sentence length** (B). In corpora that mix registers, this is the most replicated difference between model and human text. Human writers put a short sentence at a turn and a long one where reasoning chains. [Desaire 2023; Reinhart 2025] In papers the human spread is moderate too (median coefficient of variation 0.42–0.48, `ranges.md`), so judge a paper by its turns and by runs of same-shape sentences, not by the spread alone. [textstats validation] Looks like: every sentence 18–25 words long, the same "X, and Y" or "X, while Y" shape again and again.
- Instead: vary length by varying the sentences, never by chopping them. [avoid-ai-writing] Give a turn its own short sentence and let a qualified claim run long. Pre-2023 vision papers: median 19.8 words, standard deviation about 10.6, 8% of sentences under 10 words and 8% over 35. [E1 corpus] Example: "The proposed framework integrates temporal attention with spatial encoding to capture motion dynamics. This design enables the model to generalize across diverse datasets effectively. Furthermore, extensive experiments demonstrate consistent improvements over strong baselines." (constructed) → "We add temporal attention to the spatial encoder so that it captures motion dynamics. The model then generalizes across datasets. In all experiments it improves on strong baselines."
- Not a tell when: instructions and README steps, which are short by design.

**L3.2 Trailing participial clause** (B). The instruction-tuned grammar: GPT-4o uses present participial clauses at 5.3 times the human rate. [Reinhart 2025] The tail often carries an interpretation the facts do not support. [Wikipedia AISIGNS] In the abstracts and introductions of 55 award-winning CV/ML papers (2021–2025) about 8% of sentences end this way, against 32% in typical AI drafts. [Best-Paper skill] Looks like: ", highlighting the effectiveness of ...", ", paving the way for ...", ", making it suitable for ...", ", enabling real-time use".
- Instead: cut the tail, or name the relation with because, while, by, which or so. Put a consequence in its own sentence only if the evidence supports it. [Best-Paper skill] Example: "Our model outperforms all baselines, highlighting the effectiveness of the proposed attention mechanism and paving the way for real-time applications." (constructed) → "Our model outperforms all baselines." A claim about the attention needs an ablation, and a claim about real time needs a speed number.
- Not a tell when: the clause carries a number or a specific inference, and such tails stay rare: about 1 sentence in 40 in pre-2023 papers (1.9% in E1, 3.3% in E2, 2.9% in E3). Example: "We show by experiments (Fig. 7) that the learned residual functions in general have small responses, suggesting that identity mappings provide reasonable preconditioning." [E3: He 2016 §3.1] The empty kind (", highlighting the importance of ...") is always a tell. [E1 corpus] [E2 corpus] [E3 corpus]

**L3.3 "Not X but Y" family** (A when the negative half is something nobody claimed). "The negative half names something no one claimed, so the positive half sounds larger. It adds weight without adding a claim." [humanizer] Claude leads points with what something is not [claude-code #77136]: Sonnet and Opus produce the figure at 37 and 46 per 10,000 words in oratory against 14.9 for humans. In encyclopedic, news and informal-answer prompts the rate is near or below the human one. [Boggia 2026] On English web pages the shape rose from 0.87 to 2.36 per 10,000 words between January 2023 and January 2026. [Pew 2026] Looks like: "not just X, but Y", "It's not X, it's Y", "This is not a course. It is a journey of transformation." [Boggia 2026], "X rather than Y" as emphasis, "Not a bug. Not a feature. A design flaw.", a clipped tail ("..., no guessing"), "No fluff, no filler, no jargon."
- Instead: state Y. Example: "This does not mean every choice is equal. It means there is no external system that confirms which choice is right." → "The choices differ, but no outside system will tell you which one is right." [humanizer]
- Not a tell when: the contrast is itself the finding, or the negative half corrects a belief the reader holds. Both halves then carry information: "Sintel was made for entertainment, not science." [E2: Butler 2012 §1] "The speed-up does not come from the smaller network; it comes from caching the encoder output (Table 5)." (constructed). Award introductions use such contrasts in a median of 3% of sentences, typically one for the thesis. [Best-Paper skill]

**L3.4 Colon reveal** (A). The colon stages an ordinary noun as a discovery. [anti-slop] Looks like: "The result: a 40% drop in error.", "The catch: it only works on weekends.", "Here's the thing: ...", "There's one thing slowing your releases down: manual QA." [anti-slop]
- Instead: put the subject first and state it. Example: "There's one thing slowing your releases down: manual QA." → "Manual QA slows your releases down." [anti-slop]
- Not a tell when: the colon introduces a list, an explanation, a definition or an equation. Pre-2023 vision papers use about 1.9 colons per 1,000 words. [E1 corpus]

**L3.5 Question, then its answer** (A). A question the reader did not ask, staged to be answered at once. Questions as such are human: expert writers use 5.55 rhetorical questions per argumentative essay against 2.28 for models, in one study. [Saying More 2026] The tell is the hook that the next words answer. Looks like: "The result? Devastating.", "Why does this matter? Because ...", "Is it worth the price? Honestly? It depends ...", "Is it fast? Yes."
- Instead: state the answer. Example: "Why does this matter? Because every minute of downtime costs you customers." → "Every minute of downtime costs you customers." [anti-slop]
- Not a tell when: the question is the reader's real question and the text works through it, as in an experiment framed as a question ("How important is the history encoding for VLN?" [E1: Chen 2021 §4.2]) or a FAQ entry.

**L3.6 Triads by reflex** (B). Three items sound complete. Four 2025–2026 models use tricolon at about twice the rate of expert human writers (7.13 against 3.73 per 1,500-word essay). [Saying More 2026] Willison calls a colon into exactly three items "The most common shape LLM prose uses to sound concrete." [Willison] Looks like: "fast, efficient, and reliable", "impairs attention, corrupts consolidation, and destroys the brain's capacity" [Saying More 2026], three parallel examples followed by a lesson, three short sentences of one shape in a row.
- Instead: count the real items and write that number. One developed example often beats three listed ones. Two or four items are fine. Example: "X is a powerful, flexible, and easy-to-use library for 3D human pose estimation." (constructed) → "X is a library for 3D human pose estimation." The three adjectives carried no fact.
- Not a tell when: there are exactly three things. Pre-2023 papers contain triads too, so check the rate against `ranges.md`.

**L3.7 Paired adjectives** (B). A measured template. In movie meta-reviews generated by two open models, "is a ADJ and ADJ" (as in "is a poetic and visually stunning film") occurs in 80 of 500 texts for Mistral-7B, and "is a ADJ and ADJ NOUN" in 103 of 500 for OLMo-7B. [Shaib 2024] Looks like: "a poetic and visually stunning film" [Shaib 2024], "both magical and thought-provoking", "simple yet effective", "a novel and efficient framework".
- Instead: keep the adjective you can support and give its evidence in the same sentence. Example: "We propose a simple and effective baseline." (constructed) → "We propose a simple baseline." Add the evidence when the source has it. A human model of a claim with its evidence and its price: "Our method improves the speed of video feature extraction, feature encoding and action classification by two orders of magnitude at the cost of minor reduction in recognition accuracy." [E1: Kantorov 2014 abstract]
- Not a tell when: each adjective names a separate measured property ("fast and light: 8 ms and 2 GB", constructed).

**L3.8 Staccato fragments** (A for runs of three or more). A row of fragments manufactures emphasis. In Claude prose it is "the most common tic and the least discussed, since each instance reads fine alone". [explainx 2026] It is also the main artifact of humanizer rewrites. [avoid-ai-writing] Looks like: "It had no preference for symmetry. No aesthetic prior. No nostalgia for human taste.", "Not a detail. A design decision.", "every. single. day."
- Instead: join the fragments into a sentence that states the relation. Example: "Then AlphaEvolve arrived. It had no preference for symmetry. No aesthetic prior. No nostalgia for human taste. The old rules were gone." → "AlphaEvolve had no preference for symmetry or for designs that look human-made, so the old rules stopped applying." [humanizer]
- Not a tell when: one short sentence at a turn carries a new fact, as in "The inverse holds for KTH actions." [E1: Laptev 2008 §4.1], or informal chat, where fragments are the register.

**L3.9 Salience flags** (A). The sentence tells the reader that something matters instead of giving the consequence. It is Claude's most frequent tell category in one 2026 evaluation: 1.67 per 1,000 words for Opus 5 and 0.93 for Opus 5.5. [Arize 2026; explainx 2026] Looks like: "This matters.", "That distinction matters.", "Here's the part that surprises people.", "This is the interesting part.", "the whole point", "It's worth stating plainly: X.", "worth naming", "That's not nothing."
- Instead: delete the flag. If the stakes are real, state the consequence. Example: "Retries are not idempotent. This matters." (constructed) → "Retries are not idempotent, so a retry can charge the customer twice." when the source names that consequence. [avoid-ai-writing]
- Not a tell when: almost never in writing. A talk may flag one point once.

**L3.10 False agency** (B). An inanimate subject with a verb that needs a mind hides the actor. [anti-slop; stop-slop] Looks like: "the data tells us", "the decision emerges", "the network tries to understand the scene", "The dashboard understands what your team needs". [anti-slop]
- Instead: name the actor, or use a verb a machine can perform. Example: "The model decides when the foot touches the ground." (constructed) → "The model predicts when the foot touches the ground."
- Not a tell when: the verb is mechanical: "the report shows", "Table 2 shows", "the function returns".

**L3.11 Copula avoidance** (B). Tuning pushes away from plain "is", "are" and "has". Their frequency fell by more than 10% in arXiv abstracts in 2023. [Geng & Trotta 2024] One copula-swap pattern ("serves as", "stands as", "boasts", "represents a") runs at 277–307 per million words in GPT-4o and GPT-4o mini output against 36 in matched human text. [avoid-ai-writing] Looks like: "serves as", "stands as", "functions as", "represents a", "boasts", "features", "offers", "holds the distinction of being".
- Instead: "is", "are", "has", or a verb that names the action. Example: "This module serves as a crucial component that plays a pivotal role in ensuring temporal coherence." (constructed) → "This module keeps consecutive frames consistent."
- Not a tell when: the verb is literal ("the server functions as a cache only in offline mode", constructed).

**L3.12 Nominal style** (B). Instruction-tuned models use nominalisations at 1.5–2 times the human rate (GPT-4o 2.1 times), plus more attributive adjectives and longer words. [Reinhart 2025; Nieth 2026] The action hides in a noun and the actor disappears. Looks like: "The utilization of temporal attention enables the improvement of tracking performance." (constructed), and "These schemes can help to reduce deforestation, habitat destruction, and pollution, while also promoting sustainable consumption patterns." (Llama 3 70B Instruct output) [Reinhart 2025]
- Instead: put the action in the verb and a character in the subject. [Williams & Bizup 2015] Example: "The utilization of temporal attention enables the improvement of tracking performance." → "Temporal attention improves tracking."
- Not a tell when: the noun names a defined technical object ("pose estimation", "batch normalization"). Human papers use nominalisations too. The tell is density.

## 6. Level 2: phrase

**L2.1 Stock phrases** (B). Fixed chunks that fit any topic and carry no claim. Most part-of-speech templates in model output (76%) also occur in pre-training data and survive tuning. [Shaib 2024] Looks like: "when it comes to", "in the realm of", "simple yet effective", "extensive experiments demonstrate the effectiveness", "Our results provide new insights into" (22,000 times more frequent in AI than in human text, in one vendor's data). [Best-Paper skill; Pangram 2025]
- Instead: delete the chunk and write what the sentence claims. Example: "When it comes to inference speed, our method is highly efficient." (constructed) → "Our method is fast." Add the measured speed if the source has it.
- Not a tell when: the phrase is the plain way to say it ("in order to", "the fact that" are more common in human Wikipedia text than in AI text). [Wikipedia AISIGNS]

**L2.2 Significance claims** (A). The text calls an ordinary fact important instead of showing a consequence. "The subject becomes simultaneously less specific and more exaggerated." [Wikipedia AISIGNS] Looks like: "stands as a testament to", "plays a crucial role", "marking a pivotal moment", "reflects broader trends", "sheds light on", "bridges the gap", "of paramount importance".
- Instead: keep the fact and drop the significance. If the sentence still works without the clause, delete the clause. [humanizer] Example: "The Statistical Institute of Catalonia was officially established in 1989, marking a pivotal moment in the evolution of regional statistics in Spain." [Wikipedia AISIGNS] → "The Statistical Institute of Catalonia was established in 1989."
- Not a tell when: the importance is the claim and the sentence gives its evidence ("Removing the module doubles the error (Table 4).").

**L2.3 Vague attribution and vague connection** (A). The model presents one or two sources as a consensus, or avoids committing to a relation. [Wikipedia AISIGNS] Human scientists name the scientist, while models write "others" and "researchers". [Desaire 2023] Looks like: "Researchers have shown that ...", "Experts argue", "Studies show", "Many methods exist [3, 7, 9, 12, 15].", "He later became associated with musical education in Knokke-Heist, where he taught violin". [academic-humanizer; Wikipedia AISIGNS]
- Instead: name the author and what they found, or say what the relation is. Example: "Many methods exist [3, 7, 9, 12, 15]." → "The closest prior method is TabNet [7], which encodes all features jointly; we instead condition on feature-type metadata." [academic-humanizer] (the after uses facts from the source paper)
- Not a tell when: "associated with" states a statistical correlation, or a citation is missing in informal text. [humanizer]

**L2.4 Container phrases** (B). An abstract "container of" noun names a quality or an emotion pair instead of the thing. Professional writers edited out 27–54% of these templates in LLM paragraphs (GPT-4o, Claude 3.5 Sonnet, Llama 3.1 70B). [Chakrabarty 2025] Looks like: "a sense of", "a mix of pride and relief", "the weight of", "a wide range of", "a variety of", "the fabric of daily life", "the complex interplay between".
- Instead: name the things or give the count. Example: "We evaluate on a wide range of datasets." (constructed) → "We evaluate on three datasets (ImageNet, CIFAR-100, and iNaturalist)." when the source lists them. [academic-humanizer]
- Not a tell when: the container is literal ("a range of 2–6 m", "a mix of synthetic and real images").

**L2.5 Hedge stacks and performed hedging** (B). Two failures with one cause: the hedge does not match the evidence. Models under-use calibrated hedges (ChatGPT-4 essays have 7.46 hedges per 1,000 words against 21.25 for students, and GPT-4 essays 0.00 epistemic markers against 0.06) and over-use generic ones: performed hesitancy runs at twice the human density. [Jiang & Hyland 2026; Herbold 2023; Saying More 2026] Looks like: "could potentially", "may possibly", "it is important to note that this may potentially help", "is deeply nuanced and admits no easy answers", "It depends on how one defines ...", "somewhat better and relatively robust". [Saying More 2026; academic-humanizer]
- Instead: one hedge per claim, next to its condition, with the source of the uncertainty: scope, sample, untested case. Example: "The method could potentially generalize to some extent to other skeletons." (constructed) → "The method may generalize to other skeletons." Add the reason for the doubt when the source gives it ("we tested only SMPL").
- Not a tell when: the hedge is calibrated and carries its reason ("This could be due to ...", on an interpretation, while measurements are stated flatly). [E1 corpus]

**L2.6 Intensifier plus adjective** (B). Emphasis without content. Intensifiers work like hedges and invite doubt. [Williams & Bizup 2015; Pinker 2014] Looks like: "extremely important", "highly effective", "truly remarkable", "significantly better" without a test, "genuinely useful", "This is wrong, full stop."
- Instead: give the number, the test or the comparison, or delete the intensifier. Example: "Our method is significantly faster." (constructed, no test in the source) → "Our method is faster: 8 ms against 31 ms per frame." when the source gives the timings. Otherwise write "Our method is faster."
- Not a tell when: "significantly" reports a statistical test. Wikipedia observes that humans use "very", "perhaps" and "tends to" more than AI does. [Wikipedia AISIGNS]

**L2.7 Chat leftovers** (A). Wrappers written for a chat partner, left in an artifact or in an answer. [Wikipedia AISIGNS; humanizer] Looks like: openers ("Great question!", "Certainly!", "You're absolutely right!"), closers ("I hope this helps", "Let me know if you'd like me to expand on any section."), offers ("Would you like me to ...", "I can also ..."), "Here is a ..." before the content.
- Instead: delete the wrapper and keep the content. End when the content ends. Offer a next step only when it is specific and useful to this reader. [Anthropic system prompts] Example: "Certainly! Here is the revised abstract. Let me know if you need any changes." (constructed) → the abstract alone.
- Not a tell when: a direct reply to a person, where one sentence of real coordination is needed ("I did not run the tests.").

## 7. Level 1: word

A listed word is a prompt to check whether it carries meaning in this sentence. Single words are tier B or C, and a cluster of several in one paragraph is a strong sign. [Wikipedia AISIGNS] Technical senses are always fine: "robust statistics", "robust estimator", "novel view synthesis", "keypoint", "key frame", "loss landscape", "significant" with a test, "associated with" for correlation. Full lists with sources are in `llm-word-lists.md`.

| Group | Examples | Tier | Instead | Status |
|---|---|---|---|---|
| Fading rare words | delve, tapestry, intricate, meticulous, pivotal, underscore, realm, testament, commendable, garner, boast, vibrant | B | The plain word for the action, or nothing | Fell after 2024 publicity, still strong in clusters [Geng & Trotta 2025; Kobak 2025] |
| Rising glue words | additionally, furthermore, crucial, significant, highlight, potential, enhance, comprehensive, notably, particularly, various, role, insights | C | Check density and cut the ones that do no work. Pre-2023 vision papers: moreover + furthermore + additionally about 0.6 per 1,000 words [E1 corpus] | Current [Juzek 2026; Kobak 2025] |
| Inflated verbs | showcase, leverage, utilize, facilitate, harness, foster, empower, streamline, elevate, navigate (figurative), unlock, embark, and enables, allows or provides without the mechanism | B | use, help, run, start, handle. For "enables", say how the method does it | Current [Wikipedia AISIGNS; asd-ste100-skill; Black 2024] |
| Intensifiers and boosters | truly, deeply, remarkably, incredibly, extremely, undeniably, genuinely, crucially, fundamentally, significantly (no test) | B | A number, or nothing | Current [Arize 2026; Jiang & Hyland 2026] |
| Abstract nouns as metaphors | landscape, ecosystem, paradigm, journey, synergy, interplay, realm, beacon, framework (as praise) | B | Name the field, the parts or the system | Current [Wikipedia AISIGNS; Durand] |
| Praise adjectives | novel, comprehensive, robust, seamless, state-of-the-art, cutting-edge, groundbreaking, innovative, efficient | B | In a paper, only with the concrete follow-up in the same sentence: what is new, which benchmark, how fast [Best-Paper skill] | Current |
| Claude-specific words | load-bearing, earns its keep, honest (on non-agents), genuinely, quietly, the unlock, wedged, "prose" for text, hand-waving, oracle, constellation | A for the metaphorical uses | The literal phrase | Opus 5 era, reduced in Opus 5.5 [Arize 2026; claude-code #77136] |

Example: "We leverage a comprehensive set of features to enhance robustness." (constructed) → "We use 40 features; with them, accuracy drops by 2 points instead of 9 under label noise." when the source gives those numbers. Otherwise write "We use a large feature set to make the model more robust." and ask for the numbers.

## 8. Genre notes

The positive rules for each genre are in `paper.md`, `readme-and-docs.md` and `web-page.md`. This section lists the tells that are typical of each genre.

Academic paper.
- Abstract: generic opener (L5.3), significance hype ("paves the way for", "sheds light on"), "extensive experiments on a wide range of datasets", "Our results provide new insights into". [academic-humanizer; Pangram 2025]
- Introduction: every move realised and the gap overstated (L5.2) [Sadallah 2026], bold-label contribution bullets (L4.3), contributions as activities ("We conduct extensive experiments") instead of refutable claims. [academic-humanizer]
- Related work: citation dumps and "researchers have shown" (L2.3), one paragraph per method family that could be reshuffled (L5.1). Organise by what each line of work lacks that this paper supplies. [interpretation]
- Peer review: generic praise adjectives ("commendable", "meticulous" and "intricate" are 9.8, 34.7 and 11.2 times more likely in ICLR 2024 review sentences than before ChatGPT) [Liang 2024b], and no reference to a specific section, table, figure or related paper, which human reviews contain. [Yu 2026]
- Keep: "we", passive voice in methods, calibrated hedges, semicolons, an occasional triad, domain terms. Neutral and precise is the human voice of a paper. [academic-humanizer]

README and docs.
- Emoji headers, bold-label feature bullets ("**Blazing Fast:** Optimized for performance"), triads of praise, "Whether you're a beginner or an expert ...", a self-referential opener ("This README provides a comprehensive guide to ..."), boilerplate "Contributions are welcome!", closing pleasantries ("Happy coding! 🎉"), a roadmap of vague promises, docs that restate the code, diff-anchored docs (L5.9). [slategit 2026; GitLab style; humanizer]
- The marketing register predates LLMs in READMEs: "Blazingly fast" (fzf) and "Flexible and powerful" (einops) appear in pre-2023 READMEs, and "Pull requests are welcome" is template text from makeareadme. [fzf README, 2022-12-17; einops README, 2022-12-27; makeareadme] It is banned as a register, because it gives the reader no fact. It is not evidence of machine writing.

Web page and marketing register.
- Launch copy ("Meet X, your new favorite ..."), "unlock", "unleash", "supercharge", "seamless", hooks ("The result?", "Here's the kicker:"), brochure adjectives ("nestled", "breathtaking", "in the heart of"), "Imagine a world where ...". [avoid-ai-writing; anti-slop; Wikipedia AISIGNS]
- A project page for a paper states what the method does, one result with a number, and links. [interpretation]

## 9. Claude-specific patterns

These are documented for Claude models (Claude 3.5 to Opus 5.5 and Fable). Model names and numbers keep the scope of their source. The fix column assumes the rest of the catalog. Salience flags (L3.9), "It is not Y. It is X." (L3.3) and changelog-style rewrites (L5.9) are entries above.

| Pattern | What Claude does | Fix |
|---|---|---|
| Em dash rate depends on model and instruction | Essays, default: Opus 4.6 9.09, Sonnet 4 8.29, Haiku 3.5 7.51 dashes per 1,000 words. Under an "avoid markdown" instruction: 0.19, 1.31 and 0.18. Human mean 3.23, range 0.33–17.12 across writers. [Freeburg 2026] Opus 5: 12.9 per 1,000 words in one corpus and 2.92 in another. Opus 5.5: 0.05 and 0.015. [Arize 2026; Graphite 2026] | Use the genre rate in `ranges.md`. Papers: none, or at most one per page. Web pages: about 3 per 1,000 words or fewer. Choose the punctuation that states the relation: comma for an aside, colon for an explanation, parentheses, or a new sentence. Zero by rule is off the human range too. [Wikipedia AISIGNS] |
| Meta-references to the source | "according to the text", "based on the text", "here's a summary" (Claude 3.5 Sonnet). [Sun 2025] | State the content. Name the source only when attribution matters, and then name it specifically. |
| "Appears to", "seems to" on observed facts | "Appears to" is among Claude's characteristic phrases [Sun 2025], and professional editors replace "seemed to amplify" with "amplified". [Chakrabarty 2025] | Plain verb for what was observed. Keep "appears" for an uncertain observation and say why it is uncertain. |
| Density mistaken for concision | Asked to be concise, the model writes shorter but cryptic text: noun stacks and clipped clauses ("Cap the study-lifecycle handlers so a hung study can't wedge the deep-link…"). [claude-code #77136; slhck 2026] | Concise means fewer ideas per sentence, not fewer words per idea. Write full noun phrases with articles and prepositions, and define a term before it modifies another. Example: "Contact-label dropout fixes the jitter-on-landing failure." (constructed) → "Randomly dropping contact labels during training removes the jitter that appears when a foot lands." |
| The "honest" family | "Honest caveat: X.", "The honest answer is ...", "honest framing", "an honest shape", "flagged honestly". [slhck 2026; avoid-ai-writing; claude-code #77136] | Delete the frame and keep the disclosure: "I have not tested this on Windows." For a non-agent, name the property ("unsmoothed curve") or delete the adjective. |
| "Genuinely" and verdict intensifiers | "genuinely", "crucially", "full stop", "the single most important". Verdict intensifiers 1.10 per 1,000 words in Opus 5, 0.38 in Opus 5.5. [Arize 2026] | Delete, or give the number that makes the verdict. |
| Mannered metaphors | "load-bearing", "earns its keep", "is doing a lot of work", "the unlock", "the trap is", "a dial worth turning" for "a parameter worth varying". "Mannered prose" score: Opus 5 16.75, Opus 5.5 10.57, humans 6.65. [Anthropic Fable 5.1 guide; Graphite 2026; Arize 2026] | "When a literal phrase is available, use it." [Anthropic Fable 5.1 guide] Example: "This assumption is load-bearing." (constructed) → "The proof depends on this assumption." |
| Invented jargon | "prose" for text, "hand-waving", "reflexive hedging", component names such as "oracle" and "constellation" carried through a document. [claude-code #77136] | Use the established term. Define a new term once, or describe the mechanism instead. |
| Argumentative framing | "here's where I'd push back", "here's where I'd hold the line", "the trap is". [claude-code #77136; Arize 2026] | State the disagreement and its reason in one plain sentence. |
| Length | Opus 5 replies and written files run longer than earlier models'. [Anthropic Opus 5 guide] | Match length to the content. Write no filler sections and no redundant summaries. |
| Suppressing one tell raises another | Opus 5.5 cut dashes almost to zero but uses about 2.5 times as many bold lead-in bullets and 35% more three-part lists than Opus 5. [Arize 2026] | After fixing one pattern, re-check all levels, especially L4.3 and L3.6. |
| Unicode arrows in prose | "Input → Processing → Output". [tropes.fyi] | Write the sentence. An arrow is fine as notation in a table, a diagram or a before → after pair. |

## 10. Caveats

- Markers reverse across model generations. Dashes: GPT-3.5-era text used fewer dashes than human scientists, and expert readers in 2024 described AI text as "avoiding dashes". GPT-4.1 and Claude 4-generation models used about 2.3 to 3.3 times the human mean in essays. Opus 5.5 uses almost none, and recent GPT models use fewer than professional writers. [Desaire 2023; Russell 2025; Freeburg 2026; Arize 2026] Lexical diversity: lower than human for GPT-3.5, higher for GPT-4 (MTLD 108.9 against 95.7 in argumentative essays). [Herbold 2023] Runs of three sentences with the same opener are rarer in GPT-4o (17–21 per million words) than in human text (151.5). [avoid-ai-writing] A rule built on one era's marker fails on the next.
- Detectors are biased against non-native writers. Seven detectors flagged on average 61.22% of TOEFL essays as AI-written. Asking ChatGPT to "Enhance the word choices to sound more like that of a native speaker" cut that to 11.77%. [Liang 2023] Plain, predictable wording is shared by non-native writers and models, and ornate vocabulary is the other model marker. [Kobak 2025] For the owner, who is a non-native speaker writing for many non-native readers: plain exact words are right. "Native-like" ornate vocabulary is not the goal.
- The catalog describes tendencies, not proof. Most markers are corpus-level frequencies. People who judge by feel do little better than chance, while frequent users of LLMs are accurate as a group. [Jakesch 2023; Russell 2025] Use the catalog to improve a text, never to judge who wrote it.
- Human text after 2023 picks up model habits. Web pages roughly doubled their em dashes and their "AI vocabulary" between January 2023 and January 2026. [Pew 2026] The reference for ranges is pre-2023 human text (`ranges.md`).
- Detection and quality overlap but are different things. Most tells are old faults (vagueness, padding, clichés, monotony), so fixing them improves the text. A text that avoids every tell and has no point is still a bad text. [Wikipedia AISIGNS; interpretation]

## 11. Revision checklist

Story (level 5)
1. Can I state the point in one or two sentences? If not, stop and find it.
2. Could the first sentence open another text? Does the answer or result come first?
3. Swap test: does each paragraph depend on the one before?
4. Did I keep only the moves this reader needs, with no invented gap and no bare outline paragraph?
5. Does the ending add a fact, a limit or a next step, with no recap and no uplift?
6. Is the text about the thing as it is now, with no trace of the brief, the process or an earlier version?

Paragraph (level 4)
7. Does any paragraph end by restating itself?
8. Are lists used only for parallel items? No bold lead-ins, no emoji, no headers on short text, sentence-case headings?
9. Do paragraph lengths follow the content?

Sentence (level 3)
10. Do sentence lengths vary, with short sentences at turns and no runs of fragments?
11. Does each "not X but Y", colon reveal and self-answered question correct a real belief? If not, state the point.
12. Participial tails rare (about 1 sentence in 40 in a paper), each with a number or a specific inference, and none of the empty kind?
13. Triads only where there are three things, and no paired praise adjectives?
14. Plain "is" and "has", actions in verbs, actors named?

Phrase and word (levels 2 and 1)
15. No significance claims, salience flags, chat leftovers or vague attribution?
16. Does each hedge have its reason, with no stacks and no intensifier without a number?
17. Does each listed word carry meaning here? Technical senses are fine.

Final
18. On public text of 500 words or more, run `scripts/textstats.py` and read it for formatting habits and over-correction (`ranges.md`). It does not grade the text.
19. Over-correction: no new fragments, asides or invented specifics, and dashes and connectives at a human rate, not zero.
20. Fact check against the source: numbers, names, citations, hedge strength.
