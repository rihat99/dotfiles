# Paragraphs and flow

Level 4 of public text: what a paragraph does, how its sentences hold together, and how paragraphs link. The rules are genre-neutral. Section rules live in `paper.md`, `readme-and-docs.md` and `web-page.md`. Sentence rules live in `sentences.md`, the story of the whole text in `story.md`, machine-sounding patterns in `llm-tells.md`.

Quoted excerpts are models of form. Do not copy any run of 8 or more words from them into new text.

## Contents

- The points that matter most
- 1. What a paragraph is for (one message, point first, support, the ending)
- 2. Paragraph shapes
- 3. Coherence inside a paragraph (topic string, old to new, key term, connectives)
- 4. Links between paragraphs
- 5. Length, variation and lists
- 6. Figures, tables and equations in the flow
- 7. The reverse outline
- 8. Internal register

## The points that matter most

1. One paragraph carries one message. The sentence that states it comes first, or second after a short issue.
2. A paragraph ends on its newest information: a consequence, an answer, a number or a hand-off. It never ends on a sentence that repeats the first one.
3. The paragraph's main character is the subject of most sentences. Each sentence opens with something the reader already has and closes with what is new.
4. The key term is repeated exactly. A synonym tells the reader that a second thing has appeared.
5. A connective appears only where it names a relation the reader cannot infer. Additive openers ("Moreover", "Furthermore", "Additionally") almost never do.
6. The first sentence of a paragraph picks up a term or a question from the previous one. The paragraph break itself marks a turn.
7. Paragraph length follows the content, so lengths differ. Reasoning stays in prose, and lists hold parallel items only.
8. The check is a reverse outline: one line per paragraph, each line a message, the lines in order an argument.

## 1. What a paragraph is for

### 1.1 One message per paragraph

Rule: a paragraph makes one point. A second point gets its own paragraph.
Why: the reader files one point per paragraph and uses the break as the boundary. Scanning readers read the first sentence and skip the rest, so a second point inside the paragraph is lost. Gopen and Swan state the rule for every scale: "every unit of discourse, no matter the size, should serve a single function or make a single point". In a usability study, "Several participants, while scanning text, would read only the first sentence of each paragraph." [Gopen & Swan 1990] [Morkes & Nielsen 1997]
Test: state the message in one sentence. If the sentence needs "and also", split the paragraph. [Peng notes] [Dreyer 2016]

### 1.2 The point sentence comes first

