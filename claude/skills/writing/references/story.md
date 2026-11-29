# Story: the narration of a whole text

Level 5 of public text: what the whole text is about and for whom. It also sets the order in which the reader meets the problem, the idea, the evidence and the limits. The rules are genre-neutral. Section rules live in `paper.md`, `readme-and-docs.md` and `web-page.md`. Paragraph mechanics are in `paragraphs-and-flow.md`, machine-sounding patterns in `llm-tells.md`, the choice of voice in `voices.md`.

Quoted excerpts are models of form. Do not copy any run of 8 or more words from them into new text.

## Contents

- The points that matter most
- 1. Before writing (reader, point, nugget, omissions)
- 2. The problem as the engine
- 3. Openings
- 4. The through-line
- 5. Proportion and omission
- 6. Evidence in the story
- 7. Endings
- 8. The outline method
- 9. Tests of the story
- 10. The same story by genre

## The points that matter most

1. Settle the reader, the point and the one idea before writing. Style cannot repair a text with no point.
2. A problem the reader cares about drives the text. State it as a specific tension, with its mechanism, never as "no one has done X".
3. The problem arrives within the first one to three sentences. An opening that could start any text in the field is deleted.
4. Know the turn of the text, the point where the reader's expectation meets what the work found. Each section answers a question the previous one raised, and each paragraph advances the argument by one step. Present the method as a rational reconstruction. A diary or a list of steps loses the reader.
5. Select. A text is a selection from what you know, and the notes you write from are not the outline. Skip moves this reader does not need, spend words where the reader's difficulty is, and give each claim one home.
6. Each claim is as strong as its evidence. Limitations, each with its cause, are part of the story.
7. The ending adds something: a verdict, a concrete next step, an open question. It does not recap and does not cheer.
8. Outline from section to paragraph to sentence before writing prose. Test the draft with a reverse outline, a first-sentences read, a fresh reader and the "So what?" question.

## 1. Before writing

### 1.1 The reader

Rule: before the first sentence, write down who the reader is, what they already know, what they doubt, and why they would keep reading.
Why: a text has value only for a specific reader. McEnerney: "Value lies in readers, right? Not in the thing." Persuasion fails when the writer does not know "what they doubt". The writer cannot see the reader's gaps: "Because you are the world's leading expert at exactly what you are doing, you are also the world's least qualified person to judge your writing from the perspective of the naïve reader." [McEnerney 2014] [Mensh & Kording 2017]
Readers thin out fast. Peyton Jones estimates 1000 readers of a title, 100 of the abstract and introduction, 10 of the idea section and 3 of the details [Peyton Jones 2016]. A referee has "probably made an initial decision" by the end of the introduction [Widom 2006]. The first parts carry the whole story for most readers.
Questions to answer in one line each (constructed, for a motion-capture paper): Who reads this? (Researchers in human motion estimation.) What do they know? (SMPL, standard benchmarks.) What do they doubt? (That synthetic training data transfers to real video.) Why read on? (Because labelled real 3D data is scarce for them.)

### 1.2 The point in one or two sentences

Rule: write the point of the whole text in one or two sentences before drafting. If it takes a paragraph, fix the thinking before the prose.
Why: readers keep very little. "Your communication efforts are successful if readers can still describe the main contribution of your paper to their colleagues a year after reading it." [Mensh & Kording 2017] "Readers will rarely take away more than a few sentences of content. Choose those sentences carefully." [Nanda 2025] Peyton Jones asks for "just one 'ping': one clear, sharp idea" [Peyton Jones 2016]. Nanda's form is "one to three specific concrete claims" that build to a takeaway [Nanda 2025].
Black puts it as a cost: "If you have two big ideas and you put them in one paper, people will only remember one of them." Karpathy on adding a minor second contribution: "The second contribution was minor/dubious and it diluted the paper". [Black 2024] [Karpathy 2016]

### 1.3 The nugget is the insight, not the list of things done

Rule: name the one insight that makes the problem solvable. It differs from the inventory of components and experiments.
Why: the reader remembers a reason and forgets an inventory. Black: "The nugget is not your technical contribution. I repeat: it is not your technical contribution. It is the insight that leads to your contribution." A common form: the field works on X and on Y separately, "But we observe that by doing X and Y together, the problem is easier." [Black 2024]
- Good, two resources useless alone: "A key insight is that there are large-scale 2D keypoint annotations of in-the-wild images and a separate large-scale dataset of 3D meshes of people with various poses and shapes." [E2: Kanazawa 2018 HMR §1]
- Good, the difficulty turned into the solution: "While presenting challenges, manipulations may also simplify the problem since the physics of contact restricts the space of valid hand-object configurations." [E1: Hasson 2019 abstract]
- Good, a reformulation: "Instead of hoping each few stacked layers directly fit a desired underlying mapping, we explicitly let these layers fit a residual mapping." [E3: He 2016 §1]
- Bad (constructed): "Our framework combines a transformer encoder, a diffusion decoder and a contact loss, and achieves state-of-the-art results on three benchmarks."
Test: the nugget sentence says why the method works. The bad example says only what the method contains.

### 1.4 What to leave out

