# The academic paper, section by section

Load this file for any part of a research paper. Its card is enough to draft an abstract, an introduction, related work or a results paragraph. The library below the card is opened one section at a time, for a named problem.

## Card

### The reader

A paper's first reader is a reviewer who works in the area but not on this exact problem. They read fast, and by the end of the first page most of them hold a view that the rest of the paper will only confirm or shake. From the abstract they want to learn what was done, why it was needed and how well it works. The introduction has to convince them that the problem is real and still open for a specific reason, show them the idea that opens it, and give them enough evidence to take the main claim seriously. Related work tells them where the paper sits and how it differs from the closest work they already know. A results paragraph tells them what a number means, which a table cannot do on its own. Everything else serves the few readers who go further, and those readers look for it in the method, the experiments and the supplement. [Widom 2006] [Peyton Jones 2016]

### Before the first sentence

Write the idea of the paper as one sentence that a colleague could repeat a week later. It is usually the observation that makes the problem solvable, and almost never the list of components. Next to it, write the one to three claims a qualified reader could refute, each with the table or figure that supports it. If the idea and the claims do not fit in five lines, better sentences will not rescue the draft. [Black 2024] [Nanda 2025]

Then find the turn of the paper, the place where what the reader expects meets what the work found. The paragraphs before the turn build the expectation, and the paragraphs after it follow from the finding. Two forms of it from the exemplar papers, an expectation that fails and a difficulty that becomes the idea:

- "While this heuristic improves the accuracy of the recovered flow fields, it actually increases the energy of the objective function." [E2: Sun 2010 §1]
- "While presenting challenges, manipulations may also simplify the problem since the physics of contact restricts the space of valid hand-object configurations." [E1: Hasson 2019 abstract]

Last, decide what each part leaves to later sections. The notes you draft from are raw material and not an outline. Most of what they hold (per-dataset numbers, training details, every baseline, every task the method was tried on) belongs to the method and the experiments. Human authors select. In a study of linguistics introductions, 28% of the published originals omit a whole rhetorical move, and model-written versions put the missing moves back. The introduction of Laptev et al. (CVPR 2008) gives no result as a number. [Sadallah 2026] [E1: Laptev 2008 §1]

### Budgets and what to leave out

| Part | Length | Numbers | What good authors leave out |
|---|---|---|---|
| Abstract | 100–170 words, one paragraph | one or two: the headline result with its benchmark | the list of tasks and datasets, a second example of anything, implementation detail, links unless the venue asks |
| Introduction | 450–850 words in 5–8 paragraphs | 3–4 results at most, each carrying a claim | per-dataset results, a list of every task or dataset, training details, a roadmap paragraph, a contribution block that repeats the text above it |
| Related work | one paragraph per line of work, from a single paragraph (Laptev et al. 2008) to a section with run-in heads (He et al. 2016) | rarely any | one sentence per cited paper, criticism without credit |
| Results paragraph | two to five sentences on one observation | 0–2 per sentence | the rest of the table, which the reader can see |

The budgets are targets with about 15% of slack rather than ceilings, and the one motivating fact a reader needs is never cut to meet a count. The numbers they count are results, so a setting such as a batch size or a sampling rate, which belongs to the method, does not count against them. When the breadth of tasks is itself the claim, one short list of them stays. Costs and limits get a sentence or two of their own just before the end of the introduction, because hung on the end of a dense results paragraph they go unread. The last sentence of the introduction is the finding, its consequence or what it makes possible. It is not a limit, a method detail or a priority claim ("To our knowledge, this is the first ..."), which would spend that last position on the sentence a reviewer is least able to check. Spelling is American unless the venue or the existing text uses British. A paper draft carries no apparatus: no footnote, horizontal rule, heading inside a section or bold (a run-in head that the venue style uses is the one exception), and no title or author block unless the owner asks for one. A draft delivered as markdown uses `#` for the section titles and nothing more.

### The abstract

Most good abstracts move from the problem to the idea to the evidence, and the problem is in view by the second sentence. The first sentence makes a claim about this problem, either the fact that creates it or the setting in words that could open no other paper. What is missing and why comes next, then the idea stated as a mechanism, then one or two numbers with their benchmark and the condition under which they hold. An abstract of a quantitative paper that gives no number at all leaves out the evidence a reviewer looks for first. The last sentence is a result, or the code and data when the venue expects them. Generic impact never ends an abstract.

Within that shape, structures differ. Kantorov & Laptev (CVPR 2014) take six sentences: the status quo, a gap of the form "While X, Y prevents Z", two steps ("We address this issue and first ...", "We next ..."), the result with its price, and the scope of the validation. Yu et al. (Plenoxels, CVPR 2022) take five and have no problem sentence at all. They say what the method is, describe the representation, give the surprising property, report one number with its condition and end on a link. [E1: Kantorov 2014 abstract] [E2: Yu 2022 abstract]

The abstract states the main claim at its shallowest depth. The introduction states it again with its reasons, so the two need different words and different examples, and a sentence that appears in both is wasted once.

### The introduction

In about a page, the introduction has a few jobs, and good papers do them in different orders. The problem is in view within three sentences. A whole text may open with one short paragraph that sets the scene, but no more. The gap names the mechanism that keeps the problem open, as a mismatch, an anomaly, an open question or a practical barrier, because "no one has done X" gives the reader no reason to care. The idea arrives through that mechanism, so the reader sees why it should work before learning that it does. Enough evidence follows to make the main claim believable. Contributions belong in these paragraphs, and each claim has one home, so an "In summary, we make four contributions. First ... Fourth" block after it only repeats what the reader has just read. When the owner or the venue wants a list anyway, one sentence with inline numbers serves, or at most four bullets that are each a refutable claim. [E1 corpus] [E3 corpus] [Widom 2006]