Rule: the first sentence states the point. A common variant opens with one short sentence of issue (a fact, a problem, a question) and states the point right after it.
Why: the reader interprets each later sentence as support for the point. Without the point, the reader must hold every fact in memory and guess the relation. Karpathy: "I like to organize each of my paragraphs around a single concrete point stated on the first sentence that is then supported in the rest of the paragraph." [Williams & Bizup 2015] [Karpathy 2016] [Mensh & Kording 2017]
- Good, point first: "We argue that this optimization difficulty is unlikely to be caused by vanishing gradients. These plain networks are trained with BN [16], which ensures forward propagated signals to have non-zero variances. We also verify that the backward propagated gradients exhibit healthy norms with BN. So neither forward nor backward signals vanish." [E3: He 2016 §4.1]
- Good, issue then point: "Although we recover much more than 3D skeletons, evaluating the result is difficult since no ground truth mesh 3D annotations exist for current datasets. Consequently we evaluate quantitatively on the standard 3D joint estimation task." [E2: Kanazawa 2018 HMR §4]
- Bad (Dreyer's own example: each sentence follows the last, and the point never arrives): "Lions and tigers are some of the most dramatic and awe-inspiring species of cats. Most of these large cats, however, are currently facing extinction. A smaller cat that has been more evolutionarily successful is the house cat."
- Good (Dreyer's revision): "There appears to be a negative correlation between the charisma of a species and its ability to survive. Lions and tigers, for instance, are among the most majestic creatures in the animal kingdom, yet they are currently facing extinction." [Dreyer 2016]
Not a problem when: the paragraph opens a whole text. Such a paragraph may set the problem before it makes a point, as long as the problem is in view within three sentences (`story.md` §3.3).

### 1.3 How the rest supports the point

Rule: every later sentence does one job for the point: evidence, mechanism, example, scope, exception or consequence. A sentence with no job is cut.
Why: the reader tests each sentence against the point. A sentence that does no work reads as padding and lowers trust in the sentences around it. In a comparison of science articles, paragraph size was the strongest single difference. Human scientists write longer paragraphs than ChatGPT, with more sentences and more words [Desaire 2023]. In good human paragraphs the extra length comes from evidence and qualification [interpretation].
The common order in argument and result paragraphs is claim, then evidence, then qualification, then consequence. Section 2 gives the shapes with exemplars.

### 1.4 How a paragraph ends

Rule: the last sentence carries the newest important information. It is a consequence, the answer to the paragraph's question, a verdict, an open question, or a hand-off to the next step. It never restates the first sentence.
Why: the end of a unit is a stress position. Readers give most weight to what they read last [Gopen & Swan 1990]. A restating closer spends that position on old information and teaches the reader to skip endings. Shankar asks for endings that "offer something new" [Shankar 2025]. Mensh and Kording want the last sentence to give "the conclusion to be remembered" [Mensh & Kording 2017]. That conclusion is new information when it is the answer or the consequence. In the exemplar papers, the last sentence usually adds a consequence or hands over to the next section [E1 corpus].

| Ending type | Last sentence (verbatim) | Source |
|---|---|---|
| Hand-off | "We use this property to combine classifiers in Section 5." | [E1: Laptev 2007 §4.1] |
| Consequence | "This implies the opportunity to speed up the training procedure without penalizing the performance and the complexity of the detection." | [E1: Laptev 2009 §5.2] |
| Verdict | "Clearly, whatever we, as a community, are trying to do to get rid of dataset bias is not quite working." | [E3: Torralba 2011 §1] |
| Open question | "It remains open whether increasing the amount of 2D data will significantly increase 3D accuracy." | [E2: Kanazawa 2018 HMR §4.3] |
| Stakes | "What seems missing, then, is a clear understanding of the types and sources of bias, without which, we are doomed to repeat our mistakes." | [E3: Torralba 2011 §2.1] |

- Bad (constructed): "... The error drops from 41 mm to 33 mm on fast motions. Overall, these results highlight the importance of temporal context for robust motion estimation."
- After (constructed): cut the last sentence, or replace it with the consequence the numbers support, if the data support one.
Not a problem when: the last paragraph of a long section states a relation no earlier paragraph stated, such as which effect dominates [interpretation].

## 2. Paragraph shapes

These shapes occur in well-written pre-2023 papers. They are moves: a paragraph may merge two shapes or drop a move the reader does not need.

| Shape | Moves | Typical place |
|---|---|---|
| Goal, problem, solution | what is wanted, what blocks it, the idea that removes the block | introduction, method subsections |
| Claim, evidence, consequence | the claim, the numbers or the figure, what follows | arguments, results |
| Observation, explanation, consequence | what the data show, why, what it implies | results, analysis |
| Context, content, conclusion | the frame, the new material, the point to keep | the general default |
| Question, answer | the reader's question, the evidence, the answer | experiments, discussion, docs |
| General, example (or the reverse) | the abstract claim, one concrete case | motivation, explanation |
| Credit, limit, difference | what prior work achieves, where it stops, what this work does instead | related work, positioning |

### 2.1 Goal, problem, solution

Outline: fact or goal → the obstacle → the key idea.
"The CNN architecture of [24] contains more than 60 million parameters. Directly learning so many parameters from only a few thousand training images is problematic. The key idea of this work is that the internal layers of the CNN can act as a generic extractor of mid-level image representation, which can be pre-trained on one dataset (the source task, here ImageNet) and then re-used on other target tasks [...]" [E1: Oquab 2014 §3]
Black repeats this rhythm at paragraph scale ("goal — problem — solution — repeat"). The solution often creates the next problem, which opens the next paragraph: "A unique problem encountered by the control-based approach taken in this work is that the humanoid being actuated in the physics simulator can fall down." [Black 2024] [E2: Yuan 2019 §1]

### 2.2 Claim, evidence, consequence

Outline: claim → numbers with their thresholds → what follows for the reader.
"The experiment shows that the performance of our method degrades gracefully in the presence of labeling errors. Up to p = 0.2 the performance decreases insignificantly, i.e., by less than two percent. At p = 0.4 the performance decreases by around 10%. We can, therefore, predict a very good performance for the proposed automatic training scenario, where the observed amount of wrong labels is around 40%." [E1: Laptev 2008 §4.3]
The numbers sit in the middle, and the consequence takes the stress position at the end.

### 2.3 Observation, explanation, consequence (result paragraphs)

Outline: observation → expectation → contradiction → inference.
"One interesting observation is that flow fields obtained with median filtering have substantially higher energy than those without (Table 4 and Figure 2). If the median filter is helping to optimize the objective, it should lead to lower energies. Higher energies and more accurate estimates suggest that incorporating median filtering changes the objective function being optimized." [E2: Sun 2010 §5]
A shorter form: "Interestingly, HoGs perform better than HoFs for all real-world actions except for answering the phone. The inverse holds for KTH actions. This shows that the context and the image content play a large role in realistic settings, while simple actions can be very well characterized by their motion only." [E1: Laptev 2008 §4.1]
Hedges go on the explanation. The exemplar papers state measurements flatly and hedge interpretations ("suggest", "This could be due to") [E1 corpus]. A result paragraph that opens with the question it answers is easy to fact-check [Mensh & Kording 2017].

### 2.4 Context, content, conclusion

Outline: one or two sentences of specific context → the new material → the point the reader keeps.
"Convolutional Neural Networks provide significant gains to problems with large amounts of training data. In the field of human analysis, recent datasets [4, 37] now gather a sufficient number of annotated images to train networks for 2D human pose estimation [23, 41]. Other tasks such as accurate estimation of human motion, depth and body-part segmentation are lagging behind as manual supervision for such problems at large scale is prohibitively expensive." [E1: Varol 2017 §1]
Mensh and Kording say this shape prevents two reader reactions: "'Why was I told that?' (if the context is missing) or 'So what?' (if the conclusion is missing)". [Mensh & Kording 2017]

### 2.5 Question, answer

Outline: the question the reader has → how it is tested → the answer.
"So, we would like to ask the following question: how well does a typical object detector trained on one dataset generalize when tested on a representative set of other datasets, compared with its performances on the “native” test set? To answer this question, we picked a set of six representative datasets" [E3: Torralba 2011 §3.1]
Rule: ask only a question the reader would ask, and answer it in the same paragraph or the next. A question that the text never answers, or that only decorates a transition, is a tell (constructed: "But what does this mean for the field?"). A run-in head can carry the question: "How important is the history encoding for VLN?" [E1: Chen 2021 §4.2] [E3 corpus]

### 2.6 General, example (and example, general)

Outline, general first: abstract claim → "For example" → one concrete case the reader can picture.
"Image structures in video are not restricted to constant velocity and/or constant appearance over time. On the contrary, many interesting events in video are characterized by strong variations in the data along both the spatial and the temporal dimensions. For example, consider a scene with a person entering a room, applauding hand gestures, a car crash or a water splash; see also the illustrations in Fig. 1." [E1: Laptev 2005 §1]
Outline, example first: a case → what is clear → what is not clear (the real question).
"Consider training a binary classifier to detect cars. It’s clear that an image region tightly enclosing a car should be a positive example. Similarly, it’s clear that a background region, which has nothing to do with cars, should be a negative example. Less clear is how to label a region that partially overlaps a car." [E3: Girshick 2014 §2.3]
Put the example first when the point is complicated [Scott Alexander 2016] [Peyton Jones 2016]. A list of application domains is not an example [Best-Paper skill].

### 2.7 Credit, limit, difference

Outline: what the closest work does well → the exact point where it stops → what this work does instead.
"The work [1, 38, 39] is particularly related to ours as it makes use of motion information from video compression for fast action recognition. This previous work, however, designs action-specific descriptors and, hence, its speed scales linearly with the number of action classes. In contrast, we design a generic action representation and evaluate its accuracy and efficiency on many action classes in challenging settings." [E1: Kantorov 2014 §2]
"Concurrent with our work, “highway networks” [42, 43] present shortcut connections with gating functions [15]. These gates are data-dependent and have parameters, in contrast to our identity shortcuts that are parameter-free." [E3: He 2016 §2]
- Bad (constructed): "Unlike prior approaches, which suffer from severe limitations, our method handles real-world videos robustly."
Durand's advice on the limit move: "It's often better to say 'they focus on context XXX while we address YYY'". The limit is a property of the method (an assumption, a cost, a missing case), never an adjective about it. [Durand] [Black 2024]

## 3. Coherence inside a paragraph

### 3.1 Topic string

Rule: the subjects of the sentences in a paragraph form a small set that names the paragraph's character.
Why: readers look at the start of each sentence to learn whose story it is. When subjects jump to new information, the reader loses the thread even though every sentence is correct [Gopen & Swan 1990]. Diagnosis: "Underline the first seven or eight words of every sentence in a passage, stopping when you hit a verb." [Williams & Bizup 2015]
- Bad (Williams's example): "Consistent ideas toward the beginnings of sentences help readers understand what a passage is generally about. A sense of coherence arises when a sequence of topics comprises a narrow set of related ideas. But the context of each sentence is lost by seemingly random shifts of topics. Unfocused paragraphs result when that happens."
- Good (Williams's revision, with the subjects readers, they, topics, readers, they): "Readers understand what a passage is generally about when they see consistent ideas toward the beginnings of sentences, especially in their subjects. They feel a passage is coherent when they read a sequence of topics that focuses on a narrow set of related ideas. But when topics seem to shift randomly, readers lose the context of each sentence."
Not a problem when: the subject changes at a real turn, or a passive keeps the character in front: "'Pollen is dispersed by bees' is the superior sentence if it appears in a paragraph that intends to tell us a continuing story about pollen." [Gopen & Swan 1990] Identical subjects in identical positions sentence after sentence read as mechanical, so vary the sentence form and keep the character [Williams & Bizup 2015]. Passive voice rules are in `sentences.md`.

### 3.2 Old information first, new information last

Rule: each sentence opens with information the reader already has, usually from the previous sentence, and ends with the new information.
Why: "Sentences are cohesive when the last few words of one set up information that appears in the first few words of the next." Williams ranks this above sentence clarity: "for readers, a passage's overall cohesion trumps the clarity of individual sentences." [Williams & Bizup 2015] [Gopen & Swan 1990]
Both versions below follow "However, these proofs tend to be complex and difficult to get right."
- Bad (Dreyer's example: the new term arrives in the topic position): "The game-playing technique, originally proposed by Jones et al., follows a code-based approach where the security properties are formulated in terms of probabilistic programs, called games. This is a general design principle for cryptographic proofs to ease their management."
- Good (Dreyer's revision): "To make it easier to manage such proofs, Jones et al. have proposed a new design principle, called the game-playing technique. This technique follows a code-based approach where the security properties are formulated in terms of probabilistic programs, called games." [Dreyer 2016]
Cohesion is not coherence. A paragraph can be cohesive sentence by sentence and still have no point. Williams shows this with a chain story in which each writer sees only the previous line [Williams & Bizup 2015]. Fluent generated paragraphs often fail this way, so check the point (§1.2) and the topic string (§3.1) as well [interpretation].

### 3.3 Repeat the key term

Rule: name each thing once, then reuse the same word. Do not rotate synonyms for the method, the dataset or a variable.
Why: "Resist the temptation to use a different word to refer to the same concept—doing so makes readers wonder if the second word has a slightly different meaning." [Mensh & Kording 2017] [Pinker 2014]
- Good, naming and holding: "We will call the previous, QP-based, algorithm the max-margin method, and the new algorithm the projection method." [E3: Abbeel 2004 §3.1]
- Good: "A diffusion probabilistic model (which we will call a “diffusion model” for brevity) is a parameterized Markov chain" [E3: Ho 2020 §1]
- Bad (constructed): "The encoder maps each frame to a latent code. The network then aggregates the codes over time. Finally, the backbone passes them to the model's decoder."
Not a problem when: the second word names a different thing, or a pronoun has exactly one candidate. Word choice for terms is in `words-and-phrases.md`.

### 3.4 "This" with a noun

Rule: a pointer word that opens a sentence ("this", "these", "such") carries a noun that names what it points to.
Why: a bare "this" makes the reader choose among the previous sentence's ideas. The noun settles the choice and repeats the key term in the topic position. Williams asks writers to put such signals "at or close to the beginning of a sentence". [Williams & Bizup 2015] [Huang tips]
- Good: "Learning CNNs, however, amounts to estimating millions of parameters and requires a very large number of annotated image samples. This property currently prevents application of CNNs to problems with limited training data." [E1: Oquab 2014 abstract]
- Good: "There are several challenges, however, in training such a model in an end-to-end manner." [E2: Kanazawa 2018 HMR §1]
Not a problem when: only one candidate exists: "Unfortunately, the obvious implementation makes the pose blend shapes a linear function of θ. This does not work." [E2: Loper 2015 Discussion]

### 3.5 Coherence without connectives

Rule: when sentences keep the topic string and the old-to-new order, most relations need no connective. Add one only at a real turn.
Why: the order of information already tells the reader how two sentences relate. "Put old information first and new information last; the reader then needs no “therefore”." [Best-Paper skill] "Logical coherence is rooted in the logic itself, not in the connectives." [hzwer]
- Good (one connective, "But", at the one turn, with links carried by "this constructed solution"): "There exists a solution by construction to the deeper model: the added layers are identity mapping, and the other layers are copied from the learned shallower model. The existence of this constructed solution indicates that a deeper model should produce no higher training error than its shallower counterpart. But experiments show that our current solvers on hand are unable to find solutions that are comparably good or better than the constructed solution (or unable to do so in feasible time)." [E3: He 2016 §1]
That paper uses 2.8 connectives per 1000 words, the lowest of the 14 papers in E3, and its sentences follow each other without signposts [E3 corpus].

### 3.6 When a connective is needed, and which one

Rule: add a connective where the reader cannot infer the relation. Choose the word that names the true relation.
Why: "A coherent text is one in which the reader always knows which coherence relation holds between one sentence and the next." [Pinker 2014] Writers skip links that seem obvious to them. Gopen and Swan found such gaps by inserting bracketed candidates ("[However?]", "[Indeed?]") into a paragraph: "All these connections were left unarticulated in the original paragraph." [Gopen & Swan 1990]

| Relation | Plain words | Wrong choice to avoid |
|---|---|---|
| Contrast, failed expectation | but, however, yet | "also", which signals similarity and "pulls the reader in the wrong direction" [Pinker 2014] |
| Concession | although, even though | "while" where it can be read as time [Pinker 2014] |
| Cause | because, since | a bare juxtaposition when the cause is the point |
| Result | so, therefore, hence | "therefore" when the next sentence does not follow [Williams & Bizup 2015] |
| Example | for example, for instance | an example with no claim before or after it |
| Elaboration | a colon, or "that is" | "Moreover" |
| Sequence | first, then, finally (real order only) | ordinals on unordered items [hzwer] |

Untagged cells in this table are interpretation.

Rates in the exemplar corpus: "however" 1.2 per 1000 words in E1 (range 0.6 to 2.3) and 1.4 in E3. The additive trio (moreover, furthermore, additionally) runs at 0.6 per 1000 in E1 and 0.5 in E3. A wider list of 29 connectives gives 6.0 per 1000 in E1 and 6.7 in E3 (range 2.8 to 11.3) [E1 corpus] [E3 corpus]. These counts take a connective anywhere in the sentence. Counted only at the start of a sentence, which is what scripts/textstats.py counts, the rate is about 2 to 3 per 1000 words. Aim inside these ranges. Zero connectives is as marked as too many, and Scott Alexander's advice to mark structure holds when the relation is real. "If you're writing three paragraphs that are three different pieces of evidence for the same conclusion that you're going to present afterwards, make damn sure your readers know this." [Scott Alexander 2016]
Placement of "however": Laptev's own papers put it after the subject (15 inside, 2 initial), and so do Black's group (16 of 19). Most other good papers put it first (78 initial, 17 inside, in E3). Both are fine. The habit to avoid is "However," at the start of every second paragraph [E1 corpus] [E2 corpus] [E3 corpus].
- Good, inside: "Automatic annotation of human actions from scripts, however, is associated with several problems." [E1: Laptev 2008 §2]
- Good, a short sentence as the turn: "Optical flow is different." [E2: Butler 2012 §1]
"So" and "But" open sentences in the clearest papers (He 2016, Recht 2019, Torralba 2011) [E3 corpus].

### 3.7 Wrong and empty connectives

Rule: delete or replace a connective that asserts a relation that is not there.
Why: a false link makes the reader search for a logic that does not exist, then distrust the next real link. Williams: "Some writers try to fake coherence by lacing their prose with conjunctions like thus, therefore, however, and so on, regardless of whether they signal real logical connections." [Williams & Bizup 2015]
- "To this end" with no end. Bad (hzwer's example): "We argue that problem A is critical. To this end, we propose method B." The first sentence states a view and names no goal. After (template): "We argue that problem A is critical. We propose method B, which removes A by [TODO: mechanism]." [hzwer]
- Ordinals on unordered things. Bad (hzwer's example): "The system comprises three modules. First of all, Module A is .... Second, Module B is .... Last but not least, Module C is ...." The ordinals "impose a certain order on these three things that originally have no order relationship." Describe each module by the problem it answers and what the next one fixes [hzwer] [Best-Paper skill].
- Additive glue. Williams calls "Moreover", "Furthermore" and their kin words that say "Here's one more thing". He adds: "You need a but or however when you contradict or qualify what you just said, and you can use a therefore or consequently to wind up a line of reasoning." In twelve papers from the Black, Kanazawa and Kitani groups, 1.3% of sentences and 5 paragraphs open with one of these words [E2 corpus].
- Attention flags as filler. "Notably" and "Interestingly" are fine when a real surprise follows: "Notably, we find Harris-Affine regions to perform no better than random regions in our framework tested on three different object classes." [E1: Laptev 2009 §1] As routine openers they are noise.

## 4. Links between paragraphs

### 4.1 The first sentence picks up the previous paragraph

Rule: the first sentence of a paragraph links back. It repeats the previous paragraph's key noun, keeps a count that was announced, raises the objection the previous claim invites, or concedes and then turns.
Why: the reader needs to know how the new paragraph relates to the last one before reading it. A link in the topic sentence answers that at once. A connective alone ("Moreover,") does not say which relation holds [interpretation from Gopen & Swan 1990 and Williams & Bizup 2015].
Topic sentences from twelve papers by the Black, Kanazawa and Kitani groups, with their linking device [E2 corpus]:

| Topic sentence (verbatim) | Paper | Device |
|---|---|---|
| "Computing interpenetration of a complex, non-convex, articulated object like the body, however, is expensive." | Bogo 2016 | previous key noun as subject, "however" after it |
| "There are several challenges, however, in training such a model in an end-to-end manner." | Kanazawa 2018 HMR | "such a model" points back |
| "Part two examines the principles behind this success." | Sun 2010 | announced count kept, "this success" |
| "An additional challenge in predicting body model parameters is that regressing to rotation matrices is challenging." | Kanazawa 2018 HMR | counting challenges |
| "In addition to capturing shape statistics, there is a second advantage to using a generative 3D model: it enables us to reason about interpenetration." | Bogo 2016 | recap of the last point, then add |
| "There is a long literature on estimating 3D pose from 2D joints." | Bogo 2016 | concession, the turn comes inside |
| "Deep generative models, e.g., variational autoencoders (VAEs) [38], are effective tools to model multi-modal data distributions." | Yuan 2020 | concession, the turn comes inside |
| "It has been shown that if the task of pose estimation can be limited to a single mode of action such as running or walking, it is possible to estimate a physically-valid pose sequence." | Yuan 2019 | what works under a restriction, the next sentence lifts it |
| "With synthetic data the question always arises: Is it sufficiently realistic to tell us how optical flow algorithms will behave on real scenes?" | Butler 2012 | the objection the reader has |
| "Like Middlebury, we withhold some ground truth flow for evaluation." | Butler 2012 | comparison with the incumbent named before |
| "Sintel was made for entertainment, not science." | Butler 2012 | short contrast turn |
| "The reason behind the existing experimental protocol is that monocular DVS is a challenging problem that is also hard to evaluate." | Gao 2022 | explains the status quo just criticised |
| "To deal with pose ambiguity, it is important to have a good pose prior." | Bogo 2016 | purpose first |
| "Specifically, we propose an explicit volumetric representation, based on a view-dependent sparse voxel grid without any neural networks." | Yu 2022 | zoom-in after the claim |
| "Our method reveals that photorealistic volumetric reconstruction can be approached using standard tools from inverse problems: a data representation, a forward model, a regularization function, and an optimizer." | Yu 2022 | the lesson of what came before |
| "As a proof-of-concept, we focus on trajectory-based human activity analysis [8]." | Kitani 2012 | scope |

A playful voice may link with a stance adverb ("Intrigued,", "Alas,", "Luckily,", "Granted,") [E3: Torralba 2011]. That device belongs to one voice (`voices.md`).

### 4.2 The paragraph break as a turn

Rule: start a new paragraph at each turn of the argument: context to gap, gap to idea, claim to objection, result to cause.
Why: the break tells the reader that a new step begins, so the first sentence can state the turn directly. "Let the paragraph break mark the turn from gap to idea." [Best-Paper skill]
- Good, a one-sentence paragraph as the turn after two paragraphs of story: "In this paper, we present a method that can learn to do the same: capturing special characteristics of one image collection and figuring out how these characteristics could be translated into the other image collection, all in the absence of any paired training examples." [E3: Zhu 2017 §1]
Swap test: "can you swap two body paragraphs without breaking the piece? If the order doesn't matter, you've written a list of points, not an argument that builds." [avoid-ai-writing] Reorder the paragraphs so that each answers a question the previous one raised, or add the missing link sentence.

### 4.3 Run-in heads in papers

Rule: a bold run-in head ("Difficulty.", "Blend Skinning.", "Limitations.") labels a paragraph inside a section. Use it when the paragraphs are parallel and a reader may look one up. Typical places are related-work themes, design choices, ablation settings and limitations.
Why: the head lets a returning reader find the paragraph without reading the section. In twelve papers by the Black, Kanazawa and Kitani groups, run-in heads are everywhere and bullet lists are rare [E2 corpus] [E2: Butler 2012] [E2: Loper 2015].
- In results, a head that states the finding helps more than a topic label. Mensh and Kording turn results into "a sequence of declarative statements that become the headers of subsections". Examples: "(a) Decoder depth. A deep decoder can improve linear probing accuracy." [E3: He 2022 ablation table] and "The more negatives, the better." [E1: Miech 2020 ablations] [Mensh & Kording 2017]
Not a fit when: the paragraphs form one argument chain, as in an introduction. A head there breaks the chain into a list.
The paragraph keeps its own point sentence, and the text must still make sense with the head removed [GOV.UK]. Bold elsewhere follows the decisions table in `SKILL.md`.

## 5. Length, variation and lists

### 5.1 Length follows the content

Rule: a paragraph is as long as its message needs. Lengths in one text differ.
Why: equal blocks hide where the weight of the argument lies, and uniform paragraphs are a known marker of generated text [Desaire 2023] [avoid-ai-writing]. Fowler, via the Economist guide, calls the paragraph "a unit of thought, not of length" [Economist].
Human ranges in conference papers: 57 to 135 words per paragraph in E1, with a mean of about 100 [E1 corpus]. In E3 the range is 60 to 184 where paragraph detection worked: He 2022 60, He 2016 74, Torralba 2011 152, Recht 2019 184 [E3 corpus]. At about 20 words per sentence this is roughly 3 to 9 sentences [interpretation]. The checker's range for the mean paragraph of an abstract and introduction is 3.9 to 13.0 sentences (`ranges.md`).
Genre: Lipton's paper heuristic is "Occasionally, a paragraph can have 2 sentences. But the safe heuristic is paragraphs have 3 sentences minimum." [Lipton 2018] Web text and blogs use shorter paragraphs, because readers scan [Scott Alexander 2016] [Nielsen 1997]. Per-genre values are in the genre files.

### 5.2 Short paragraphs for turns

Rule: a one-sentence paragraph marks a turn or a final fact. In a paper, keep it to one or two per page [interpretation from Lipton 2018 and Economist].
- Good, the final paragraph of a paper: "Our algorithm can also easily be applied to motion synthesis such as ocean waves, rolling clouds, or burning fire by a trivial extension to 3D." [E3: Efros 1999 §5]
Not a fit when: a run of one-sentence paragraphs replaces the reasoning between them. The text then reads as choppy and loses the links.

### 5.3 Lists versus paragraphs

Rule: reasoning stays in prose. A list is for three or more parallel, independent items: steps, settings, options.
Why: an argument depends on the links between its sentences ("because", "so", "but"), and a list removes them. The reader of a list cannot tell which item causes which. In paper introductions, contributions are prose by default: 0 of 12 introductions in E1 and 0 of 14 in E3 use a bullet list [E1 corpus] [E3 corpus]. Contribution formats per venue are in `paper.md`.
- Good, parallel items inside a sentence: "Our method differs from the one proposed by Levi and Weiss [15] in three main respects: (i) we introduce WFLD weak learner for vector-valued features, (ii) we use position-dependent histogram features and (iii) we artificially enlarge the positive training set." [E1: Laptev 2009 §4.1]
- Bad (constructed): "- **Efficiency:** Our method is efficient. - **Accuracy:** Our method is accurate."
- Bad, a list disguised as paragraphs: "The first wall is ... The second wall is ... The third wall is ..." [avoid-ai-writing]

## 6. Figures, tables and equations in the flow

### 6.1 Refer to a figure where the claim is made

Rule: cite the figure or table in the sentence that makes the claim it supports. Use the figure as the subject ("Figure 4 shows ...") or a parenthesis after the claim ("(Table 3)"). Do not write "In Figure 6 we show" [Black 2024].
Why: the reader checks the claim against the evidence at the moment of reading. A pointer at the end of a paragraph ("Results are shown in Table 3.", constructed) leaves the reader to find the claim inside the table. The exemplar papers cite figures and tables 4.3 to 4.4 times per 1000 words on average. He 2016 does so 13.8 times [E1 corpus] [E3 corpus].
- Good (figure, setting, reading, meaning): "Figure 4 (left) shows the mean vertex-to-vertex Euclidean error between the estimated and true shape in a canonical pose. Here we fit gender-specific models. The results of shape estimation are more accurate than simply guessing the average shape (red lines in the figure). This shows that joints carry information about body shape that is relatively robust to noise." [E2: Bogo 2016 §4.1]
- Bad (constructed): "We conduct experiments on three datasets. The results are shown in Table 3."

### 6.2 The interpreting sentence goes next to the reference

Rule: the sentence that says what the numbers mean follows the reference in the same paragraph. One table carries one message.
Why: "A table of numbers is not enough — explain what the numbers mean." [Black 2024] Readers search the PDF for "Table 5", so the analysis sentence should name the table near its claim. "Do not expect readers to figure out for themselves from a complex table who should be compared with whom". [hzwer] "One table, one message: Decompose your big table so that each table conveys exactly one thing." [Huang tips]

### 6.3 Captions are a second reading path

Rule: a caption says what the figure shows, what to look at, how to read it (colours, arrows, which direction is better) and the takeaway. It stands alone.
Why: many readers look at the figures before the text. "Make sure that one can get the full story just by looking at the figures and their captions." [Durand] Black asks: "What should the reader take away? What should they look at? What do the colors mean?" [Black 2024]
- Good: "Note the high within-class variability of actions in terms of object appearance (top) and human motion (bottom). Note also the similarity of both action classes in the gross motion and the posture of people." [E1: Laptev 2007 Fig. 1]
- Good: "Training error (left) and test error (right) on CIFAR-10 with 20-layer and 56-layer “plain” networks. The deeper network has higher training error, and thus test error." [E3: He 2016 Fig. 1]
- Good: "No Discriminator No 3D. With neither the discriminator, nor the direct 3D supervision, the network produces monsters." [E2: Kanazawa 2018 HMR Fig. 5]
- Bad (constructed): "Figure 5: Qualitative results of our method."
Length: Lipton prefers captions "between 1 and 3 lines", while Durand and Black want self-contained captions. For vision papers, write a caption long enough to stand alone and keep method prose in the body [Lipton 2018] [Durand] [Black 2024]. Venue detail is in `paper.md`.

### 6.4 Equations inside sentences

Rule: a sentence leads into the equation and says why it is needed. The equation is part of that sentence, with its punctuation. "where" defines the symbols. The next sentence says what is new or what the equation means.
Why: an equation without a read-out leaves the reader to decode which term matters. "Treat equations as you would sentences. That is, use commas and periods as if you were reading the equations like any other text." [Black 2024]
- Good read-out: "The term in braces is the same as the flow energy from Eq. (1), while the last term is new." [E2: Sun 2010 §5]
- Good, a number that makes the equation concrete: "Our policy is queried at 30Hz while the simulation is running at 450Hz, which gives the PD-controllers 15 iterations to try to reach the target positions." [E2: Yuan 2019 §3]
An important concept appears as text, as a figure and as an equation. Black: "This is not redundant." [Black 2024]

## 7. The reverse outline

Rule: after drafting, write one line per paragraph that states its message. Then read the lines alone.
Why: the point sentences of a text "constitute the outline of your document" [Williams & Bizup 2015]. Scanning readers see only first sentences, so those sentences alone must carry the argument [Morkes & Nielsen 1997]. Peng's procedure: from the written paragraph, list its line of thought and check that it runs smoothly [Peng notes].
Procedure:
1. For each paragraph, write its message as one sentence that makes a claim. "Template fitting needs a 3D scan per subject" passes, and the topic label "Template-based methods" fails (constructed).
2. Compare each line with the paragraph's first sentence. If they differ, move the point sentence to the top or rewrite it.
3. Read the lines in order. Each should answer a question the previous line raised.
4. Act on the result with the table below.

| Finding | Action |
|---|---|
| A paragraph gets no line | cut it, or merge its one useful sentence into a neighbour |
| A paragraph needs two lines | split it |
| Two lines could swap without loss | add the missing link, or admit the passage is a list and format it as one |
| Two lines say the same thing | keep the claim in one place (`story.md` §5) |
| A line names a topic and makes no claim | the paragraph has no point yet: find it or cut the paragraph |

Example of lines that read as an argument, the first sentences of four consecutive paragraphs: "We are in the midst of a data revolution." / "Alas, like any proper revolution, this one has brought with it new problems to replace the old ones." / "Another concern is that our community gives too much value to “winning” a particular dataset competition, regardless of whether the improvement over other methods is statistically significant." / "Luckily, the above issues are more behavioral rather than scientific, and should be alleviated as our field develops benchmarking best practices similar to those in other fields." [E3: Torralba 2011 §2]
Foerster keeps each line in the source as a comment above its paragraph ("%TL;DR of paragraph"), so the outline and the prose stay aligned [Foerster]. The whole-text version of this test is in `story.md` §9.

## 8. Internal register

The internal register (reports and chat answers for the owner) keeps the same paragraph logic with stricter limits. `internal.md` is the authority. The differences that concern paragraphs:
- The topic sentence is always first. No issue-first variant, no opening question, no story.
- A report paragraph has about 6 sentences and a chat-answer paragraph about 4, and one argument is never split to meet the count.
- Connectives are the plain ones that name the relation: but, so, because, then.
- The exact term is repeated every time. A pronoun is used only when one candidate exists.
- No run-in heads inside prose. Bold marks only the labels of blocks and the words "Warning" and "Caution".
- The reverse outline still applies: one message per paragraph, and the lines in order give the result, the evidence and the next step.