Rule: a text is a selection from what you know. Decide what this reader needs to follow the argument or to act, and leave the rest out or for a later section. The notes you write from are not the outline, and the genre card in `paper.md`, `readme-and-docs.md` or `web-page.md` sets the length budget.
Why: every extra item competes with the point. "If you don't deliberately de-prioritise some details, then something else will get dropped, which may have been far more important." Nanda's test for each part of an outline: "If you don't have a good answer to 'what goes wrong if I cut this', you should cut it." [Nanda 2025]
Usually left out: the history of how the work was done and experiments that support no claim. Also left out: standard components outside the contribution, and context the reader already has. "Do not recapitulate your personal journey of discovery. This route may be soaked with your blood, but that is not interesting to the reader." [Peyton Jones 2016] Mark standard parts as standard in one sentence [Durand].
- Good, the main text keeps the summary and the rest goes later: "In the main text we present average results [...] over all scenes of each type; full results on each scene individually are included in the supplement." [E2: Yu 2022 §4]

## 2. The problem as the engine

### 2.1 Value comes from an instability the reader cares about

Rule: build the opening around a problem: a condition plus its cost to the reader. A topic alone does not motivate.
Why: McEnerney found that writers default to "a language of continuity and consistency", while "your readers are actually searching for a language of instability, inconsistency, and tension." The words that create value in his example are "Nonetheless", "widely", "Accepted", "However", "Although", "Inconsistent", "Reported", "Anomaly". When readers ask for more background, "The background they need is a problem." [McEnerney 2014]
Williams: "For readers to think that something is a problem, it must have two parts". The condition is what is unknown or broken, and the cost is what that prevents. His example: "Cosmologists do not know how much the universe weighs." Then the cost: "So what? Well, if they knew, they might figure out something more important: Will time and space go on forever, or end, and if they do, when and how?" [Williams & Bizup 2015]
Black states the same move as story: "Define your goal. Make the reader want this by explaining why it is important. Then take it away." [Black 2024]
The problem belongs to the reader. "Nobody cares what you are interested in or what you want." [Black 2024]

### 2.2 Types of tension

Pick the tension that is true for the work. Each row is a different engine for the same opening move.

| Tension | What the text shows | Exemplar (verbatim) |
|---|---|---|
| Trade-off | gaining one property costs another | "While the accuracy of action recognition has been continuously improved over the recent years, the low speed of feature extraction and subsequent recognition prevents current methods from scaling up to real-size problems." [E1: Kantorov 2014 abstract] |
| Missing capability | a measurement or a tool does not exist | "Optical flow is different. There is currently no sensor that provides direct measurements of scene motion, and manual labeling is both impractical and inaccurate." [E2: Butler 2012 §1] |
| The obvious fix costs too much | the straightforward route is impractical | "Such data is time consuming to acquire and difficult to extend. Moreover, manual labeling of 3D pose, depth and motion is impractical." [E1: Varol 2017 abstract] |
| Unexplained phenomenon | a measured anomaly | "When deeper networks are able to start converging, a degradation problem has been exposed: with the network depth increasing, accuracy gets saturated (which might be unsurprising) and then degrades rapidly." [E3: He 2016 §1] |
| Assumption versus real data | methods assume conditions that real data violate | "Existing datasets for human action recognition (e.g. [15], see figure 8) provide samples for only a few action classes recorded in controlled and simplified settings. This stands in sharp contrast with the demands of real applications [...]" [E1: Laptev 2008 §1] |
| Belief overturned | the field's default view is wrong or incomplete | "Contrary to the conventional perception that the effect of multi-view is binary for a capture (single versus multiple cameras), we show that it can be characterized on a continuous spectrum." [E2: Gao 2022 §3] |
| Open question | a result in one domain may not carry over | "In the video domain, it is an open question whether training an action classification network on a sufficiently large dataset, will give a similar boost in performance when applied to a different temporal task or dataset." [E3: Carreira 2017 §1] |
| Confound | the field cannot tell which choice matters | "Since most published methods change all of these properties at once, it can be difficult to know which choices are most important." [E2: Sun 2010 §1] |

The assumption-versus-reality form is the house style of Laptev's group. The gap is a property of real data, set against what current methods assume. The turn is often "This stands in (a) sharp contrast with" [E1 corpus]. Sources for the list of types: [Best-Paper skill] [E1 corpus] [E2 corpus].

### 2.3 How to state the gap

Rule: name the mechanism that blocks progress, credit prior work with its specific achievement first, and describe the limit as scope. Do not claim that no one has done X.
Why: a mechanism tells the reader what the solution must change. A bare claim of absence tells them nothing and is often false. In the exemplar papers the gap is almost never "no prior work has done X" [E1 corpus] [E3 corpus]. Black warns that firstness claims often rest on reading only recent work: "Be a detective. Follow the chain of reasoning back in time." [Black 2024] Credit comes before the limit: "Every award introduction credits prior work with a specific achievement before criticising it, and describes the component it later blames." [Best-Paper skill]
- Good: "None of these two alternatives, however, guarantees an optimal choice of histogram regions for subsequent recognition." [E1: Laptev 2009 §1]
- Good, a gap of evidence with its hedge: "Diffusion models are straightforward to define and efficient to train, but to the best of our knowledge, there has been no demonstration that they are capable of generating high quality samples." [E3: Ho 2020 §1]
- Bad (constructed): "However, existing methods still face significant challenges in real-world scenarios."
- Bad (constructed): "To the best of our knowledge, we are the first to address 3D motion generation from text."
The paragraph shape for this move (credit, limit, difference) is in `paragraphs-and-flow.md` §2.7.
Not a problem when: the gap stays implicit because the context already shows it. Human introductions often leave it implicit. When the original paper states no explicit gap, 86 to 96% of model-written versions add one [Sadallah 2026]. Tension is required. An explicit "However, existing methods fail" sentence is not.