Two structures show how far good introductions differ. He et al. (ResNet, CVPR 2016) take four paragraphs to reach one obstacle and its cause before the idea appears: depth matters, the old obstacle is solved, a new one (degradation) is measured, and a thought experiment shows that a deeper model has a solution by construction. Only then come the idea as a stated hypothesis, its cost (none) and the findings. Butler et al. (Sintel, ECCV 2012) argue by objection and answer over seven paragraphs. Datasets drive progress, but "Optical flow is different", so a film made for entertainment is repurposed for science. The obvious objection (is synthetic data realistic enough?) is asked and answered, a second risk is fixed, one headline number follows, and the contributions close in a single sentence. [E3: He 2016 §1] [E2: Butler 2012 §1]

### The argument in first sentences

Each paragraph advances the argument by one step, and its first sentence says which step. Read alone, the first sentences of a good introduction retell the paper. Here are the first sentences of the four paragraphs in the introduction of Laptev et al. (CVPR 2008), in order [E1: Laptev 2008 §1]:

1. "In the last decade the field of visual recognition had an outstanding evolution from classifying instances of toy objects towards recognizing the classes of objects and scenes in natural images."
2. "Existing datasets for human action recognition (e.g. [15], see figure 8) provide samples for only a few action classes recorded in controlled and simplified settings."
3. "Action recognition from video shares common problems with object recognition in static images."
4. "Building on the recent experience with image classification, we employ spatio-temporal features and generalize spatial pyramids to spatio-temporal domain."

The first paragraph credits datasets and methods with the progress in image recognition and sets out to carry both to video. The second takes up data and turns on a mismatch ("This stands in sharp contrast with the demands of real applications"). The third takes up method and ends on an open question, which the fourth answers. A first sentence that only announces a topic (constructed: "Another important aspect is temporal consistency.") moves the argument nowhere. Like every excerpt in this card, these sentences are verbatim from a paper published before 2023 and serve as models of form, so no sentence of theirs, and no run of eight or more of their words, goes into new text.

### Related work

Related work positions the paper by idea. Prior work is grouped by the assumption or the mechanism it shares, and each paragraph moves from what that line of work achieves, through what it assumes or misses, to how this paper relates to it. Credit comes before criticism, and the closest work is named with the difference in one precise clause: "This previous work, however, designs action-specific descriptors and, hence, its speed scales linearly with the number of action classes. In contrast, we design a generic action representation [...]" [E1: Kantorov 2014 §2]. Prior work is described in the present tense, and citations stay in parentheses, so that every sentence still reads correctly with them removed. A claim to be first needs a search backward in time, and the exemplars rarely make one. [Black 2024] [E1 corpus] [E2 corpus]

### A results paragraph

A results paragraph moves from observation to explanation to consequence. It says what the data show, why, and what follows for the claim. It carries only the numbers its sentences need, one or two per sentence at most, and names the table that holds the rest. When there is no table, the numbers go into the sentences, grouped so that no sentence carries more than two comparisons, and the paragraph still moves from observation to explanation to consequence. A passage of the experiments section delivered on its own gets a plain `#` title that names what it shows. Measurements are stated flat, and only the interpretation is hedged ("suggests", "could be due to"). An expectation that failed is reported in plain words. Laptev et al. fit an observation, a contrast and its explanation into three sentences: "Interestingly, HoGs perform better than HoFs for all real-world actions except for answering the phone. The inverse holds for KTH actions. This shows that the context and the image content play a large role in realistic settings, while simple actions can be very well characterized by their motion only." [E1: Laptev 2008 §4.1] [Best-Paper skill]

### Voice

Choose a voice before drafting and keep it through the text. Three serve most papers in this area.

- The Laptev-group voice, the default for the owner's papers. It opens on a concrete fact, states the gap as a mismatch with real data, gives each claim its evidence or its price in the same sentence, uses plain verbs (address, study, use, evaluate) and ends flat. "Our method improves the speed of video feature extraction, feature encoding and action classification by two orders of magnitude at the cost of minor reduction in recognition accuracy." [E1: Kantorov 2014 abstract]
- Plain and exact, as in He et al. Short declarative sentences carry one driving question, a measured anomaly and a hypothesis named as such, with very few connectives. "Deeper neural networks are more difficult to train." [E3: He 2016 abstract]
- A thesis against the default, as in Kanazawa et al., or its question-driven form in Recht et al. It names the belief the paper corrects, gives the evidence, and labels opinions as opinions. "We argue that these joints alone are not the full story. Joints are sparse, whereas the human body is defined by a surface in 3D space." [E2: Kanazawa 2018 HMR §1]

Keep the default unless the paper rests on one clean idea with strong numbers, which suits the plain voice, or corrects a belief that readers hold and tests it, which suits the thesis. A voice may change by section (a vivid first paragraph, then a plain method and plain results), never from sentence to sentence. voices.md describes the other voices and their settings.

### What generated drafts get wrong

1. Every fact of the notes appears somewhere. Select for the reader, and leave the rest to the method, the experiments or the supplement.
2. One results paragraph carries six to eight numbers. Keep the one or two that carry the claim and name the table.
3. The text is a flat sequence of true statements with no turn. Find the turn before drafting and give it the first sentence of a paragraph.
4. Sentences reuse the wording of the notes, or reach for a stock hook or a colon reveal (two from generated drafts: "The weak point of this recipe is ...", "Its main value is what it reveals: ..."). Write each sentence for its place, and state the fact with its own subject and verb.
5. Apparatus creeps in: a footnote, a rule, a heading inside a section, bold, an ordinal contribution block, a title and author block, a `[TODO]`. Leave all of it out. A missing citation or number stays out of the text and is named in the reply to the owner. Simple arithmetic on given numbers (a difference, a ratio, "more than doubles") is fine when both inputs are in the text or the material, and nothing else is derived. Spelling drifts to British as well, and a US venue needs American.
6. The abstract and the introduction repeat each other's sentences or examples. Give each the main claim at its own depth, in its own words.
7. Claims are over-sized ("in every case", "the best"), or, in the opposite direction, every sentence is hedged. Keep the scope words and the numbers, and hedge only interpretations. A paraphrase keeps the strength of its source, so "not understood" does not become "nobody yet knows", and a tie is reported as a tie ("matches the best method with 3D input"), not as a win.

