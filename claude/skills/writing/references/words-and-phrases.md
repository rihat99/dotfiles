# Words and phrases in public text

Levels 1 and 2 of public text: papers first, also documentation and web pages. This file says what to write. The catalog of machine-sounding words and phrases, with causes and fixes, is in `llm-tells.md`. Load this file together with `SKILL.md`.

## Contents

1. The points that matter most
2. Word choice
   - 2.1 The exact word over the impressive word
   - 2.2 Plain verbs for your own work
   - 2.3 One term for one thing
   - 2.4 The specific noun over the category
   - 2.5 Name the person, the dataset, the number
   - 2.6 Define a term where it first appears
   - 2.7 Words that need a concrete follow-up
   - 2.8 Hedges: the verb carries the strength of the evidence
   - 2.9 Intensifiers and absolutes
   - 2.10 Words for your own results
   - 2.11 Naming and crediting prior work
   - 2.12 Words for a non-native reader
3. Phrases
   - 3.1 Nominalisations back into verbs
   - 3.2 Noun stacks
   - 3.3 Operators and stock phrases
   - 3.4 Metadiscourse: signposts that help and signposts that are noise
   - 3.5 Sentence openers that say nothing
   - 3.6 Citations are parentheticals
   - 3.7 Model forms for recurring jobs
4. Instead of this, write that
5. How the internal register differs

Example conventions. "Good" examples are verbatim pre-2023 human text or verbatim examples from the craft sources. "Bad" examples are constructed and marked. A constructed "after" keeps every fact of its "before". Exemplar text is a model of form: never copy a sequence of eight or more words from it into new text.

## 1. The points that matter most

1. Let the meaning choose the word. Use the plain, exact word. An ornate word costs every reader a lookup, and a non-native reader more. It is also the most visible marker of machine text. [Orwell 1946] [Kobak 2025]
2. Use one term for one thing in the whole text. A new word tells the reader that a new thing has appeared. [Pinker 2014]
3. Name things: the author, the dataset, the number with its unit, the failure case. Generic content is the strongest content-level marker of LLM text, and specific content is what a reader came for. [Desaire 2023] [interpretation]
4. The verb carries the strength of the claim, and the strength equals the evidence. Give scope and numbers instead of hedge adverbs. Never stack hedges. [Pinker 2014] [Best-Paper skill]
5. "novel", "efficient", "robust", "significantly" and "state-of-the-art" appear only with their concrete follow-up in the same sentence. Without the follow-up, delete the word. The rule concerns praise of your own work. Technical senses are always fine ("robust estimator", "novel view synthesis"). [Best-Paper skill] [Black 2024]
6. Put the action in a verb. Cut the operator ("plays a role in", "serves as", "performs an analysis of") that hides it. [Williams & Bizup 2015] [Orwell 1946]
7. A signpost must carry content ("To handle occlusion, we ..."). A signpost that only announces structure ("In this section, we ...") is noise. [Williams & Bizup 2015] [Black 2024]
8. Fix phrases by restructuring the sentence. Swapping a flagged word for its synonym keeps the bad structure and moves the tell. [Reinhart 2025] [interpretation]

## 2. Word choice

### 2.1 The exact word over the impressive word

Rule: when two words mean the same, use the shorter and more common one. When they differ, use the one that is exactly true.

Why: the reader converts words into a picture of the thing. Every inflated word adds a step, and many readers of vision and robotics papers read English as a second language. Durand: "Don't use an English that is too elaborate. Most readers and reviewers are not native English speakers." [Durand]

The plain copula is part of this. In about one million arXiv abstracts, the frequency of "is" and "are" dropped by more than 10% in 2023. When GPT-3.5 revised 10,000 abstracts from 2022, it lowered their frequency by 1 to 17%, depending on the word and the field: "is" fell by 9 to 16% in the four largest fields, and "are" by only 1% in astrophysics and 5% in mathematics. The replacements are "serves as", "stands as", "represents", "plays a role in". [Geng & Trotta 2024]

- Craft pair: "The object under study was displaced horizontally" → "The ball moved sideways". [Peyton Jones 2016]
- Craft list: "prefer let to permit, people to persons, buy to purchase, [...] show to demonstrate". [Economist]
- Bad (constructed): "We utilize a transformer encoder to facilitate the modeling of long-range temporal dependencies."
- After (constructed): "We use a transformer encoder to model long-range temporal dependencies."
- Bad (constructed): "The contact head serves as a crucial component that plays a pivotal role in ensuring foot stability."
- After (constructed): "The contact head keeps the feet stable."