## 3. Openings

### 3.1 How good texts open

Rule: the first sentence carries information specific to this text. Choose the device that carries the problem fastest for this reader.
Why: "The first sentence is the most precious real estate in your introduction." [Lipton 2018] Openings in good papers differ widely in device, and each device is chosen to carry the argument [E3 corpus].

| Device | Opening (verbatim) | Source |
|---|---|---|
| A number | "Common images and videos primarily focus on people. Indeed, about 35% of pixels in movies and YouTube videos as well as about 25% of pixels in photographs belong to people [19]." | [E1: Vu 2015 §1] |
| Questions | "Human actions are frequent and essential events within the content of feature films, documentaries, commercials, personal videos, and so forth. “Did Frodo throw the ring into the volcano?” “Did Trinity kiss Neo?”" | [E1: Laptev 2007 §1] |
| A question about a belief | "The overarching goal of machine learning is to produce models that generalize. We usually quantify generalization by measuring the performance of a model on a held-out test set. What does good performance on the test set then imply?" | [E3: Recht 2019 §1] |
| An image | "Consider the image of the bird in Figure 1. Even though this flat two-dimensional picture printed on a page may be the first time we are seeing this particular bird, we can infer its rough 3D shape, understand the camera pose, and even guess what it would look like from another view." | [E2: Kanazawa 2018 CMR §1] |
| A game | "Let’s play a game we call Name That Dataset!" | [E3: Torralba 2011 §1] |
| The problem, flat | "Deeper neural networks are more difficult to train." | [E3: He 2016 abstract] |
| The problem and the gap | "The estimation of 3D human pose from a single image is a longstanding problem with many applications. Most previous approaches focus only on pose and ignore 3D human shape." | [E2: Bogo 2016 §1] |
| The goal | "Our goal is to create realistic animated human bodies that can represent different body shapes, deform naturally with pose, and exhibit soft-tissue motions like those of real humans." | [E2: Loper 2015 §1] |
| A verdict | "Features matter. The last decade of progress on various visual recognition tasks has been based considerably on the use of SIFT [29] and HOG [7]." | [E3: Girshick 2014 §1] |
| History with a turn | "Nearly 75 years ago, Wertheimer [24] pointed out the importance of perceptual grouping and organization in vision and listed several key factors, such as similarity, proximity, and good continuation, which lead to visual grouping. However, even to this day, many of the computational issues of perceptual grouping have remained unresolved." | [E3: Shi 2000 §1] |

The playful devices (game, story) fit some voices and some papers only (`voices.md`).

### 3.2 The generic-opening test

Rule: "If the first sentence for your paper can be pre-pended to any paper in all of ML/big data, delete it." [Lipton 2018]
Why: a sentence that fits every paper tells this reader nothing and signals that the writer has no specific point. Hertzmann's example of what not to write: "The problem of X has attracted considerable interest in the research community." [Hertzmann] Durand, after Shewchuk, calls the discussion of obvious things "grandmothering" [Durand].
- Bad (constructed): "In recent years, 3D human motion generation has attracted increasing attention due to its wide applications in animation, robotics and virtual reality."
- Good: the openings in §3.1. Each fits only its own paper.
Not a problem when: a broad first sentence is followed by the problem within two sentences. "Analyzing and interpreting video is a growing topic in computer vision and its applications." opens a paper whose second paragraph already names the failure modes of existing tools [E1: Laptev 2005 §1]. A broad opening is tolerated when it is short.

### 3.3 How fast to reach the problem

Rule: the problem is in view within the first three sentences. A whole text may open with up to one short paragraph that sets the problem. Inside the text, the point of each paragraph comes first (`paragraphs-and-flow.md` §1.2).
Why: the reader decides early whether the text is for them. The best-written papers reach the problem within one to three sentences whatever the opening device [E1 corpus] [E3 corpus]. Durand: "I usually like it when at the end of the first paragraph, the reader knows what the problem (or the solution) is." Best-Paper's rule: "Keep generic field background to at most two sentences before the specific setting or credit." [Durand] [Best-Paper skill]
The context-first camp (Mensh and Kording) and the content-first camp (Hertzmann, Lipton) agree here. Context is short and specific, and the problem comes by the end of the first paragraph [Mensh & Kording 2017] [Lipton 2018].
Not a problem when: every word of a story opening is the problem in disguise, so the problem is in view from the first sentence even though it is named later. A painting story takes about 150 words before it turns into learning from unpaired image sets [E3: Zhu 2017 §1].