### Last check, read as the reviewer would

1. After the abstract alone, could a colleague repeat the idea in one sentence?
2. Where is the turn, and which paragraph's first sentence carries it?
3. Read alone, do the first sentences of the introduction make the argument, and does its last sentence state the finding or what it makes possible?
4. Is each part near its budget, does the abstract give its headline number, and does every number in the abstract and the introduction carry a claim?
5. Does any sentence or example appear twice, or echo the wording of the notes?
6. Does the text contain anything you were not given (a citation, a number, a link, an example), a `[TODO]`, any apparatus, or British spelling meant for a US venue?

## Contents

The library assumes the card. Open the section for the problem at hand. Choosing a voice is in voices.md, the narrative method (problem as engine, openings, through-line, outline) in story.md, machine-sounding patterns in llm-tells.md, and verbatim models by function in exemplars-laptev.md and exemplars-papers.md.

1. Before the first sentence
2. Title
3. Abstract
4. Introduction
5. Related work
6. Method
7. Experiments
8. Limitations and failure cases
9. Conclusion
10. Figures and captions
11. Tables
12. Supplementary pointer sentences
13. Rebuttal or response letter
14. What editing by a strong senior author keeps
15. Consistency across the paper
16. Habits of real papers not to copy
17. Pre-submission checklist

Each part below has the same blocks. Job: what the part does for the reader. Moves: what good papers do, with the options they show. Models: pointers to verbatim excerpts in the exemplar files, plus the few excerpts held only here. Measured: habits counted in the exemplars. Machine version: the typical generated draft and how to avoid it. Choices: open decisions and how to make them.

## 1. Before the first sentence

The prose can only carry what is decided here. The card covers the idea, the claims and the turn. This section adds the tools. [Black 2024] [Nanda 2025]

- Claim shapes. Useful templates are `Method X beats Y on task Z by metric M`, `Behavior A is explained by mechanism B` and `Technique C fails when D holds`. "We study X" names an activity and makes no claim. [Nanda 2025] [Peyton Jones 2016]
- The one idea. Black's shape: the field works on X and on Y separately, and doing both together makes the problem easier. [Black 2024]
- Evidence per claim. Build a claim map before drafting. Every claim in the abstract and the introduction needs a row. A claim without evidence is cut. [Peng notes] [Master-cai]

| Claim | Evidence (table, figure, section) | Status |
|---|---|---|
| one refutable sentence | where the reader will find the support | supported / needs evidence / missing (named in the reply) |

- Facts on the table. List the numbers, datasets, baselines, citations and figures that exist. Never invent any of them. Never fill a missing mechanism with abstract nouns ("module", "protocol", "state"). Leave a missing item out of the text and name it in the reply to the owner. Only when the text cannot stand without the item does one short `[TODO: ...]` stay, and the reply names it. [Best-Paper skill]
- Venue conventions. Check the page limit and the mandatory sections (limitations, broader impact, checklist). Check whether recent papers at the venue bullet their contributions, where related work sits, how long captions are, and the supplementary rules. ICLR and NeurIPS papers are terse and results-forward. Nature and PNAS are more expository. Use American spelling unless the venue or the existing text uses British. Follow the venue where it decides and this file where it does not. [academic-humanizer]
- Voice. Choose one with the card or voices.md and write its dial line before drafting.
- Outline. One line per paragraph, each line the paragraph's point sentence (story.md has the method). If the point sentences alone do not make the argument, the prose will not either. [Foerster] [Durand]

## 2. Title

Job. The title decides who reads the abstract and which reviewers the paper reaches. It must also work inside a citing sentence. [Durand] [Peyton Jones 2016]

Moves. The exemplars use six forms. Choose by what the contribution is.

| Form | Example (verbatim title) | Fits when |
|---|---|---|
| Task + method class | "Deep Residual Learning for Image Recognition" (He et al., CVPR 2016) | the method is the contribution |
| Finding as a sentence | "Masked Autoencoders Are Scalable Vision Learners" (He et al., CVPR 2022) | one finding carries the paper |
| Handle + colon + description | "Video Google: A Text Retrieval Approach to Object Matching in Videos" (Sivic & Zisserman, ICCV 2003) | a memorable name or analogy exists |
| "X as Y" reframing | "Ego-Pose Estimation and Forecasting as Real-Time PD Control" (Yuan & Kitani, ICCV 2019) | the idea is a change of formulation |
| Question to the field | "Do ImageNet Classifiers Generalize to ImageNet?" (Recht et al., ICML 2019) | analysis or re-evaluation |
| New task name | "Activity Forecasting" (Kitani et al., ECCV 2012) | the task itself is new |

A pun or a provocation is safe only with a descriptive subtitle that carries the search terms: "Keep it SMPL: Automatic Estimation of 3D Human Pose and Shape from a Single Image" (Bogo et al., ECCV 2016). "Plenoxels: Radiance Fields without Neural Networks" (Yu et al., CVPR 2022) puts the thesis in the subtitle. [E3: He 2016] [E3: He 2022] [E3: Sivic 2003] [E3: Recht 2019] [E2: Yuan 2019] [E2: Kitani 2012] [E2: Bogo 2016] [E2: Yu 2022]

Measured. Durand's paper titled "Billboard Clouds" went to the wrong reviewers. The next year it was accepted as "Billboard Clouds for Extreme Model Simplification". Hertzmann's range is two to ten words. [Durand] [Hertzmann]

Machine version. (constructed) "Towards Robust and Efficient Human Motion Understanding: A Novel Unified Framework". Every word is praise or hedge, and none says what the paper does. Name the task, the input and the mechanism or the finding. See llm-tells.md.

Choices. An acronym in the title needs a subtitle with the search terms. A name should be pronounceable and searchable: Black renamed SIMPLE to SMPL because email search returned too many hits. [Black 2024]