Not a problem when: the longer word is the exact technical term ("articulated", "deformable"), or the field's standard name for the thing.

The markers are densities, not single words. One "crucial" proves nothing. A text where "crucial", "additionally" and "highlight" recur is marked. These frequent glue words kept rising after rare words such as "delve" became stigmatised. [Kobak 2025] [Geng & Trotta 2025]

### 2.2 Plain verbs for your own work

Rule: describe what you did with the verb that names the act: use, train, fit, compute, render, evaluate, compare, find, show. Use "is" and "has" for what a thing is and has.

Why: a plain verb says exactly what happened. "Propose" says only that an idea is put forward, not what it does. "Can compute" says you might have computed it. "Address", "introduce" and "present" are fine for what the paper itself does ("We address ...").

Evidence from the exemplars:
- In the 12 Laptev-group papers, "use" is the most frequent verb after "we" in 7 papers (93 occurrences in the per-paper top-ten lists). Next come evaluate (27), compare (21), train (20) and present (18). "we propose" occurs 2 times in his four first-author papers, and 11 of its 21 occurrences in all 12 papers come from one paper. "novel" occurs 0 times in his first- and last-author papers. [E1 corpus]
- In the Black-group papers, "propose" is not among the ten most frequent verbs after "we". The top verbs are use, fit, train, learn, find, render, compute, evaluate. [E2 corpus]
- In 14 papers by other senior authors, "we propose" occurs 0 to 3 times per paper. [E3 corpus]

- Good: "We address recognition and localization of human actions in realistic scenarios." [E1: Laptev 2007 abstract]
- Good: "We follow this approach and note its conceptual similarity to other methods [...]" [E1: Laptev 2009 §1]
- Craft pair: "'The loss can be written as follows:'. Be more direct. 'The loss is:'." [Black 2024]
- Craft rule: "Saying you 'can' do it means that you didn't really do it but maybe could have. If you did it, say you did it." [Black 2024]
- Craft pair: "'we aim to exploit' or similar. Just write 'we exploit'." [Black 2024]
- Craft pair: "'Allows to model' is wrong. A simple rewrite is 'a learned warping field models human deformations'". [Black 2024]

Not a problem when: "can" states a real capability that you also demonstrate ("the model can run on a phone, as the latency in Table 4 shows").

Who is the subject of these verbs ("we", the method, a figure) is a sentence-level decision. See `sentences.md`.

### 2.3 One term for one thing

Rule: choose one word for each object, method, quantity and dataset, and keep it for the whole text. If you introduce a short name, say so once.

Why: "Wording should not be varied capriciously, because in general people assume that if someone uses two different words they're referring to two different things." Fowler's name for the habit is "elegant variation". [Pinker 2014] Synonym rotation is a strong LLM habit. In technical text it creates false distinctions: the reader asks whether "the prior", "the regulariser" and "the smoothness model" are three modules.

- Bad (constructed): "We train the motion prior on AMASS. At test time the regulariser is frozen, and the learned smoothness model is applied to every clip."
- After (constructed): "We train the motion prior on AMASS. At test time the motion prior is frozen and applied to every clip."
- Good: "A diffusion probabilistic model (which we will call a “diffusion model” for brevity) is a parameterized Markov chain" [E3: Ho 2020 §1]
- Good: "We will call the previous, QP-based, algorithm the max-margin method, and the new algorithm the projection method." [E3: Abbeel 2004 §3.1]

The same holds for notation: "Don't use the same notation for two different things. Conversely, use consistent notation for the same thing when it appears in several places." [Knuth 1989]

Not a problem when: a thing is mentioned several times in quick succession and a more generic label avoids monotony: "A bus came roaring around a corner. The vehicle nearly flattened a pedestrian." Never vary the word when you compare two things. [Pinker 2014]

### 2.4 The specific noun over the category

Rule: write the thing itself, not the class it belongs to. "A 16-frame window", not "temporal context". "Foot contact labels", not "physical cues".

Why: a category noun forces the reader to guess which member you mean. Pinker calls words such as approach, framework, level, perspective, process and strategy "metaconcepts", "a kind of packing material". In ML the same packing words are framework, paradigm, pipeline, mechanism, module, scheme. [Pinker 2014] [interpretation]

- Craft pair: "A period of unfavorable weather set in." → "It rained every day for a week." [Strunk 1918]
- Good: "In practice, a pair is composed of a short 3.2 seconds video clip (32 frames at 10 FPS) together with a small number of words (not exceeding 16) that correspond to what the person is saying in the video." [E1: Miech 2020 method]
- Good: "Common images and videos primarily focus on people. Indeed, about 35% of pixels in movies and YouTube videos as well as about 25% of pixels in photographs belong to people [19]." [E1: Vu 2015 §1]
- Bad (constructed): "Our framework exploits rich temporal context to enhance motion quality."
- After (constructed): "Our model conditions each frame on the previous [TODO: window length] frames, which [TODO: the measured effect on motion quality]."