## 4. The through-line

Rule: know the turn of the text before writing. The turn is the point where the reader's expectation meets what the work found, and the text carries the reader from a question to an answer through it. Each paragraph advances the argument by one step, and its first sentence says which step.
Why: a sequence of true statements with no turn gives the reader no reason to read the next paragraph. The turn tells the reader why each step comes where it does [interpretation].
- Good, an expectation that fails, then what follows from it: "While this heuristic improves the accuracy of the recovered flow fields, it actually increases the energy of the objective function. This suggests that what is being optimized is actually a new and different objective." [E2: Sun 2010 §1]
- Bad (constructed): "Motion priors are widely used. They improve accuracy on standard benchmarks. In this paper we study them further."

### 4.1 Each section answers a question the previous one raised

Rule: order sections and paragraphs so that each answers the question the reader has after the previous one. Write the reader's questions down and use them as the outline.
Why: a reader who knows why the next part comes keeps reading. A reader who cannot predict the order rereads or stops. Peyton Jones's whiteboard order: here is a problem, it is interesting, it is unsolved. Then: here is my idea, my idea works, here is how it compares [Peyton Jones 2016]. Widom's introduction answers five questions: what the problem is, why it matters, why it is hard, why it is unsolved, and what the approach is [Widom 2006].
- Good, a discussion built on the reader's questions, one paragraph each: "Why does it work?" / "Why is it more accurate than BlendSCAPE?" / "Why has it not been done before?" [E2: Loper 2015 Discussion]
- Good, one question carried through the text: "In this paper, we aim to answer the following question: does training the perception and control systems jointly end-to-end provide better performance than training each component separately?" [E3: Levine 2016 abstract] And at the end of another paper: "We return to the question posed in the introduction, “is there a benefit in transfer learning from videos?”." [E3: Carreira 2017 §6]
Swap test at section level: if two sections could change places, one of them answers no question the other raised [avoid-ai-writing].

### 4.2 Story beats

Rule: let the real turns of the work show: a surprise, a failed expectation, an objection answered, a problem created by the solution. Report only turns that happened.
Why: tension held until the evidence resolves it keeps the reader reading. Generated narratives lack it: "LLM stories are homogeneously positive and lack tension." [Tian 2024] Human expository text keeps the problem open, reports setbacks and resolves only as far as the evidence allows [interpretation from Tian 2024].
- Surprise: "The surprise is that a vertex-based, skinned, model such as SMPL is actually more accurate than a deformation-based model like BlendSCAPE trained on the same data." Black's group writes 13 "surprise" sentences in four papers, against 2 in eight papers by the other two groups [E2: Loper 2015 §1] [E2 corpus].
- Failed expectation: "First, the extension of OF5 classifier by shape information in OFGrad9 classifier did not improve classification performance in both tests despite our initial expectations." [E1: Laptev 2007 §4.2]
- Objection answered: "With synthetic data the question always arises: Is it sufficiently realistic to tell us how optical flow algorithms will behave on real scenes?" The paragraph then answers it [E2: Butler 2012 §1].
- Arguing against oneself: "One could start by arguing that the reason is not that datasets are bad, but that our object representations and recognition algorithms are terrible [...] However, let us not put all the blame on the algorithms, at least not yet." [E3: Torralba 2011 §5]
- A problem created by the solution: "A unique problem encountered by the control-based approach taken in this work is that the humanoid being actuated in the physics simulator can fall down." [E2: Yuan 2019 §1]
Not a fit when: the beat is staged. A "surprising" result that the setup predicts, or a reveal built with a colon and a short sentence, is a tell (`llm-tells.md`).

### 4.3 Rational reconstruction, not a diary or a list

Rule: present the method as the idealized route that motivates each step. Do not narrate the order in which things were tried, and do not list steps without their reasons.
Why: Shieber names three styles. The continental style states the solution with no motivation. The historical style narrates every failed attempt. The ideal is "an idealized history that perfectly motivates each step in the solution." [Shieber] Readers "do not care about the chronological path by which you reached a result; they just care about the ultimate claim and the logic supporting it" [Mensh & Kording 2017]. Karpathy: "Your paper is not a report, an enumeration of what you've done, or some kind of a translation of your chronological notes and experiments into latex." [Karpathy 2016]
- Good, anomaly to thought experiment to hypothesis to idea: He 2016 spends four introduction paragraphs on why deeper networks fail before the word "residual" appears [E3: He 2016 §1].
- Bad, diary (constructed): "We first tried a GRU, which did not converge. We then switched to a transformer, which overfit, so we added dropout."
- Bad, list (constructed): "First, we extract 2D keypoints. Then, we lift them to 3D. Finally, we refine the result with a temporal model."
Each method step states the challenge that motivates it: "Each time you introduce something, you need to motivate why it's needed." [Durand]

### 4.4 No naive solution followed by patches