## 3. Abstract

Job. Let a reader decide in half a minute what was done, why it was needed, and how well it works. Ten times more people read the title than the abstract, and many stop after it. [Peyton Jones 2016]

Moves. The card gives the shape and two contrasting abstracts. Sentence-by-sentence outlines of four Laptev-group abstracts are in exemplars-laptev.md §6, and of six others in exemplars-papers.md §4. They differ in length and agree in shape: the gap within two sentences, then the idea, then evidence.

Other skeletons. Black's template runs goal → "Unfortunately" → "In contrast, we" → "While promising" → "Therefore" → evaluation. Kanazawa et al. (HMR, CVPR 2018) follows it. Filled mechanically, its first line ("X is widely used ...") becomes the generic opener. Fill it with a claim about the problem. For a broad journal, use Nature's summary-paragraph template ("Here we show ..."). Give one or two numbers when a headline number exists. Withholding it only teases the reader. [Black 2024] [E2: Kanazawa 2018 HMR abstract] [Nature summary] [Lipton 2018]

Models. First sentences that state the problem, and short obstacle sentences right before the fix: exemplars-papers.md §2.1–2.2 and exemplars-laptev.md §4.1–4.2.

Measured.
- In 55 award papers (2021–2025) the median abstract has 174 words and 7 sentences (p10–p90: 132–219 words, 6–9 sentences). The first sentence is the setting in 32, the method in 13, the gap in 7. The last sentence is a result in 21 and a release in 18. The card's budget of 100–170 words is shorter. Follow the venue when its recent papers run longer. [Best-Paper skill]
- Blinded reviewers described generated medical abstracts as "vaguer and more formulaic" than real ones. [Gao 2023]

Machine version. (constructed) "In recent years, human motion prediction has attracted increasing attention. However, existing methods still face significant challenges. To address this, we propose a novel framework that effectively captures motion dynamics. Extensive experiments demonstrate the superiority of our approach, paving the way for future research." Every sentence fits any paper. Name the specific limitation and its cause. State the idea as a mechanism. Give the number and the benchmark. When the material has no number, leave it out and say so in the reply. See llm-tells.md (genre notes, academic paper).

Choices.
- Draft the abstract first as a test of the story. Rewrite it last, after the numbers are final. [Foerster] [Nanda 2025]
- When one finding carries the paper, lead with it, as He et al. (CVPR 2022) do in their first sentence (exemplars-papers.md §2.5). Otherwise give context in one sentence, then the gap. [E3: He 2022 abstract]
- End with a code or data sentence when the venue expects one. Never end on generic impact.

## 4. Introduction

Job. Within about one page, the reviewer sees the problem, believes it is unsolved for a specific reason, understands the idea, and knows the main result. [Widom 2006] [Peyton Jones 2016]

Moves. The card gives the jobs and three real structures. Outlines of four Laptev-group introductions are in exemplars-laptev.md §5, and of six others in exemplars-papers.md §3. One more, not held there: Yu et al. (Plenoxels, CVPR 2022) need three paragraphs. The first gives NeRF's quality and its cost in numbers, then the claim with timings. The second gives the representation and the origin of the name. The third states the lesson for the field as a finding, with no contribution list. [E2: Yu 2022 §1]

All of these introductions state the problem by paragraph 2 and motivate the idea from a specific obstacle. They weave contributions into the narrative or count them in one sentence. [E1: Laptev 2007 §1] [E1: Laptev 2008 §1] [E2: Butler 2012 §1] [E2: Yu 2022 §1] [E3: He 2016 §1]

Other recurring moves:
- The turn "This stands in (a) sharp contrast with" (Laptev 2007 and 2008, Kantorov 2014). [E1 corpus]
- Numbered problems mapped to numbered fixes (Yuan & Kitani, DLow). [E2: Yuan 2020 §1]
- The reader's objection asked and answered (Sintel). [E2: Butler 2012 §1]

Models. Openings, problem statements, gaps, key ideas and contribution statements are in exemplars-laptev.md §4.1–4.5 and exemplars-papers.md §2.1–2.5. Topic sentences with their linking devices are in exemplars-papers.md §2.17.

Measured.
- The problem arrives by sentence 2–3 in the Laptev group and within sentences 1–3 in the 14 other exemplars, whatever the opening device. In 55 award papers (2021–2025) the gap first appears in paragraph 2 (median). [E1 corpus] [E3 corpus] [Best-Paper skill]
- Contribution lists: no bulleted list in 12 Laptev-group or 14 other pre-2023 introductions. In the Black, Kanazawa and Kitani set only Kanazawa et al. (ECCV 2018) uses three dash bullets. In 55 award papers 2021–2025: bullets 16, prose 17, no list 22. [E1 corpus] [E3 corpus] [E2 corpus] [Best-Paper skill]
- Verbs for own work: "we propose" occurs twice in Laptev's four first-author papers. "novel" occurs 0 times in his first- and last-author papers, and 0 times in 10 of the 14 other exemplar bodies. His verbs are address, introduce, present, investigate, study, use, evaluate, show, demonstrate, illustrate, follow. [E1 corpus] [E3 corpus]
- The gap is a mismatch, an anomaly, an open question or a practical barrier. A gap of evidence is the one form of "nobody has" that works: "there has been no demonstration that they are capable of generating high quality samples" (Ho et al., NeurIPS 2020, §1). [E3 corpus] [E3: Ho 2020 §1]
- Humans select rhetorical moves and models cover them all. In a 2026 study of linguistics introductions, 28% of human originals omit an entire move. Where the original states no explicit gap or skips another step, 86–96% of generated versions add it. [Sadallah 2026]
- A concrete example (a scene, a failure case, a striking number, an analogy) sits in paragraph 1–2 of 36 of the 55 award papers. A separate "The rest of the paper is organized as follows" paragraph appears in 4. [Best-Paper skill]