This "after" needs facts that the "before" did not give. Do not invent them. Ask, or leave the `[TODO: ...]`.

Not a problem when: the category is the actual claim ("all transformer-based methods in Table 2 fail on crawling").

### 2.5 Name the person, the dataset, the number

Rule: name who did the prior work, which dataset, which split, which number and unit. Never write "researchers", "recent studies" or "various datasets" when you know which.

Why: human scientists are "more likely to name the scientist whose work they are describing", and use more numbers and more proper nouns. ChatGPT text prefers "others" and "researchers". [Desaire 2023] Low specificity recurs across studies of abstracts, reviews and essays, and is the most robust content-level difference between LLM and human text. [interpretation] A reader can check a named claim and cannot check a vague one.

- Good: "An influential work by Swain and Ballard [26] proposed color histograms as a simple and efficient image descriptor for object recognition. The idea was further developed by Schiele and Crowley [23] who recognised objects using histograms of local filter responses." [E1: Laptev 2009 §1]
- Good: "For instance, “bring the spoon to me” requires the agent to remember its start location after navigating to the “spoon”, while early memories are prone to fade in the recurrent state." [E1: Chen 2021 §1]
- Bad (constructed): "Researchers have long explored this problem, and recent studies have shown promising results on various benchmarks."

Never invent a specific to sound concrete. An invented name or number is worse than a vague phrase. Write `[TODO: ...]` and ask. [interpretation]

### 2.6 Define a term where it first appears

Rule: define each term and symbol at its first use, once. Spell out an abbreviation at first use. Do not coin an abbreviation for one paper unless you use it often.

Why: "all 'variables' (terminology and notation) in the paper should be defined before being used, and should be defined only once." [Widom 2006] "Abbreviations that are coined for a single piece of writing are best avoided altogether". [Pinker 2014] An undefined term makes the reader search backward, and many readers enter the paper at a figure or a table.

Describe the thing first and give its name at the end of the sentence, where the reader expects the new word. [Williams & Bizup 2015]

- Good: "Since we combine region proposals with CNNs, we call our method R-CNN: Regions with CNN features." [E3: Girshick 2014 abstract]
- Good: "Our model is a sparse voxel grid in which each occupied voxel corner stores a scalar opacity σ and a vector of spherical harmonic (SH) coefficients for each color channel. From here on we refer to this representation as Plenoxel." [E2: Yu 2022 §3]
- Good (gloss in plain words): "immediate rewards (what do I gain by taking this action?)" [E2: Kitani 2012 §1]
- Good (a vague word made exact): "Below we define what “random” means in all these cases." [E1: Varol 2017 §3.1]

Not a problem when: the term is standard for every reader of the venue (SMPL, MPJPE, CNN). Spell it out once anyway if the text has readers outside the field.

### 2.7 Words that need a concrete follow-up

Rule: some words are claims when they praise your own work. Use them only when the same sentence gives the evidence. Otherwise delete them and keep the evidence. A technical sense is not a claim: "robust estimator", "novel view synthesis", "efficient" as a stated complexity bound.

| Word | Allowed only with |
|---|---|
| novel, new | what is new, stated as the difference from the closest work |
| efficient, fast | time, FLOPs or memory, with the hardware |
| robust, general, scalable | the tested range (occlusion level, datasets, sizes) |
| significantly | a named statistical test, or else the difference (Δ) |
| state-of-the-art | the benchmarks and the methods compared |
| first | the scope, after searching older work |
| more, better, faster | than what |
| unique, paramount | almost never: "These words leave no wiggle room" [Black 2024] |

Why: a claim word without evidence asks the reader to trust you. The same word with its number lets the reader check. [Best-Paper skill] [Black 2024]

Rates in the exemplars: in the E2 corpus, "novel" as self-description occurs about 0.17 times per 1000 words. The word is absent from 10 of the 14 E3 bodies. In one E2 paper, at least 7 of the 10 sentences with "significant" use it in the statistical sense, with the test named. [E2 corpus] [E3 corpus]