Rule: show in one place why the obvious approach fails, then present the method as one idea. Do not build the method as a baseline plus a stack of fixes.
Why: Peng: "Do not first write a naive solution and then our improvements to it. It makes readers think the method is a 4-point (borderline) incremental work." It also "kills the reader's curiosity about how to solve the technical challenge." [Peng notes] Best-Paper repeats the rule: "Do not present a naive solution and then patch it." [Best-Paper skill]
This rule and Shieber's reconstruction ("The obvious thing to try is X. But such-and-such a pithy example shows that that fails miserably.") agree on one use of the obvious approach: one concrete failure that defines the challenge. They part when the method is presented as patches on that baseline. Use the failure to motivate, and present the fix as a single idea [interpretation].
- Good, one failure, then one structural idea: "However, such a translation does not guarantee that an individual input x and output y are paired up in a meaningful way – there are infinitely many mappings G that will induce the same distribution over ŷ." Then, a paragraph later: "These issues call for adding more structure to our objective. Therefore, we exploit the property that translation should be “cycle consistent”" [E3: Zhu 2017 §1]

### 4.5 Do not dress a simple idea in abstraction

Rule: if the method is simple, say so and show it concretely. Do not hide what it does behind new terms and abstract insight.
Why: readers trust what they can picture and check. Peng lists, as not recommended, an introduction that gives only insights and abstract procedures so the method seems novel: "Aim to explain concretely in the introduction how the core contribution is done." [Peng notes] Black: "I see reviewers regularly mistake complexity, difficulty, and technicality for novelty." [Black 2022] Nanda reports that when he does not understand a paper, he ignores it or assumes it is wrong [Nanda 2025].
- Good: "Our MAE approach is simple: we mask random patches of the input image and reconstruct the missing pixels." [E3: He 2022 abstract]
- Good, modesty about ingredients: "We acknowledge that the ingredients for this method have been available for a long time, however nonlinear optimization with tens of millions of variables has only recently become accessible to the computer vision practitioner." [E2: Yu 2022 Discussion]
- Bad (constructed): "We introduce a unified spatio-temporal reasoning paradigm that harmonizes contact-aware priors with holistic scene understanding."
One framing device, kept: when a text uses an analogy, it uses one and pays it off. In Video Google the text-retrieval analogy runs from the title to the last section: "The text retrieval analogy also raises interesting questions for future work." [E3: Sivic 2003] A fresh metaphor per section is a tell [E3 corpus].

## 5. Proportion and omission

### 5.1 Skip moves the reader does not need

Rule: choose the sections and rhetorical moves from the material and the reader. A move that this reader does not need is left out.
Why: a full template wastes the reader's attention on the parts they already know. In linguistics introductions, "a human introduction uses on average 2.67 of the 3 moves and 5.3 of the 10 steps (28% of the originals omit an entire move)". Generated versions realise all moves. "Where a human author selects from the scheme, the models cover it." [Sadallah 2026]
Exemplars that skip: He 2016 and Efros 1999 have no conclusion section [E3 corpus]. Laptev 2009 ends with no future-work sentence [E1: Laptev 2009 §7]. Yu 2022 has a three-paragraph introduction and a five-sentence abstract [E2: Yu 2022]. A README contains only the sections the project needs [Spolsky 2000].
- Bad (constructed outline): Background, Key Features, Challenges, Future Outlook, Conclusion, for a two-page note whose reader asked one question.

### 5.2 Spend words where the reader's difficulty is

Rule: give most words to the step the reader finds hardest or doubts most. Give few to what they accept at once.
Why: the reader's attention is the budget, and equal weight per section spends it on the easy parts. He 2016 gives four paragraphs to the degradation anomaly and one to the idea, because the anomaly is what readers would doubt [E3 corpus] [interpretation]. Peyton Jones's page budget gives two pages to the idea and one to the problem [Peyton Jones 2016].

### 5.3 Each claim lives in one place

Rule: keep an index of claims and give each claim one home paragraph. Other places point to it.
Why: repeated claims make the reader wonder whether the second version differs, and they waste space. "Repetition was the most common weakness found by blind reviewers." [Best-Paper skill] Mensh and Kording: "Only the central idea of the paper should be touched upon multiple times." [Mensh & Kording 2017]
Planned exceptions: the abstract, the introduction and the conclusion each state the main claim, at different depth. The conclusion may repeat it only at a new depth. Widom: "under no circumstances should the paragraph simply repeat material from the Abstract or Introduction. In some cases it's possible to now make the original claims more concrete, e.g., by referring to quantitative performance results." [Widom 2006] Redundancy across modes (text, figure, equation) helps, and the same sentence twice does not [Black 2024] [Pinker 2014].
- Bad (constructed): a section opener that previews and a section closer that recaps the same content ("In this section, we explore ... As we have seen in this section ..."). Catalogues of generated text list this as fractal summarising [Wikipedia AISIGNS].

## 6. Evidence in the story

### 6.1 Claims sized to the evidence

Rule: choose the verb of each claim from the strength of its evidence.
Why: an overclaim invites the reader to look for the counterexample. An underclaim makes them doubt the work. "Under-claiming is as harmful as over-claiming: hedges and disclaimers in the Abstract/Introduction make reviewers doubt the work." [Best-Paper skill] Black: "Do not under-claim." [Black 2024]