Machine version. (constructed) "In recent years, 3D human pose estimation has attracted increasing attention due to its wide applications in AR/VR, robotics and healthcare. However, existing methods still face significant challenges in real-world scenarios. To address these challenges, we propose a novel framework. Our main contributions are summarized as follows: ..." followed by bold-label bullets. It gives a topic without a problem, a gap without a mechanism and a method without an idea. Start from the concrete failure or fact. Name what current methods assume. State the observation that makes the idea work. Weave the contributions into the prose. See llm-tells.md.

Choices.
- Contributions: woven into the prose by default, so that each claim has one home. Do not add an "In summary, we make N contributions. First ..." block when the introduction already states them. When it does not, or when the venue habit wants a summary, one sentence with inline numbers is enough, as in Sun et al. 2010 (exemplars-papers.md §2.5). Use bullets only when the owner asks or recent papers at the venue use them. Then make each bullet a refutable claim with a section pointer, at most 3–4 bullets, and no "extensive experiments" bullet. [Peyton Jones 2016] [interpretation]
- Limitations in the introduction: state a weakness here when it limits the main claim, as Ho et al. do with log likelihoods in §1. Otherwise put limitations in their own section. [E3: Ho 2020 §1]
- Opening device: a concrete fact or number (Laptev group), the goal (Black), "Consider the image of ..." (Kanazawa) or an application with named users (Kitani). Other exemplars open on a history, a question or a story. Choose the device that carries the problem. See voices.md.
- Roadmap paragraph: omit it. If the venue habit wants one, give a reason for each section, as Laptev (IJCV 2005) does: "As events often have characteristic extents in both space and time [...], we investigate [...] in Section 3." [E1: Laptev 2005 §1] [Peyton Jones 2016]

## 5. Related work

Job. Teach the lines of work the paper belongs to, credit them, and show where each stops relative to this paper. A list of citations does none of this. [Black 2024] [Huang tips]

Moves. The card gives the paragraph shape. Laptev & Pérez group prior work by its assumption and say what the assumption costs. Credit concurrent work by name. Trace old ideas to their source.

Models. exemplars-laptev.md §4.11 and exemplars-papers.md §2.12 hold an assumption with its cost, the closest work with its exact difference, concurrent work credited, a balanced verdict on a whole family, and credit before critique.

Measured. Claims of being "first" are rare in the exemplars and hedged when present ("To the best of our knowledge" in Kitani et al. 2012 and Rhinehart & Kitani 2017). Black observes that such claims often rest on reading only recent work. Search backward in time before making one. [E2 corpus] [Black 2024]

Machine version. (constructed) "Many methods have been proposed for human motion prediction [3, 7, 9, 12, 15]. Li et al. [3] proposed X. Wang et al. [7] proposed Y. However, these methods suffer from several limitations." The paragraphs could be reshuffled with no loss, and no limitation is named. Write one paragraph per line of work and end it on the relation to this paper. See llm-tells.md.

Choices. Section 2 is the vision convention. It works when the introduction already states the gap and the idea. Put related work late, before the conclusion, when the comparisons need the method's vocabulary. Fold it into the introduction in a short paper, as Kanazawa et al. (ECCV 2018) and Kitani et al. (ECCV 2012) do. [Peyton Jones 2016] [Nanda 2025] [E2: Kanazawa 2018 CMR §1] [E2: Kitani 2012 §1]

## 6. Method

Job. An expert understands why each part exists and can reproduce it. [Hertzmann] [Durand]

Moves.
- Start with an overview: half a column and the overview figure. The figure is the hub for notation and sections.
- Problem setting: inputs, outputs, notation and assumptions. Say what is standard and what is new.
- One subsection per component: the need → the mechanism → why it works → details. The first sentence says what problem the component solves. The equation comes after it.
- Mark arbitrary choices as arbitrary and plumbing as plumbing. The reader then knows which choices are the contribution.
- Give each key concept as text, figure and equation. Black: "This is not redundant."

Options for the overview in the exemplars: modules in order (Girshick et al.), genus and difference (Loper et al., He et al. 2022), definition first (Plenoxels), a concrete data example before the formalism (Miech et al.), or a measurement before the design (Kantorov & Laptev). [E1 corpus] [E2 corpus] [E3 corpus]

Models. exemplars-laptev.md §4.6–4.8 and exemplars-papers.md §2.6–2.8 hold a position against the closest model in one sentence, a concrete datum before the formalism, a design that follows from a measurement, a promise of precision about a vague word, and what is old and what is new after an equation. One model held only here:
- "We ignore the fact that the forward process variances βt are learnable by reparameterization and instead fix them to constants (see Section 4 for details)." (Ho et al., NeurIPS 2020, §3). A decision stated as a decision. [E3: Ho 2020 §3]

Notation. Name a symbol in words wherever it appears ("the contact probability $c_t$"). Gloss it once with its meaning: "The state s represents a physical location in world coordinates s = [x, y] and the action a is the velocity a = [vx , vy ] of the actor." (Kitani et al., ECCV 2012, §3). Punctuate equations as parts of sentences. The equations must match the code. [Huang tips] [E2: Kitani 2012 §3] [Black 2024]

Measured. In the SMPL paper "the model/method" is the subject of 34 sentences and "our ..." of 9. Black-lab papers use "our" 3.7 times per 1000 words, Kanazawa and Kitani papers about 9. Black's edit: "The loss can be written as follows:" becomes "The loss is:". [E2 corpus] [Black 2024]

Machine version. (constructed) "Our framework consists of three key components. First, we leverage a novel spatio-temporal encoder. Then, a robust fusion module seamlessly integrates features. Finally, a decoder produces the output." These are steps without reasons and praise without content. For each part, say what problem it answers and why this design answers it. When the material does not say how a part works, leave the mechanism out and ask the owner. See llm-tells.md.