- Good: "Our method improves the speed of video feature extraction, feature encoding and action classification by two orders of magnitude at the cost of minor reduction in recognition accuracy." [E1: Kantorov 2014 abstract]
- Good: "Plenoxels are optimized two orders of magnitude faster than Neural Radiance Fields with no loss in visual quality." [E2: Yu 2022 abstract]
- Good: "Statistical significance is determined using a Wilcoxon signed rank test between each modified method and the baseline Classic-C; a p value less than 0.05 indicates a significant difference." [E2: Sun 2010 §4]
- Bad (constructed): "Our novel framework significantly enhances efficiency while maintaining robust performance."

### 2.8 Hedges: the verb carries the strength of the evidence

Rule: pick the verb by the evidence. State measured facts flat. Put one hedge on an interpretation, next to the condition that limits it. Replace hedge adverbs ("somewhat", "potentially", "to some extent") with scope and numbers.

| Evidence | Wording |
|---|---|
| a proof | we prove that |
| consistent results across benchmarks or settings | we show, we demonstrate, X outperforms Y on A, B and C by ... |
| a controlled experiment or ablation | we find that, removing X raises the error from a to b |
| one setting, or a correlation | we observe that, this indicates |
| an explanation not directly tested | this suggests, likely because, we hypothesize, we conjecture |
| an opinion or a prediction | we believe, our sense is, we expect, may, might |

Why: a hedge tells the reader how far to trust a claim. A hedge on every sentence tells nothing, and an unhedged interpretation invites a reviewer to attack it. "Best of all is to convey the magnitude of the effect and the degree of certainty explicitly, in unhedged statements". [Pinker 2014] [Best-Paper skill]

Rates: in the E1 corpus, hedges run at about 3.1 per 1000 words. They sit on interpretations, and measurements are stated flat. In the E3 corpus, method papers with strong tables hedge least, at 2.9 to 3.5 per 1000 words. Analysis and position papers hedge most, at 8.5 to 12.7. In a comparison of ChatGPT-4 essays with student essays, approximation words ("approximately", "roughly", "about") occur only in the student essays. [E1 corpus] [E3 corpus] [Jiang & Hyland 2026]

- Craft pair, over-hedged: "There seems to be some evidence to suggest that certain differences between Japanese and Western rhetoric could derive from historical influences possibly traceable to Japan's cultural isolation and Europe's history of cross-cultural contacts." → calibrated: "This evidence suggests that aspects of Japanese and Western rhetoric differ because of Japan's cultural isolation and Europe's history of cross-cultural contacts." [Williams & Bizup 2015]
- Good: "This suggests that the main difficulty with our automatic approach is the low number of correctly labeled examples and not the percentage of wrong labels." [E1: Laptev 2008 §4.4]
- Good: "We hypothesize that it is easier to optimize the residual mapping than to optimize the original, unreferenced mapping." [E3: He 2016 §1]
- Good: "We conjecture that the accuracy drops stem from small variations in the human annotation process." [E3: Recht 2019 §3.4]
- Bad (constructed): "It seems that adding the contact loss may possibly reduce foot sliding to some extent (1.9 → 1.2 cm on AMASS)."
- After (constructed): "Adding the contact loss reduces foot sliding on AMASS from 1.9 to 1.2 cm."

Scope words are hedges that inform: "on AMASS", "for clips under 4 s", "on one seed". Lipton: "'Our method X outperforms Y on most datasets.' Does it? Most out of what collection of datasets? ... Better to say 'many' datasets." [Lipton 2018]

Under-claiming is also an error. Hedges in an abstract on results that the tables support make reviewers doubt the work. [Best-Paper skill]

When you revise someone's text, keep the strength of every claim. "May have failed" stays "may have failed". Modality is content. [Best-Paper skill]

Not a problem when: the hedge names its source ("we did not test non-human skeletons"). Delete hedges that name no source ("it is complex", "from a certain perspective"). LLM essays use such performed hesitancy at twice the human density. [Saying More 2026]

### 2.9 Intensifiers and absolutes

Rule: delete "very", "extremely", "highly", "clearly", "crucial", "key", "fundamental", "essential" and "paramount" unless a number or an argument follows that justifies the word. Let the number carry the force.

Why: "When most readers read a sentence that begins with something like obviously, undoubtedly, it is clear that, there is no question that, and so on, they reflexively think the opposite." [Williams & Bizup 2015] "'algorithm X provides a tight approximation' sounds confident, while 'algorithm X provides a very tight approximation' drips with insecurity". [Lipton 2018]

- Good: "Using a single set of parameters we demonstrate our approach to outperform all methods reported in the competition [7] for seven out of eight detection tasks and four object classes." [E1: Laptev 2009 §1]
- Good: "Algorithms with EPEs of less than 0.5 pixel on Middlebury have EPE of approximately 10 pixels on MPI-Sintel; a 20-fold increase." [E2: Butler 2012 §1]
- Bad (constructed): "Our method achieves remarkable speedups while maintaining extremely high quality."