| Evidence | Wording |
|---|---|
| Proof | "We prove that ..." |
| Consistent results across benchmarks or settings | "We show that ...", "X outperforms Y on A, B and C by ..." |
| Controlled experiment or ablation | "Removing X reduces Y by Z", "we find that ..." |
| One setting, or a correlation | "We observe that ...", "This indicates ..." |
| An explanation not tested directly | "likely because ..." (rarely, and never for the core idea) |

Ladder from [Best-Paper skill], claim types from [Nanda 2025].
- Good, a labelled conjecture: "We conjecture that the accuracy drops stem from small variations in the human annotation process." [E3: Recht 2019 §3.4]
- Good, a labelled hypothesis: "We hypothesize that it is easier to optimize the residual mapping than to optimize the original, unreferenced mapping." [E3: He 2016 §1]
- Good, a claim with its boundary: "We do not claim that Sintel is representative of all “natural” movies. Rather, we argue that it is sufficiently rich to be a useful challenge for the community [...]" [E2: Butler 2012 §5]
Hedge words and their placement are in `sentences.md` and `words-and-phrases.md`.

### 6.2 The limitation is part of the story

Rule: state each limitation with its cause, and with a fix when one is known. Put it where it applies, or in its own section, as the venue expects.
Why: a reader who finds a limitation the authors hid stops trusting the rest. Nanda: "I generally have a much higher opinion of a piece of work if it clearly acknowledges its limitations up front." Black: "It is vital to discuss the limitations or weaknesses of your method." [Nanda 2025] [Black 2024]
- Good, failure, cause, fix: "Our method may also fail to recognize spatially co-occurring objects (e.g., person on a chair) since patches with multiple objects are currently excluded from training. This issue could be addressed by changing the training objective to allow multiple labels per sample." [E1: Oquab 2014 §4]
- Good, a named failure case with a likely cause: "For example, on the task of dog→cat transfiguration, the learned translation degenerates into making minimal changes to the input (Figure 17). This failure might be caused by our generator architectures which are tailored for good performance on the appearance changes." [E3: Zhu 2017 §6]
- Good, what the method does not learn: "While we learn most model parameters, we do not learn them all. We manually define the segmentation of the template into parts, the topology of the mesh, and the zero pose." [E2: Loper 2015 Limitations]
- Bad (constructed): "Our method may not generalize to all scenarios, which we leave for future work."
Black's framing: "Phrase your limitations as future work, which shows that, while it is a limitation today, there is a practical path forward". Peng limits the section to limits of the task setting, while the exemplar papers also name technical failure cases. State real failure cases with their cause, and frame setting limits as open problems [Black 2024] [Peng notes] [E3 corpus] [interpretation].

### 6.3 Say what the evaluation does not measure

Rule: when the benchmark measures a proxy of the goal, say so and name the proxy.
Why: a reader who sees the gap between goal and metric before the authors mention it discounts the result. Stating it first keeps the result credible [interpretation].
- Good: "Evaluating the true accuracy of a forecasting distribution over all future trajectories is difficult because we do not have access to such ‘ground truth’ from the future. As a proxy, we measure how well a learned policy is able to describe a single annotated test trajectory." [E2: Kitani 2012 §4.2]
- Good: "While our experiments rule out the most dangerous form of adaptive overfitting, we remark that they do not exclude all variants." [E3: Recht 2019 §5]
Anticipate the reader's strongest question and answer it with an experiment: "Is it possible that this method only works because X? If the answer is 'I don't know' and 'no' would be damning, your paper might rightly be rejected." [Lipton 2018]

## 7. Endings

### 7.1 How good texts end

Rule: end on something the reader did not have before the last section. Stop when that is said.
Why: the end is the stress position of the whole text. In the exemplar papers, endings are short and specific: a verdict, a labelled conjecture, an open question, a turn back to the opening [E3 corpus].

| Ending type | Last sentences (verbatim) | Source |
|---|---|---|
| Verdict on the field | "Rather than opposing lines of scientific inquiry, the two are natural and inevitable partners." | [E3: Girshick 2014 §6] |
| Opinion about the future | "How far can the 2-frame classical methods be pushed? Our sense is that they are likely to improve incrementally for several years to come, but that the big gains will come from methods that go beyond the classical formulation to reason more explicitly about surfaces and boundaries and how they move over time." | [E2: Sun 2010 Conclusions] |
| What the user can now do | "SMPL can be exported as an FBX file and we make scripts available to animate the model in common rendering systems. This will allow anyone to realistically animate human bodies." | [E2: Loper 2015 Conclusions] |
| Recommendation to the field | "We recommend future works to visualize the input sequences and report EMFs when demonstrating the results." | [E2: Gao 2022 Discussion] |
| Why the result matters | "Our results without using any paired 3D data are promising since they suggest that we can keep on improving our model using more images with 2D labels, which are relatively easy to acquire, instead of ground truth 3D, which is considerably more challenging to acquire in a natural setting." | [E2: Kanazawa 2018 HMR Conclusion] |
| What was not done | "It would be of great value to also include these models in our comparison but we could not, due to lack of time and space." | [E3: Carreira 2017 §6] |
| A labelled hypothesis | "We hypothesize that this behavior occurs by way of a rich hidden representation inside the MAE. We hope this perspective will inspire future work." | [E3: He 2022 §6] |
| Future work tied to a named weakness | "Moreover, as the current scheme of event detection is not invariant under Galilean transformations, future work should investigate the possibilities of including such invariance and making the approach independent of the relative camera motion (Laptev and Lindeberg, 2002)." | [E1: Laptev 2005 §6] |
| A concession, then a reply | "We agree. However, the community self-corrects precisely through recurring debate about what constitutes reasonable standards for scholarship." | [E3: Lipton & Steinhardt 2018 §6.3] |