Choices.
- Sentence subject: "we" for decisions, the model or module for computation, the figure for what it shows. Constructed examples: `We fix the variances to constants.`, `The encoder maps each frame to a feature vector.`, `Figure 3 shows the failure on occluded hands.` [Black 2024] [Hertzmann]
- Naive solution first: do not stage a strawman just to patch it, because it makes the method read as an incremental fix. Motivate each design from a named challenge or a real failure. When the obvious approach is what people actually use, saying why it fails is fair: Girshick et al. reject regression and sliding windows with numbers. [Peng notes] [Shieber] [E3: Girshick 2014 §1]
- Derivations and implementation details: keep in the main text what the reader needs to follow the claims. Move the rest to the supplement with a pointer.

## 7. Experiments

Job. Each claim gets its evidence, and the reader learns what the numbers mean. Black: "A table of numbers is not enough — explain what the numbers mean." [Black 2024]

Moves.
- Setup: characterize each dataset before using it. Define each metric by its purpose and its direction (↑/↓). Include the simplest baseline. State fairness conditions once.
- Frame each experiment as a question. Laptev's own papers use indirect questions. Later group papers use literal question heads. Levine et al. number the questions and map each to one experiment.
- Write each result paragraph as observation → explanation → consequence (the card).
- Compare with prior work fairly, and say when numbers are not comparable.
- Change one thing at a time in ablations, and make the ablations mirror the claims.
- Show failure cases among qualitative results, and say how examples were selected when the material says so.

Models. exemplars-laptev.md §4.9–4.10 and exemplars-papers.md §2.9–2.11 hold experiments framed as indirect and literal questions, observation then explanation, thresholds in place of adjectives, a failed expectation stated plainly, and a fairness caveat about comparisons.

Measured.
- Hedges per 1000 words track the paper type. Method papers with strong tables: 2.9–3.5 (MAE, Normalized Cuts, ResNet). Analysis and position papers: 8.5–12.7 (Recht et al., Torralba & Efros, Lipton & Steinhardt). Laptev group: 3.1. The counts include frequency words such as "often". [E3 corpus]
- In the Laptev group, hedges sit on interpretations ("This could be due to the fact that ...", "may not always be the best choice"), while measurements are stated flat. [E1 corpus]
- "significant(ly)" carries its statistical sense in at least 7 of 10 uses in Sun et al., backed by a Wilcoxon test. Without a test, give the difference. [E2: Sun 2010 §4] [Best-Paper skill]
- Null results are reported, as in Bogo et al. 2016 (exemplars-papers.md §2.10). [E2: Bogo 2016 §4.2]
- Selection is disclosed: "Note that these are not curated and give a realistic impression of the detectors in action." (Girshick et al., CVPR 2014). [E3: Girshick 2014]
- In award papers a result sentence carries 0–2 numbers. More belong in the table. [Best-Paper skill]

Machine version. (constructed) "As shown in Table 1, our method significantly outperforms all baselines across all metrics, demonstrating its effectiveness and robustness." After (constructed; the numbers stand in for the ones the material gives): "On 3DPW our method lowers MPJPE from 81.3 to 74.0 mm (Tab. 1). The gain is largest on frames with occluded legs, where the motion prior has the most to add." See llm-tells.md.

Choices.
- Tense: past for what was done (`We trained on ...`), present for what the results show (`The model fails on ...`). Laptev's papers use the present for results throughout. Either works if the paper keeps one rule. [Best-Paper skill] [sciwrite]
- Heads: a question, a finding ("The more negatives, the better.", Miech et al., CVPR 2020) or a topic. Finding heads suit ablations. Question heads suit analyses. [E1: Miech 2020 §4.3]
- Pointing at results: lead with the finding and cite the figure or table in parentheses by default. "Figure N shows X" fits when the sentence's job is to direct the eye to a visual. Never write "In Figure N we show". [sciwrite] [Black 2024]
- Organization: one methods-then-results block, or one section per claim when each claim has its own experiment. Readers forget a method before they reach its results. [Nanda 2025]

## 8. Limitations and failure cases

Job. Show where the claims stop before a reviewer does. Readers think better of work that states its limits up front. [Nanda 2025]

Moves. For each limitation: the case that breaks → its cause → a fix or path. State scope restrictions with their reason and costs with their numbers. State a known weakness of the main claim early.

Models. exemplars-laptev.md §4.12 and exemplars-papers.md §2.13 hold a failure with its cause and fix, a limitation stated where it applies, a named task with a figure and a hedged cause, what was hand-made, and a weakness stated in the introduction.

Measured. None of the four Kitani-group papers has a limitation paragraph, and their conclusions are the thinnest in that set. Black: "It is vital to discuss the limitations or weaknesses of your method." [E2 corpus] [Black 2024]

Machine version. (constructed) "Although our method achieves promising results, it still has some limitations. For example, it may not generalize well to all scenarios. We leave this for future work." No case, no cause, no path. Name the input that breaks the method, show it in a figure, give the cause, and say what would address it. If the material contains no failure case, ask the owner for one. See llm-tells.md.