Not a problem when: an attitude word marks a real surprise or turn, once, and the sentence says what surprised you. "The surprise is that a vertex-based, skinned, model such as SMPL is actually more accurate than a deformation-based model like BlendSCAPE trained on the same data." [E2: Loper 2015 §1] The four Black-group papers have 13 sentences with "surprise" or "surprising". [E2 corpus]

### 2.10 Words for your own results

Rule: describe your results with numbers and comparisons. Use modest evaluative words ("competitive", "encouraging") only next to the number that justifies them. Never "showcase" or "superior".

Why: "When describing your own work, be humble and don't use superlatives of praise, either explicitly or implicitly, even if you are enthusiastic." [Knuth 1989] Black: "Results are there to evaluate your method not to sell it to someone." [Black 2024]

Do not undersell either. Award-paper introductions use a median of three evaluative words ("outperforms", "efficient", "first"), each backed by evidence. [Best-Paper skill]

- Good: "The retrieval ranking is perfect for 17 of the 19 locations, even those with significant viewpoint changes." [E3: Sivic 2003 §5.1]
- Good (a number translated for the reader): "On ImageNet, the accuracy loss amounts to approximately five years of progress in a highly active period of machine learning research." [E3: Recht 2019 §1]
- Weak, human: abstracts that end with "show promising results" without saying how promising. A number is stronger. [E1 corpus]
- Bad (constructed): "The results showcase the superiority of our approach across diverse scenarios."

### 2.11 Naming and crediting prior work

Rule: name the authors, credit what their method does well, state the similarity, then state the exact difference in one clause. Describe prior work in the present tense. Credit concurrent work by name.

Why: the reader needs to know where your work sits, and a precise difference is checkable. Dismissive adjectives ("suffer from severe limitations") give no information and make the reviewer who wrote that work an opponent. [Black 2024] [interpretation]

- Good: "While being conceptually similar to [15] our method provides a number of extensions that significantly improve the results of object detection." [E1: Laptev 2009 §7]
- Good: "Concurrent with our work, “highway networks” [42, 43] present shortcut connections with gating functions [15]. These gates are data-dependent and have parameters, in contrast to our identity shortcuts that are parameter-free." [E3: He 2016 §2]
- Good: "The closest work to ours is the pioneering work of Allen et al. [2006]." [E2: Loper 2015 Discussion]
- Good: "The Middlebury data set and evaluation has been enormously valuable so our critique here has to be taken in this context." [E2: Butler 2012 §3]
- Bad (constructed): "Unlike prior approaches, which suffer from severe limitations, our method handles occlusion."

Put claims in the mouths of their authors: "every action should be attributed. ... 'LSTMs are claimed to X, Y, Z'. Who is doing the claiming?" [Lipton 2018]

### 2.12 Words for a non-native reader

Rule: write for a reader who knows the field and reads English as a second language. Use common words, keep the small helper words, avoid idioms and culture-bound metaphors.

Why: Durand notes that most readers and reviewers are not native English speakers. An idiom or a dying metaphor ("holy grail", "low-hanging fruit", "bridge the gap") must be decoded before it means anything. [Durand] [Orwell 1946]

Rules from the global-audience guide: "Use a simple word. For example, don't use words like commence when you mean start or begin. Don't use consequently when you mean so. Don't use words like utilize or leverage when you mean use." Keep "that", "then" and "of" where they prevent ambiguity. Do not use the same word as a noun and a verb close together. [Google dev style]

Phrasal verbs: prefer a single common verb when one exists ("examine" for "look into", "remove" for "get rid of"). Keep a phrasal verb when the single verb is rarer or more Latinate: "Endeavour to ascertain" → "Find out". [Google dev style] [Peyton Jones 2016]

Do not copy non-native idioms from exemplars ("goes in hand with", "Differently to this work", "enables to fine-tune"). Copy the structure, not the idiom. [E1 corpus]

Do not "sound human" with ornate vocabulary. Non-native writers and LLMs share plain, predictable wording. Detectors misflag non-native writers for it: they flagged 61% of TOEFL essays as AI. Ornate vocabulary is itself an LLM marker. The fix is specific content and varied structure, with plain words. [Liang 2023] [interpretation]

## 3. Phrases

### 3.1 Nominalisations back into verbs

Rule: when an action hides in a noun ("an analysis of", "the utilization of", "a reduction in"), make it the verb and give it its actor.