A flat recap followed by one concrete next step, or by nothing, is also a good ending. Laptev 2009 closes with four sentences of recap that open with "We presented a method for object detection that combines AdaBoost learning with local histogram features." and has no future-work sentence [E1: Laptev 2009 §7]. Some papers end on results and have no conclusion section [E3: He 2016] [E3: Efros 1999].

### 7.2 What a conclusion adds beyond the abstract

Rule: the conclusion says what the reader can now believe that they could not before, made concrete by the evidence they have now seen.
Why: a reader who reaches the conclusion has read the abstract, so a repeat gives them nothing. Hertzmann: "What can you say about the work that you couldn't before?" Widom asks for claims made "more concrete" with numbers. Nanda finds conclusions "often kind of useless" and allows skipping them. [Hertzmann] [Widom 2006] [Nanda 2025]
Durand accepts a conclusion that restates the case for the paper. The resolution: a restatement is acceptable only at a new depth, with the numbers and the conditions that the body established [Durand] [interpretation].

### 7.3 No upbeat closing, no future-work boilerplate

Rule: do not end on uplift, on promises about the field, or on a generic list of extensions.
Why: generated text drifts positive at the end. Experienced readers of generated text report that "AI tends to be inherently positive, attempting to emotionally uplift the reader, especially towards the conclusion", while human conclusions "end more abruptly and less tidily" [Russell 2025]. Generic future work carries no information. "Future work is optional." [Durand] Black warns that a long list of future work reads as claiming too much of the field [Black 2024].
- Bad (constructed): "In conclusion, this work paves the way for exciting future research in human motion understanding."
- Bad (constructed): "Future work will explore further improvements and applications to other domains."

## 8. The outline method

### 8.1 Section, then paragraph, then sentence

Rule: outline the text at three levels before writing prose. The levels are the line of thought per section, one message per paragraph, and the content of each sentence.
Why: the order of ideas is cheap to change in an outline and expensive in prose. Peng's procedure (translated from Chinese): "first list the writing outline (写作思路, 'line of thought'), then refine the outline of each part, then write the actual English sentences." The outline is complete when "you know what each sentence says". [Peng notes] Foerster: "Each line in the outline captures one idea and will correspond to one paragraph in the final version." Durand: "It is in my opinion a bad idea to start too early writing full paragraphs." [Foerster] [Durand]
Writing the outline also tests the research. "Your introduction will make some claims. Often you will realize that some interesting additional experiment would really test those claims." [Eisner 2010]

### 8.2 Arrow chains for paragraphs

Rule: write each paragraph's line as an arrow chain of its moves.
Why: the arrows force a relation between moves (because, but, so), and a list of nouns does not. Peng's outline of a scene-reconstruction introduction, in English translation: "1. Problem: scene reconstruction → COLMAP works well, how → COLMAP fails on textureless floors and walls, why. 2. Traditional methods: use planes → complex pipeline, many parameters → planes are inaccurate, poor quality. 3. Recent methods: NeRF, VolSDF, NeuS do well on objects → experiments show they fail on textureless indoor regions → many geometries explain a large textureless region." One sentence that grew from chain 3: "Although these methods achieve impressive reconstruction results, they have difficulty in handling low-textured regions such as floors and walls of indoor scenes due to unreliable matching in these regions." [Peng notes]

### 8.3 Worked example (constructed project)

Project (constructed): reconstruct the 3D hand and the held object from egocentric video. Facts the writer does not have are marked `[TODO]`, and the outline never invents them.
Point: during a stable grasp the object moves rigidly with the hand, so visible frames constrain hidden ones. Using this, the method reconstructs the object through occlusion.
Section level, introduction, one line per paragraph:
1. Egocentric video shows hands using objects → 3D reconstruction of both would help robot learning → the hand hides much of the object during a grasp.
2. Current methods reconstruct the object in each frame independently → they fail on frames where the object is mostly hidden → [TODO: share of such frames in the benchmark].
3. During a stable grasp, the object moves rigidly with the hand → visible frames constrain hidden frames.
4. We detect grasp intervals and tie the object pose to the hand pose inside each interval → one optimisation per interval instead of one per frame.
5. On [TODO: benchmark] object pose error on occluded frames drops by [TODO: number] → the method fails when the object slides in the hand.
Sentence level, paragraph 2:
- S1: Recent methods reconstruct hand and object jointly from a single frame [TODO: citations].
- S2: They succeed when most of the object is visible.
- S3: In a grasp, the fingers cover most of the object in [TODO: share] of frames.
- S4: On those frames the object pose is underdetermined, and per-frame estimates jump between frames.
- S5: [TODO: the artefact visible in Fig. 1, for example the object flipping].
What the outline already shows: paragraph 2 ends on the cost, and paragraph 3 opens with the observation that answers it. Line 5 states a limitation without its cause. The outline is revised to add the cause: sliding breaks the rigid-attachment assumption.