Choices.
- Placement: where the limitation applies (Laptev, IJCV 2005), or in the introduction for a weakness of the main claim (Ho et al.). Loper et al., Zhu et al. and Yu et al. give limitations their own subsection. Laptev & Pérez put them in the conclusion. Follow the venue habit.
- Phrasing as future work (Black's advice) is fine when a real path exists. A long wish list reads as claiming the field.
- Some lab advice says to list only limits of the task setting and leave out technical defects. Do not hide a known failure mode. State it with its scope and cause. [Peng notes] [interpretation]

## 9. Conclusion

Job. Say what the reader can now state that they could not before, then stop. Repeating the abstract adds nothing. [Hertzmann] [Widom 2006]

Moves. Laptev-group conclusions are 3–6 sentences of past-tense recap, then one or two concrete future items tied to a named weakness, or none. Other exemplars end on an opinion about the field, marked as opinion (Sun et al., Girshick et al.). Some end on the user (Loper et al.), on what was not done (Carreira & Zisserman), or on a return to the opening image (Shi & Malik). ResNet and Efros & Leung have no conclusion section at all. [E1 corpus] [E3 corpus]

Models. exemplars-laptev.md §4.13 and exemplars-papers.md §2.14 hold a flat recap that places itself next to the closest work, future work tied to a named weakness, an opinion marked "Our sense is", an ending on what was not done, and a place in a trend without claiming it.

Machine version. (constructed) "In conclusion, we have proposed a novel and effective framework for motion prediction. Extensive experiments demonstrate its superiority. We believe this work paves the way for future research and opens new avenues in this exciting field." Recap the insight and the main number instead. Add one concrete next step tied to a named limitation, or nothing. See llm-tells.md.

Choices.
- Tense: past or present perfect for what was done ("We presented"), present for the principle. Black prefers the present throughout. Keep one rule per paper. [Black 2024] [E2: Sun 2010 Conclusions]
- Future work is optional. Give one or two concrete items, each tied to a weakness or a dataset. [Durand]
- Name the section "Conclusion", or "Discussion" when it also answers the introduction's question.

## 10. Figures and captions

Job. Figures and captions form a second reading path. A reader who reads only them should get the story. The teaser figure is the abstract as a picture. [Durand] [Black 2024]

Moves.
- Teaser forms (Black): a summary of results, or an illustration of the problem that shows why current methods fail and how this one does better. A system overview belongs on page 1 only as a cartoon.
- Caption order: takeaway first → what is shown, panel by panel → how to read it (colors, symbols, direction of better) → why it happens, or a pointer.
- "Note the ..." directs the eye to the detail that carries the claim.
- In the text, cite every figure early, in the sentence that makes its claim: a parenthesis after the claim, or "Figure N shows ..." when the sentence directs the eye (section 7). Mark baselines and failures so they cannot be mistaken for the method's output.

Models. exemplars-laptev.md §4.14 and exemplars-papers.md §2.15 hold captions that tell the eye what to notice, add the fact a reader would doubt, deliver the lesson, define a color code once, and explain how to read a plot.

Measured. Captions average 41.5 words in the Black, Kanazawa and Kitani papers (group means 36.9, 50.0, 37.8). In 55 award papers the median is 42 words and 65 for Figure 1. Below about 10 words a caption explains nothing. Above about 100 words the content belongs in the text. Laptev's own papers use "illustrate" 1.7–4.4 times per 1000 words: figures serve as evidence. [E2 corpus] [Best-Paper skill] [E1 corpus]

Machine version. (constructed) Caption "Figure 4: Qualitative results of our method." and text "In Figure 4, we show some visualization results." Write a takeaway title and what to look at. See llm-tells.md.

Choices. Long self-contained captions are the vision norm (Durand, Black). Lipton prefers 1–3 lines and admits that vision venues differ. For vision venues, make captions long enough to stand alone, without method prose that belongs in the text. A bold takeaway title is optional. [Lipton 2018] [Durand]

## 11. Tables

- One table, one message. Split a table that answers two questions. [Huang tips]
- Mark the direction of better (↑/↓) in the header. Bold the best value only when the comparison is the point.
- Do not make the reader work out who compares with whom. Put the analysis sentence next to the table and name the table in it. [hzwer]
- The text interprets the table and does not repeat every number. [sciwrite]
- A caption may state the finding: "(a) Decoder depth. A deep decoder can improve linear probing accuracy." (He et al., CVPR 2022, Table 1). Or a label and the content: "Table 2. Pre-Processing. Average end-point error (EPE) on the Middlebury training set for the baseline method (Classic-C) using different pre-processing techniques." (Sun et al., CVPR 2010). [E3: He 2022 Table 1] [E2: Sun 2010 Table 2]

## 12. Supplementary pointer sentences

A pointer says what the supplement holds and why the reader would go there.
- "In the main text we present average results [...] over all scenes of each type; full results on each scene individually are included in the supplement." (Yu et al., CVPR 2022, §4). [E2: Yu 2022 §4]
- "See the appendix for additional randomly selected results [...]" (Kanazawa et al., ECCV 2018, Fig. 5). "randomly selected" also answers the question of cherry-picking. [E2: Kanazawa 2018 CMR Fig. 5]
- (constructed, bad) "More details can be found in the supplementary material." Say which details.

## 13. Rebuttal or response letter

Few primary sources cover rebuttals. These rules come from studies of human and generated reviews and from Peyton Jones.
- Reply to each reviewer point in the reviewer's order. Name the point in a few words.
- Answer with evidence: a number, a table, a section, or the change made to the paper. Human reviews refer to specific sections, tables and results, and generated reviews stay generic. [Yu 2026] A reply that names the exact table reads as written by a person who checked. [interpretation]
- Concede plainly what is right and say what changed. Then fix the paper so the point is clear to every reader. [Peyton Jones 2016]
- One thank-you line is convention. Thanking the reviewer for an "insightful comment" on every point is a machine pattern. [interpretation]
- Never promise an experiment that will not be run. Never report a number that does not exist yet. When a reply cannot stand without a pending result, one short `[TODO: result of the new run]` stays, and the message to the owner names it.
- (constructed) "R2.3 (no comparison to X): We added X to Table 2, where it reaches [TODO: result of the new run]. Section 5.2 now discusses the difference."

## 14. What editing by a strong senior author keeps

Laptev's last-author papers start from student drafts. His structure survives in them, and his micro-style does not. What survives: story order, claim with evidence, credit to prior work, open scope limits, flat conclusions. What does not reliably survive: word choice and grammar. Non-native slips remain in a 2021 paper. When editing, use the same priority: fix the structure first, the words last. The list of what stays stable across all three Laptev groups is in exemplars-laptev.md §2. [E1 corpus]

## 15. Consistency across the paper

- One term per thing. Name a term once, with its reason, then hold it fixed, as Ho et al. (NeurIPS 2020, §1) do when they call a diffusion probabilistic model a "diffusion model" for brevity (exemplars-papers.md §2.6). Rotating "method", "framework", "approach" and "pipeline" makes the reader ask whether they are different things. [E3: Ho 2020 §1] [Foerster]
- Numbers in the text equal the numbers in the tables, at the same precision. Check the abstract and the introduction against the final tables last. Renamed terms and mismatched numbers usually sit far apart in the paper. [sciwrite]
- Each claim in the abstract appears in the body with its evidence. Rerun the claim map at the end. [Peyton Jones 2016] [Peng notes]
- Notation: one symbol per quantity, defined at first use, the same in the overview figure, matching the code. [Black 2024] [Huang tips]
- One spelling for the method name, dataset names and metric names. One spelling variety throughout: American unless the venue or the existing text uses British.

## 16. Habits of real papers not to copy

The exemplars are good papers with real faults. Learn the structure and leave these:
- Typos that survived review: "The rest of the the paper" (Laptev & Pérez), "worrysome" (Oquab et al.), "Determinstic" (Yuan & Kitani), "can achieves" (Carreira & Zisserman). Proofread. [E1 corpus] [E2 corpus] [E3 corpus]
- Non-native idiom: "Differently to this work", "goes in hand with", "enables to fine-tune", "Though achieved promising results". Copy the structure, never the idiom. [E1 corpus]
- "novel" for one's own work in abstracts (Shi & Malik, Ho et al., Levine et al.). Promotional words in later student-led papers: "strikingly straightforward", "superior performance", "showcase". [E3 corpus] [E2 corpus]
- Self-praise that the numbers make unnecessary: "excellent results", "simple, effective, and scalable", "demonstrate the superiority of our approach". [E3 corpus]
- "significantly improve" with no number or test behind it, even in a good paper's conclusion (Laptev, IVC 2009). Give the difference. [E1 corpus]
- Unhedged "first" claims: "We describe the first method ...", "This paper is the first to show". [E2 corpus] [E3 corpus]
- "Note that" as a tic: 7 sentence openers in Laptev et al. (2008), 10 in Loper et al. Once or twice per paper is enough. [E1 corpus] [E2 corpus]
- "In Figure N, we ..." (9 times in Gao et al. 2022). [E2 corpus]
- Roadmap paragraphs that only list the sections. [E1 corpus] [E3 corpus]
- Dated rankings ("At the time of publication (March 2010), the resulting algorithm ranks 1st"). Give the comparison. [E2 corpus]
- Very long sentences around equations or packed with parenthetical metric names. In Yuan & Kitani (2020), 18.8% of sentences exceed 35 words. Split them. [E2 corpus] [E3 corpus]
- Conclusions with no limitations (all four Kitani-group papers). [E2 corpus]
- Lower-case "figure 1", "state-of-the-art" as a noun, "Better viewed in color". [E1 corpus]
- Humor without data. Torralba & Efros can joke because their experiments are solid and the jokes sit in asides. [E3 corpus]
- URLs inside body sentences (Abbeel & Ng, Levine et al.). [E3 corpus]

## 17. Pre-submission checklist

Ordered from story to word. Fix in this order, because a word fix cannot rescue a missing claim.

Story
1. The 1–3 claims and the one idea can be said in three sentences, and the turn is known.
2. Every claim in the abstract and introduction has its evidence in the body (claim map rerun).
3. The introduction states the problem by sentence 3, and the gap names a mechanism, an assumption or an observation.
4. No fact, number, citation or baseline is invented. Missing items are left out of the text and named to the owner, and no `[TODO]` remains unless the text cannot stand without it.

Section
5. The title names the task and the mechanism, or the finding.
6. The abstract has 100–170 words, the gap within two sentences, the idea as a mechanism, and one or two numbers with their benchmark.
7. The introduction has about 450–850 words and 3–4 result numbers at most, and its last sentence is the finding or what it makes possible. Contributions are woven into its prose, with no separate ordinal block, or are refutable bullets with section pointers when the owner or the venue wants bullets.
8. Each related-work paragraph ends on its relation to this paper, and the closest work has a one-clause difference.
9. Each method subsection opens with the problem it solves, and arbitrary choices are marked.
10. Each experiment answers a stated question, and each ablation changes one thing.
11. Each limitation names a case, a cause and a path.
12. The conclusion adds no new claim and does not copy the abstract.
13. Every figure is cited in the text, and every caption opens with its takeaway.

Paragraph
14. Each paragraph's first sentence states its point, and the point sentences alone retell the paper.
15. Result paragraphs run observation → explanation → consequence. Failed expectations and null results are reported.
16. No paragraph ends on a sentence that restates it.

Sentence
17. Each claim carries its evidence or cost in the same sentence.
18. Hedges sit only on interpretations, with the reason. Measurements are flat.
19. About 1 sentence in 40 ends in a ", -ing" clause (2–3% in the pre-2023 exemplars, 1.9% in the Laptev group). Each such tail carries a number or a specific inference, and none is the empty kind (", highlighting the importance of ...").
20. Sentence length varies, with short sentences at turns and no runs of equal length. The median is about 19–21 words.
21. Connectives run at a human rate: about 6–7 per 1000 words over the 29 markers counted anywhere in the sentence, and about 2–3 per 1000 words at the start of a sentence (what the checker counts). "however" often sits after the subject. No Moreover, Furthermore or Additionally as paragraph glue.

Word
22. One term per thing across the paper, and the numbers in the text match the tables.
23. "novel", "state-of-the-art", "significantly", "robust" and "efficient" appear as praise of the paper's own work only with their concrete follow-up. Technical senses are fine.
24. No em dash as clause glue, no contractions, no workflow traces ("the provided results", move labels such as "Gap."), no vocabulary flagged in llm-tells.md. No markdown apparatus: no footnote, horizontal rule, heading inside a section, bold, or title and author block unless asked. American spelling unless the venue uses British.
25. scripts/textstats.py has been run on the introduction or a section of 500 words or more (never on an abstract alone) and its flags read as signals. Names, symbols and spelling are proofread.