Why: "No element of style more characterizes turgid academic and professional writing [...] than lots of nominalizations, especially as the subjects of verbs." [Williams & Bizup 2015] A verb takes a subject (who acts) and a conjunction (because, although), so the logic becomes visible. Instruction-tuned LLMs use nominalisations at 1.5 to 2.1 times the human rate (GPT-4o 2.1 times). [Reinhart 2025]

Find them: "Often, you will find a hidden verb between the words “the” and “of.”" [PLAIN 2011]

Williams's five patterns, verbatim:
1. "The intention of the committee is to audit the records." → "The committee intends to audit the records."
2. "The agency conducted an investigation into the matter." → "The agency investigated the matter."
3. "Our loss in sales was a result of their expansion of outlets." → "We lost sales because they expanded their outlets."
4. "There is no need for our further study of this problem." → "We need not study this problem further."
5. "We did a review of the evolution of the brain." → "First, we reviewed how the brain evolved."

- Craft pair: "Prevention of neurogenesis diminished social avoidance." → "When we prevented neurogenesis, the mice no longer avoided other mice." [Pinker 2014]
- Craft pairs: "Performs an analysis of" → "Analyzes", and "Achieves a reduction in" → "Reduces". [sciwrite]
- Bad (constructed): "The utilization of temporal attention enables the improvement of tracking under occlusion."
- After (constructed): "Temporal attention improves tracking under occlusion."

Keep a nominalisation when it is:
- a short subject that refers to the previous sentence: "These arguments all depend on a single unproven claim." It links the sentences. [Williams & Bizup 2015]
- the object of a verb ("I accepted her request"), or a replacement for "the fact that". [Williams & Bizup 2015]
- the name of a task or concept so familiar that the reader treats it as a thing: "pose estimation", "segmentation", "optimization". [Williams & Bizup 2015]

### 3.2 Noun stacks

Rule: at most two nouns as modifiers of a head noun. Unstack longer piles with "of", "for", "that".

Why: in a noun stack the reader cannot see which word modifies which until the end. "Resist the temptation to use long strings of nouns as adjectives: consider the packet switched data communication network protocol problem." [Knuth 1989] "Don't use more than two nouns as modifiers of another noun." [Google dev style]

- Bad (constructed): "a contact-aware temporal motion prior refinement module"
- After (constructed): "a module that refines the motion prior using foot contacts over time"

Not a problem when: the stack is the established name of a task or dataset ("3D human pose estimation", "Human3.6M test set"). Readers parse a known name as one unit.

### 3.3 Operators and stock phrases

Rule: replace a multi-word operator with the verb it hides. Replace a stock phrase with what you mean, or delete it.

Why: ready-made phrases "will construct your sentences for you – even think your thoughts for you, to a certain extent". [Orwell 1946] Each one adds words and removes a specific claim. Orwell's operators include "render inoperative, militate against, prove unacceptable, make contact with, be subject to, give rise to, give grounds for, have the effect of, play a leading part (role) in". The ML versions are "play a crucial role in", "serve as", "pave the way for", "shed light on", "bridge the gap". [Orwell 1946] [interpretation]

- Craft pair: "There were a great number of dead leaves lying on the ground." → "Dead leaves covered the ground." [Strunk 1918]
- Craft pair: "The reason that he left college was that his health became impaired." → "Failing health compelled him to leave college." [Strunk 1918]
- Craft list: "Due to the fact that" → "Because", "Give rise to" → "Cause", "Have an effect on" → "Affect", "In order to" → "To". [sciwrite]
- Bad (constructed): "Foot contact plays a crucial role in physically plausible motion, paving the way for realistic animation."
- After (constructed): "Foot contact constrains global motion: [TODO: the mechanism or the measured effect]."

The after needs the mechanism that "plays a crucial role" hid. If you do not know it, the sentence had no content. The full list of stock phrases is in `llm-word-lists.md`.

### 3.4 Metadiscourse: signposts that help and signposts that are noise

Rule: keep metadiscourse that tells the reader how the next part relates to the argument. Cut metadiscourse that only announces that something will be said, or tells the reader to note it.

Why: "Metadiscourse is language that refers not to the substance of your ideas, but to yourself, your reader, or your writing". Some of it guides the reader. Too much buries the claim. [Williams & Bizup 2015]

- Craft pair: "The last point I would like to make is that in regard to men-women relationships, it is important to keep in mind that the greatest changes have occurred in how they work together." → "Men and women have changed their relationships most in how they work together." [Williams & Bizup 2015]
- Craft pair (an announced topic is not a claim): "In this study, I examine the history of Congressional legislation to protect children in the workplace." → "Congress has legislated to protect children in the workplace." [Williams & Bizup 2015]