### 8.4 The outline changes while writing

Rule: revise the outline whenever drafting exposes a gap, then revise the prose to match.
Why: drafting shows which links are missing. Peng's example outline goes through five versions [Peng notes]. "Writing is an iterative process. It is very common for the plan to change significantly over the writing." [Durand] Gopen and Swan found that fixing the prose fixed the argument: "In real and important ways, the structure of the prose becomes the structure of the scientific argument." [Gopen & Swan 1990]

## 9. Tests of the story

Run these after the draft and before sentence-level polishing.

### 9.1 Reverse outline

Write one line per section, then one line per paragraph, from the finished text. Each line must be a message, and the lines in order must form the argument. The procedure and the fixes are in `paragraphs-and-flow.md` §7. [Peng notes] [Williams & Bizup 2015]

### 9.2 First-sentences read

Read only the first sentence of every paragraph. The sequence should retell the text.
Why: many readers read exactly this. In one study, "79 percent of our test users always scanned any new page they came across; only 16 percent read word-by-word." [Nielsen 1997] In the best-written papers the topic sentences alone retell the argument [E3 corpus].
- Good, first sentences of results paragraphs, in order: "We first evaluate 18-layer and 34-layer plain nets." / "We argue that this optimization difficulty is unlikely to be caused by vanishing gradients." / "Next we evaluate 18-layer and 34-layer residual nets (ResNets)." [E3: He 2016 §4.1]
If the first sentences do not retell the text, the point sentences are missing or buried.

### 9.3 Fresh-reader test

Give only the text to a reader with no context. Use a clean-context agent where the session allows one. Otherwise reread after the draft has left working memory. Ask three questions. What does the text claim? What is the evidence for each claim? What does it assume the reader already knows? Then ask where the reader got lost.
Why: the writer cannot unknow the context. Peyton Jones: "Each reader can only read your paper for the first time once!" What to ask the reader for: "'I got lost here' is much more important than 'Jarva is mis-spelt'". [Peyton Jones 2016] Anthropic's document workflow tests a draft "with a fresh Claude (no context bleed) to verify it works for readers" and asks: "What knowledge or context does this doc assume readers already have?" It stops when the reader answers correctly and "doesn't surface new gaps or ambiguities". [Anthropic doc-coauthoring]
Compare the reader's answer to the point written in §1.2. A mismatch locates the paragraph to fix.

### 9.4 "So what?" and "Says who?" on each paragraph

Ask "So what?" of every paragraph: what does the reader gain, and what cost does it name? A paragraph with no answer is context the reader did not need. Mensh and Kording name the reactions to avoid: "'Why was I told that?' (if the context is missing) or 'So what?' (if the conclusion is missing)". Dreyer's reader asks: "OK, but what does it do, and why do I care?" [Mensh & Kording 2017] [Dreyer 2016] [Williams & Bizup 2015]
Ask "Says who?" of every claim: which number, figure, citation or argument supports it? hzwer asks the writer to "think about how readers might find fault with every sentence". A claim with no support is cut, or weakened to its evidence. When only the owner can supply the support, the claim stays out of the text and the reply names it. [hzwer] [Durand]

## 10. The same story by genre

The engine is the same in every genre: a reader, a problem that is theirs, one idea, evidence, limits. What comes first and what is left out change.

| Genre | What comes first | What the reader wants | What is left out | File |
|---|---|---|---|---|
| Paper | the problem and the idea within the first paragraph, results with numbers by the end of the introduction | to judge the contribution and the evidence | the history of the work, roadmap paragraphs, implementation detail in the introduction | `paper.md` |
| README | what it is, in one line, then a working example with its output | to decide fast whether to use it, then to use it | motivation essays, adjective feature lists, sections the project does not need | `readme-and-docs.md` |
| Docs page | the task (how-to), the facts (reference), or the question (explanation) | to do, to look up, or to understand | explanation inside steps, persuasion | `readme-and-docs.md` |
| Project page | a teaser with a plain caption of one or two sentences (input to output) | to see the result in seconds | derivations and method detail | `web-page.md` |
| Blog explainer | who it is for and what they get, a concrete case | to understand one idea, with the author's reason | preamble, a recap at the end | `web-page.md` |
| Internal report | the outcome, then measured, inferred and suggested, kept apart | the result and whether to act | voice, suspense, the history of the process | `internal.md` |

Sources for the rows: [Widom 2006] [art-of-readme] [Diátaxis] [Morkes & Nielsen 1997]. The project-page and blog rows are [interpretation] from close readings of such pages. README order follows the reader's exit: elements are ordered by "how quickly they let someone 'short circuit' and bail on your module." [art-of-readme] Web readers scan, and Pernice advises: "Include the most important points in the first two paragraphs on the page." [Pernice 2017]