Signposts that help:
- A section opening that states the purpose with its content: "This section describes an automatic procedure for collecting annotated video data for human actions from movies." [E1: Laptev 2008 §2]
- A roadmap that gives the reason for each part: "As events often have characteristic extents in both space and time [...], we investigate the behavior of interest points in spatio-temporal scale-space and adapt both the spatial and the temporal scales of the detected features in Section 3." [E1: Laptev 2005 §1]
- "In this paper" at the turn from prior work to your work: "'In this paper' can often be removed. However, it's useful right at the transition between a discussion of prior work and your own technique." [Durand]

Signposts that are noise: "It is worth noting that", "It should be emphasized that", "In this section, we will discuss", "As mentioned above" without a pointer. Black: "Avoid writing: 'In this section we do the following…'. Just do the following." [Black 2024]

"Note that": a pointer to a detail in a figure or a caveat is useful. The E2 corpus has about one "Note that" per 1000 words. One paper with seven sentence-initial "Note that" reads as a tic. [E2 corpus] [E1 corpus]

The sources disagree on section openers. Laptev-group papers often open a section with "In this section we evaluate ...", while Black says to just do it. Both agree when the opener states the question or the purpose with its content. A sentence that only names the structure is noise in both views.

### 3.5 Sentence openers that say nothing

Rule: start with the subject that acts. Delete "It is important to note that", "It is the case that", "There are ... that" when they only delay the subject.

Why: the first words of a sentence tell the reader whose story it is. An empty opener spends that position on nothing. [Gopen & Swan 1990]

- Craft pair: "There are several studies that have shown" → "Several studies have shown". [sciwrite]
- Craft pair: "It is the shear layer that controls mixing" → "The shear layer controls mixing". [sciwrite]
- Bad (constructed): "It is important to note that there are many sequences in which the hands are occluded."
- After (constructed): "In many sequences the hands are occluded."

Not a problem when: existence itself is the point. "There is currently no sensor that provides direct measurements of scene motion, and manual labeling is both impractical and inaccurate." [E2: Butler 2012 §1] A cleft ("It is X that ...") is also fine when X is a correction the reader needs, because the cleft stresses X. [interpretation]

### 3.6 Citations are parentheticals

Rule: the sentence must read correctly with every bracketed citation deleted. Name the authors when the work is the subject.

Why: "References are not nouns; the text should stand without them". [Hertzmann] A bracket as subject ("[12] proposed") makes the reader jump to the bibliography to learn who acted.

- Craft pair: "'As shown by [15], there exists …'" → "'As shown by Smith and Kumar [15], there exists …'" [Hertzmann]
- Craft pair: "[10] was the first to do X. Reword this as Author et al. [10] were the first to do X." [Black 2024]
- Weak, human: "Model-based solutions for this problem have been presented by (Black and Jepson, 1998)." A parenthetical citation used as a noun. [E1: Laptev 2005]

Cite throughout the text wherever you use a method that precedes yours, not only in related work. [Lipton 2018]

### 3.7 Model forms for recurring jobs

Some jobs recur in every paper: state a gap, a purpose, a key idea, a contribution, a result, a limit. The table gives verbatim models and the form behind them. Use the form. Fill it with your own facts and your own words. Do not copy eight or more consecutive words from a model. Do not reuse one form for every instance either: a signature turn becomes a tic when repeated.

| Job | Model (verbatim) | Form | Source |
|---|---|---|---|
| Gap as a mismatch with real data | "Existing datasets for human action recognition (e.g. [15], see figure 8) provide samples for only a few action classes recorded in controlled and simplified settings." | what existing work assumes, stated as a fact about it | [E1: Laptev 2008 §1] |
| Gap as a missing property | "Most of this work, however, targets sparse keypoint estimation which is not sufficient for reasoning about hand-object contact." | line of work, its target, why that target is insufficient here | [E1: Hasson 2019 §1] |
| Gap as a confound | "Since most published methods change all of these properties at once, it can be difficult to know which choices are most important." | why the current evidence cannot answer the question | [E2: Sun 2010 §1] |
| Purpose | "To avoid the difficulty of manual annotation, we make use of movie scripts (or simply “scripts”)." | to + the problem avoided, we + the action | [E1: Laptev 2008 §2] |
| Key idea | "The key insight is that such a model can be fit to very little data because it captures so much information of human body shape." | the insight, then "because" + its mechanism | [E2: Bogo 2016 §1] |
| Key idea as a design contrast | "Instead of hoping each few stacked layers directly fit a desired underlying mapping, we explicitly let these layers fit a residual mapping." | the default, then what we do instead | [E3: He 2016 §1] |
| Contribution with its evidence | "In this paper, we show that we can train a radiance field from scratch, without neural networks, while maintaining NeRF quality and reducing optimization time by two orders of magnitude." | we show + claim + the number | [E2: Yu 2022 §1] |
| Contribution counted in prose | "Our first contribution is to address this limitation and to investigate the use of movie scripts for automatic annotation of human actions in videos." | ordinal + contribution tied to the gap just named | [E1: Laptev 2008 abstract] |
| Result with numbers | "We find that using LR in isolation efficiently minimizes the maximum penetration depth, reducing it by 33% for ObMan and 68% for FHBC." | we find + effect + the numbers per dataset | [E1: Hasson 2019 §5.4] |
| Null result | "Next we add the interpenetration term, but this does not have a significant impact on the 3D joint error." | the change, then the absent effect, plainly | [E2: Bogo 2016 §4.2] |
| Scope restriction | "To somewhat restrict the problem, however, we will focus on the “atomic” actions or events with a reasonably well-defined structure in time." | the restriction, with what it excludes | [E1: Laptev 2007 §1] |
| Limit with cause and fix | "Our method may also fail to recognize spatially co-occurring objects (e.g., person on a chair) since patches with multiple objects are currently excluded from training." | failure case, since + cause, then a sentence with a possible fix | [E1: Oquab 2014 §4] |
| Bounded claim | "We do not claim that Sintel is representative of all “natural” movies." | what you do not claim, then what you do claim | [E2: Butler 2012 §5] |

## 4. Instead of this, write that

Each row changes the structure. A synonym swap is not a fix.

| Instead of | Write | Why |
|---|---|---|
| It is important to note that X. | X. | The claim moves to the start. |
| X plays a crucial role in Y. | X determines Y by [mechanism]. | The verb names the relation. Without a mechanism, cut the sentence. |
| X serves as / acts as / represents a Y. | X is a Y. | The plain copula. |
| We perform an analysis of the failures. | We analyse the failures. | The action is the verb. |
| The utilization of X enables the improvement of Y. | X improves Y. | Actor as subject, action as verb. |
| X allows to model Y. | X models Y. | Black: "allows who to what?" |
| The loss can be computed as: | The loss is: | You did compute it. |
| We aim to exploit X. | We exploit X. | You did exploit it. |
| Our novel method ... | Our method, which unlike [closest work] does [difference], ... | The difference is the novelty. |
| significantly improves accuracy | improves accuracy from a to b (and the test, if statistical) | The number replaces the adverb. |
| achieves state-of-the-art results | has the lowest error on A and B among the methods in Table 2 | The benchmark and the comparison set. |
| robust to occlusion | the error rises by n mm when half the joints are occluded | The tested range. |
| more accurate | more accurate than [baseline] on [dataset] | A comparative needs its reference. |
| Researchers have shown that ... | Holden et al. [12] showed that ... | Named, checkable. |
| [12] showed that ... | Holden et al. [12] showed that ... | Citations are not nouns. |
| In this section, we describe how we handle occlusion. | To handle occlusion, we [action]. | The signpost carries the content. |
| There are many methods that use X. | Many methods use X. | The subject comes first. |
| various datasets | the three datasets (A, B, C) | The count or the list. |
| may potentially help to some extent | helps on A (from a to b) and was not tested on B | Scope and number instead of a hedge stack. |
| a temporal contact-aware motion prior module | a module that [verb] the motion prior using foot contacts | No noun stack. |

Rows with a bracketed slot need a fact. If you do not have it, write `[TODO: ...]` and ask. Never fill the slot with an invented number.

## 5. How the internal register differs

The internal register (reports and chat answers for the owner) is in `internal.md`. At the word and phrase level it differs from public text as follows:
- No evaluative words at all: no "novel", "state-of-the-art", "significantly", "robust", "efficient", even with a number. Give the number. Technical senses stay ("robust estimator").
- No attitude words ("surprisingly", "alas", "interestingly"). Say what was expected and what was measured.
- Repeat the exact term every time, including run IDs, file names and metric names. The generic label that public text allows in quick succession is not allowed.
- Hedges keep their true strength and their reason ("measured on 1 seed"). Delete polite softeners.
- No contractions. Keep "that", articles and helper words.
- Noun clusters of at most three words. [STE 2.1]
- One verb instead of a phrasal verb where one exists. [STE 9.3]
- No model forms from papers, no signposting beyond declarative headers, no "In this section".
- "I" for what Claude did, "you" for the owner.
