# Sentences in public text

Level 3 of public text: papers first, also documentation and web pages. This file says how to build a sentence that a reader understands on the first pass. Machine-sounding sentence patterns are cataloged in `llm-tells.md`. Connectives between sentences and paragraph structure are in `paragraphs-and-flow.md`. Load this file together with `SKILL.md`.

## Contents

1. The points that matter most
2. Who does what
   - 2.1 Characters as subjects, actions as verbs
   - 2.2 Subject and verb early and close
   - 2.3 One point per sentence, with its evidence or its price
3. Where information goes
   - 3.1 Topic position: old information first
   - 3.2 Stress position: the news last
   - 3.3 Numbers, names and new terms
4. Length and rhythm
   - 4.1 The human ranges
   - 4.2 Long sentences that stay readable
   - 4.3 Short sentences at the turns
   - 4.4 No runs of equal length, no staccato
5. Openers
   - 5.1 Vary by content, not by rule
   - 5.2 Purpose first
   - 5.3 Where "however" goes
   - 5.4 Start from the previous sentence
6. Active, passive and "we"
7. The trailing participial clause
8. Parallel form, pairs and contrast
9. Punctuation
10. Questions
11. Sentences with mathematics
12. Revising one sentence
13. How the internal register differs

Example conventions. "Good" examples are verbatim pre-2023 human text or verbatim examples from the craft sources. "Bad" examples are constructed and marked. A constructed "after" keeps every fact of its "before". Exemplar text is a model of form: never copy a sequence of eight or more words from it into new text. The exemplar corpora, all written before 2023:
- E1: 12 Laptev-group papers, 2005 to 2021.
- E2: 12 papers from the Black, Kanazawa and Kitani groups, 2010 to 2022.
- E3: 14 papers by other senior authors, 1999 to 2022.

Full tables are in `ranges.md`.

## 1. The points that matter most

1. Make the main character the subject and its action the verb. Reach the verb early, next to its subject. [Williams & Bizup 2015] [Gopen & Swan 1990]
2. Put old information first and the news last. The number, the name or the new term that matters goes in the stress position at the end. [Gopen & Swan 1990]
3. One stress-worthy point per clause. A claim travels with its evidence or its price in the same sentence. [Gopen & Swan 1990] [E1 corpus]
4. Let length follow content. Good papers have a median near 20 words and a spread near 10 words. Short sentences sit at the turns. Avoid runs of equal length and avoid staccato. [E1 corpus] [E2 corpus] [Desaire 2023]
5. Choose active or passive by topic continuity and by whether the actor matters. About 20 to 25% passive sentences is normal in a paper. [Williams & Bizup 2015] [E1 corpus]
6. Name the logical relation between clauses. A trailing ", -ing" clause hides it. In a paper keep it rare (about one sentence in 40), with a number or a specific inference, and never as an empty evaluation. [Reinhart 2025] [E1 corpus] [E2 corpus] [E3 corpus] [interpretation]
7. The opener follows the content: the topic, a condition, a purpose, a contrast. Never vary openers for variety alone. [Williams & Bizup 2015]
8. Punctuation is syntax and depends on the genre. In papers, no dash as the default clause joiner. [Freeburg 2026] [E1 corpus]

## 2. Who does what

### 2.1 Characters as subjects, actions as verbs

Rule: the grammatical subject names the main character of the sentence: a person, a model, a loss, a dataset. The verb names what that character does.

Why: readers call prose "clear" when subjects name characters and verbs name their actions. They call it "dense" when abstract nouns are subjects and the actions sit in nouns. [Williams & Bizup 2015] Instruction-tuned LLMs write noun-heavy prose with fewer verbs, even when asked to imitate informal speech. [Reinhart 2025]

- Craft pair: "Our lack of data prevented evaluation of UN actions in targeting funds to areas most in need of assistance." → "Because we lacked data, we could not evaluate whether the UN had targeted funds to areas that most needed assistance." [Williams & Bizup 2015]
- Good: "The PD controllers act like damped springs and compute the torques to be applied at each joint." [E2: Yuan 2019 §1]
- Good: "Our algorithm “grows” texture, pixel by pixel, outwards from an initial seed." [E3: Efros 1999 §1.2]
- Bad (constructed): "The estimation of global trajectories by monocular methods suffers from the accumulation of drift over long sequences."
- After (constructed): "Monocular methods accumulate drift when they estimate global trajectories over long sequences."

Diagnostic: "Ignoring short (four- or five-word) introductory phrases, underline the first seven or eight words in each sentence." If they hold an abstract noun as subject and no verb, rebuild the sentence. [Williams & Bizup 2015]

### 2.2 Subject and verb early and close

Rule: reach the main verb within the first 12 to 15 words. Keep the subject next to its verb. Move a long modifier to the front, after the main clause, or into its own sentence.

Why: "Anything of length that intervenes between subject and verb is read as an interruption, and therefore as something of lesser importance." Until the verb arrives, the reader does not know what the subject does. [Gopen & Swan 1990]

- Craft pair: "Wordsworth, in the fifth book of The Excursion, gives a minute description of this church." → "In the fifth book of The Excursion, Wordsworth gives a minute description of this church." [Strunk 1918]
- Craft pair: "The classifier, which was trained on 1,200 labeled images collected at three hospitals over two years under the protocol in Section 2, reached 94% accuracy on the test set." → "The classifier reached 94% accuracy on the test set. We trained it on 1,200 labeled images collected at three hospitals over two years (Section 2)." [sciwrite]
- Bad (constructed): "The motion prior, which we pretrain on AMASS for 200 epochs with a KL weight of 0.01 and a 64-frame window, reduces jitter."
- After (constructed): "The motion prior reduces jitter. We pretrain it on AMASS for 200 epochs, with a KL weight of 0.01 and a 64-frame window."

Not a problem when: the material between subject and verb is short (an appositive of three or four words).

### 2.3 One point per sentence, with its evidence or its price

Rule: give each clause one point that deserves stress. Keep a claim and the number that supports it, or the cost that comes with it, in the same sentence.

Why: "A sentence is too long when it has more viable candidates for stress positions than there are stress positions available." [Gopen & Swan 1990] A claim separated from its evidence reads as an assertion, and the number in the next sentence reads as a new point. In the Laptev-group papers, claims travel with their evidence or their price in the same sentence. [E1 corpus]

- Good: "The method is shown to improve state-of-the-art results on the standard KTH action dataset by achieving 91.8% accuracy." [E1: Laptev 2008 abstract]
- Good: "As one contribution of this paper, we show that the use of sparse MPEG flow instead of the dense OF improves the speed of feature extraction by two orders of magnitude and implies only minor reduction in classification performance." [E1: Kantorov 2014 §1]
- Good: "Despite their sample quality, our models do not have competitive log likelihoods compared to other likelihood-based models" [E3: Ho 2020 §1]
- Craft pair: write "Method X lowers the error from 12.4 to 8.1 while running 3× faster", not "Method X improves accuracy and speed. It lowers the error from 12.4 to 8.1. It runs 3× faster." [Best-Paper skill]

Two failure directions:
- Overloaded: three or more independent ideas joined by "and", "but", "whereas" or "which". Split them. [sciwrite]
- Fragmented: a run of sentences that each carry one bare fact and no relation. Merge them so that each sentence carries a cause, a contrast, a means or a consequence. [Best-Paper skill] Strunk's example, 51 words → 26 words: "Macbeth was very ambitious. This led him to wish to become king of Scotland. The witches told him that this wish of his would come true. The king of Scotland at this time was Duncan. Encouraged by his wife, Macbeth murdered Duncan. He was thus enabled to succeed Duncan as king." → "Encouraged by his wife, Macbeth achieved his ambition and realized the prediction of the witches by murdering Duncan and becoming king of Scotland in his place." [Strunk 1918]

## 3. Where information goes

### 3.1 Topic position: old information first

Rule: begin the sentence with the character whose story it tells, and with information the reader already has from the previous sentence.

Why: "Readers expect a unit of discourse to be a story about whoever shows up first." The topic position gives "linkage (looking backward) and context (looking forward)." Gopen and Swan call the misplacement of old and new information "the No. 1 problem in American professional writing today." [Gopen & Swan 1990]

- Craft pair: "The dramatists of the Restoration are little esteemed to-day." / "Modern readers have little esteem for the dramatists of the Restoration." Strunk: "The first would be the right form in a paragraph on the dramatists of the Restoration; the second, in a paragraph on the tastes of modern readers." [Strunk 1918]
- Good: "Learning CNNs, however, amounts to estimating millions of parameters and requires a very large number of annotated image samples. This property currently prevents application of CNNs to problems with limited training data." [E1: Oquab 2014 abstract]

The second sentence of the Oquab example opens with "This property", the old information, and ends on the consequence, the news.

### 3.2 Stress position: the news last

Rule: end the sentence on the new, important information. Move attributions, conditions and pointers to the front or into a parenthesis. Never end on metadiscourse.

Why: "readers naturally emphasize the material that arrives at the end of a sentence." [Gopen & Swan 1990] A colon or a semicolon creates a second stress position inside a long sentence. [Gopen & Swan 1990] "The principle that the proper place for what is to be made most prominent is the end applies equally to the words of a sentence, to the sentences of a paragraph, and to the paragraphs of a composition." [Strunk 1918]

- Craft pair: "This steel is principally used for making razors, because of its hardness." → "Because of its hardness, this steel is principally used in making razors." [Strunk 1918]
- Craft pair: "Global warming could raise sea levels to a point where much of the world's low-lying coastal areas would disappear, according to most atmospheric scientists." → "According to most atmospheric scientists, global warming could raise sea levels to a point where much of the world's low-lying coastal areas would disappear." [Williams & Bizup 2015]
- Craft, bad ending: "Particularly avoid ending with anticlimactic metadiscourse: Job opportunities in computer programming are getting scarcer, it must be remembered." [Williams & Bizup 2015]
- Good: "When comparing the speed of feature extraction for both methods measured on videos with 640 × 480 pixels spatial resolution, our method achieves 168fps which is about 7 times faster than real-time and 140 times faster compared to [35]." [E1: Kantorov 2014 §5.1]
- Bad (constructed): "A 23% reduction in jitter on 3DPW is achieved by our method, as can be seen in Table 4."
- After (constructed): "On 3DPW, our method reduces jitter by 23% (Table 4)."

### 3.3 Numbers, names and new terms

Rule: put a number at the end when it is the news. Put a known name at the start when it links back. Describe a new thing first and give its name at the end of the sentence.

Why: the same two positions. A reader who meets a new term at the start of a sentence has nothing to attach it to. [Williams & Bizup 2015]

- Good (condition first, number last): "Up to p = 0.2 the performance decreases insignificantly, i.e., by less than two percent. At p = 0.4 the performance decreases by around 10%." [E1: Laptev 2008 §4.3]
- Craft (new term last): "The incubation of peripheral-blood lymphocytes with a lymphokine, interleukin-2, generates lymphoid cells that can lyse fresh, noncultured, natural-killer-cell-resistant tumor cells but not normal cells. We term these cells lymphokine-activated killer (LAK) cells." [Williams & Bizup 2015]
- Bad (constructed): "We propose ContactNet, which predicts per-frame foot contacts from 2D keypoints and uses them to correct global translation."
- After (constructed): "We predict per-frame foot contacts from 2D keypoints and use them to correct global translation. We call this network ContactNet."

## 4. Length and rhythm

### 4.1 The human ranges

Sentence length in the body text of the exemplar corpora:

| Corpus | Mean | Median | Std | Under 10 words | Over 35 words |
|---|---|---|---|---|---|
| E1, 12 Laptev-group papers | 21.6 | 19.8 | 10.6 | 7.8% | 8.0% |
| E2, 12 Black, Kanazawa, Kitani papers | 21.9 | 20.1 | 10.4 | 7.2% | 9.1% |
| E3, 14 papers by other senior authors | 23.1 | 20.9 | 11.7 | 8.2% | 12.8% |

Single papers spread wider. The MAE paper has a median of 15 words, with 19% of sentences under 10 words. The DDPM paper has a median of 25, with 25% of sentences over 35 words. Laptev's own first-author papers have a mean of 23.6 and a spread of 12.4. [E1 corpus] [E3 corpus] Introductions of award papers from 2021 to 2025 average 23 words per sentence (p10 to p90: 20 to 29). About one sentence in nine has 12 words or fewer. [Best-Paper skill]

What separates human from machine text is the spread, not the mean. In a comparison of Science Perspectives articles with GPT-3.5 versions, "the average sentence length was not a useful discriminator ... the standard deviation of the sentence length ... was a valuable differentiator". Humans write more sentences of 35 words or more and more of 10 words or fewer. [Desaire 2023]

Rule for papers: no cap. Aim inside the ranges above. Short sentences go at the turns. No runs of equal length. Check with `scripts/textstats.py` and read its output as signals, not targets (`ranges.md`).

Not a problem when: an abstract has uniform medium sentences. Its form is compressed by convention. [sciwrite]

### 4.2 Long sentences that stay readable

Rule: a long sentence works under three conditions. The main clause comes first and the rest branches to the right. Parallel content has parallel form. Each stress-worthy item ends its own clause. Inside a sentence, a numbered list ("(i) ..., (ii) ..., (iii) ...") can carry several items.

Why: "Long sentences need not be difficult to read; they are only difficult to write." [Gopen & Swan 1990] A long sentence fails when it holds more points than stress positions, or when it stacks one subordinate clause on another. [Williams & Bizup 2015]

- Good (list inside a sentence): "Our method differs from the one proposed by Levi and Weiss [15] in three main respects: (i) we introduce WFLD weak learner for vector-valued features, (ii) we use position-dependent histogram features and (iii) we artificially enlarge the positive training set." [E1: Laptev 2009 §4.1]
- Good (right-branching): "The aim of this work is to retrieve those key frames and shots of a video containing a particular object with the ease, speed and accuracy with which Google retrieves text documents (web pages) containing particular words." [E3: Sivic 2003 §1]
- Good (colon as second stress position): "In addition to capturing shape statistics, there is a second advantage to using a generative 3D model: it enables us to reason about interpenetration." [E2: Bogo 2016]
- Craft pair (summative modifier instead of a tacked-on "which"): "Economic changes have reduced Russian population growth to less than zero, which will have serious social implications." → "Economic changes have reduced Russian population growth to less than zero, a demographic event that will have serious social implications." [Williams & Bizup 2015]

In coordination, order the elements from shorter to longer. [Williams & Bizup 2015] Split a sentence that passes about 35 words when it hides the paragraph's main claim in a trailing clause. [Best-Paper skill] Split a result sentence packed with parenthetical metric names. [E2 corpus]

### 4.3 Short sentences at the turns

Rule: use a short sentence for the turn of the argument, the main claim, a verdict or a cause. Two to four per introduction is typical. Never three in a row.

Why: "Readers remember the short ones, because they sit at the pivots." [Best-Paper skill] A short sentence after long ones is stressed by contrast. [interpretation]

- Good: "Optical flow is different." [E2: Butler 2012 §1]
- Good: "Features matter." [E3: Girshick 2014 §1]
- Good: "This does not work." [E2: Loper 2015 Discussion]
- Good: "The inverse holds for KTH actions." [E1: Laptev 2008 §4.1]
- Good: "We agree." [E3: Lipton & Steinhardt 2018 §6.3]
- Bad (constructed): "Optical flow, however, presents a unique and multifaceted set of challenges that set it apart."

Not a problem when: a section has no turn and therefore no short sentence.

### 4.4 No runs of equal length, no staccato

Rule: do not write four or more consecutive sentences of nearly the same length and shape. Do not chop an argument into a string of short sentences without relations. [sciwrite]

Why: uniform length and shape produce "mechanical symmetry and sing-song". [Strunk 1918] Low variance is the most replicated difference between LLM and human text. [Desaire 2023] [interpretation] The opposite fix fails too: "a string of short sentences with no question, no anomaly and no test reads as choppy, not exact". [E3 corpus] More than about 20% short sentences reads like a blog post. [Best-Paper skill]

- Craft, bad: "The third concert of the subscription series was given last evening, and a large audience was in attendance. Mr. Edward Appleton was the soloist, and the Boston Symphony Orchestra furnished the instrumental music. The former showed himself to be an artist of the first rank, while the latter proved itself fully deserving of its high reputation." [Strunk 1918]
- Craft (Gary Provost, as quoted by Scott Alexander): "This sentence has five words. Here are five more words. Five-word sentences are fine. But several together become monotonous." [Scott Alexander 2016]
- Bad (constructed): "The proposed framework integrates temporal attention with spatial encoding to capture motion dynamics. This design enables the model to generalize across diverse datasets effectively. Furthermore, extensive experiments demonstrate consistent improvements over strong baselines."

The fix is a recast "whichever best represent the real relations of the thought". [Strunk 1918] Join two facts that have a relation, and give a turn its own short sentence. A mechanism can take a long one. Never add fragments, asides or invented details to create variety.

## 5. Openers

### 5.1 Vary by content, not by rule

Rule: open each sentence with what it is about: the topic, a condition, a purpose, a contrast, a link to the previous sentence. Do not vary openers for variety. Do not repeat one opener by habit either.

Why: varying subjects for variety breaks the topic string that holds a paragraph together. [Williams & Bizup 2015] Yet "If two sentences in a row start with the same word, it sounds unwieldy", unless the repetition is deliberate parallel form. [Scott Alexander 2016] Sticky words such as "this" and "also" should not open consecutive sentences. [Knuth 1989]

What good papers do:
- In E1, "The", "We", "In" and "To" are the most frequent first words. "We" opens 3 to 16% of sentences in Laptev's own papers, and 15.3% on average across E1. In E3 the average is 9.9% (range 2 to 21%). In the Black-group papers "The" is the top opener: the thing studied is the subject. [E1 corpus] [E3 corpus] [E2 corpus]
- In award-paper introductions, 54% of sentences open with the subject and 21% with a prepositional phrase or clause. Another 17% open with "We" or "Our", and 13% with a connective. [Best-Paper skill]
- Additive openers (Moreover, Furthermore, Additionally, In addition) start 1.3% of sentences in E2. [E2 corpus]
- "So" and "But" open sentences in some of the clearest E3 papers: "So neither forward nor backward signals vanish." [E3: He 2016 §4.1] "But experiments show that our current solvers on hand are unable to find solutions that are comparably good or better than the constructed solution (or unable to do so in feasible time)." [E3: He 2016 §1]

Connectives between sentences, and their rates, are covered in `paragraphs-and-flow.md`.

### 5.2 Purpose first

Rule: when the reader needs the reason before the action, open with "To X, we Y." The action then lands in the stress position.

Why: the reader learns why before what, and reads the action as the answer to a stated need. [interpretation]

Rates: purpose-first sentences run at 1.7 to 3.5 per 1000 words in Laptev's own papers, about one sentence in 16 to 27. Across E1 the range is 0.4 to 3.5, and in E3 it is 0 to 1.2. The form is a signature of one group, so use it where the purpose matters, not as a default. [E1 corpus] [E3 corpus]

- Good: "To avoid the difficulty of manual annotation, we make use of movie scripts (or simply “scripts”)." [E1: Laptev 2008 §2]
- Good: "To overcome the frequently limited number of positive training samples, we found it particularly useful to artificially enlarge the positive training set as follows." [E1: Laptev 2009 §4]
- Good: "To tackle problem (1) where sample independence limits model diversity, we introduce a new random variable and a set of learnable deterministic mapping functions to correlate the motion samples." [E2: Yuan 2020 §1]
- Bad (constructed): "We leverage movie scripts, which crucially enables scalable annotation."

Do not open two consecutive sentences with "To".

### 5.3 Where "however" goes

Rule: put "however" after the subject when the subject is the topic and should stay first. Put it first when the contrast applies to the whole previous sentence, or when the subject is new. Do not start every second paragraph with "However,".

Why: the topic position belongs to the topic. "However" inside the sentence keeps the topic first and still marks the turn. [Gopen & Swan 1990] [interpretation]

Both positions are human:
- Laptev's own papers: 15 inside the sentence, 2 sentence-initial. Black-group papers: 16 of 19 inside. [E1 corpus] [E2 corpus]
- E3 overall: 78 sentence-initial, 17 inside. The ResNet and DDPM papers prefer the inside position. [E3 corpus]
- Rate: about 0.9 to 1.4 per 1000 words across the three corpora. [E1 corpus] [E2 corpus] [E3 corpus]

- Good (inside): "Motion estimation at dense grid, however, is a time-consuming process that limits the speed of feature extraction." [E1: Kantorov 2014 §1]
- Good (inside): "Automatic annotation of human actions from scripts, however, is associated with several problems." [E1: Laptev 2008 §2]
- Good (initial): "However, obtaining paired training data can be difficult and expensive." [E3: Zhu 2017 §1]

### 5.4 Start from the previous sentence

Rule: open with a word that picks up the previous sentence: its key noun, "this" followed by a noun, or "such a" followed by a noun.

Why: when old information comes first, the reader needs no "therefore". [Best-Paper skill] A bare "this" makes the reader search for the referent. [Widom 2006] [sciwrite]

- Craft: "Repeat the key noun of the previous sentence at the start of the next (“… a 2D dilation filter. This filter …”)." [Best-Paper skill]
- Good: "There are several challenges, however, in training such a model in an end-to-end manner." [E2: Kanazawa 2018 HMR]
- Craft, bad: "Our experiments test several different environments and the algorithm does well in some but not all of them. This is important because ..." [Widom 2006]

## 6. Active, passive and "we"

Rule: choose the voice by two questions. Does the reader need to know who acts? Which voice keeps the topic of the paragraph in the subject? Use the passive when the actor is unknown or irrelevant (procedures, data collection), or when the patient is the topic. Use the active with a named actor for decisions, claims and anything the reader needs attributed.

Why: Williams's three questions: "1. Must your readers know who is responsible for the action? 2. Would the active or passive verb help your readers move more smoothly from one sentence to the next? 3. Would the active or passive give readers a more consistent and appropriate point of view?" [Williams & Bizup 2015] "'Pollen is dispersed by bees' is the superior sentence if it appears in a paragraph that intends to tell us a continuing story about pollen." [Gopen & Swan 1990]

Rates: passive sentences are 22.7% of E1 (15 to 34% per paper), 21.7% of E2 and 26.8% of E3 (12 to 59%). GPT-4o uses the agentless passive at roughly half the human rate, so a normal amount of passive in a methods section is human. Do not purge it. [E1 corpus] [E2 corpus] [E3 corpus] [Reinhart 2025]

- Good (the body is the topic, the renderer is irrelevant): "A human body with a random 3D pose, random shape and random texture is rendered from a random viewpoint for some random lighting and a random background image." [E1: Varol 2017 §3.1]
- Good (procedure): "This analysis is performed on the Middlebury training set by changing only one property at a time." [E2: Sun 2010 §4]
- Bad (constructed, the actor of a decision hidden): "It was decided to discard sequences shorter than 30 frames."
- After (constructed): "We discard sequences shorter than 30 frames."
- Craft pair (dangling modifier): "“Using a finite-volume method, the flow was solved” says the flow used the method." → "Using a finite-volume method, we solved the flow." [sciwrite]

"We": about 19 per 1000 words in E1 and E2 and 14 in E3 (range 4 to 28 across papers). [E1 corpus] [E2 corpus] [E3 corpus] The sources disagree on how far "we" should reach. Knuth reads "we" as "you and me together". Black objects to "we" for what the method computes. The resolution:
- "we" for the authors' decisions, claims and experiments: "We train on AMASS", "We hypothesize".
- the method, model or module as subject for computation. Black: "Avoid saying things like 'Next we optimize over the shape space.' You don't do the optimizing, the method does the optimizing. 'Next, the method optimizes over the shape space.'" [Black 2024]
- a figure or table as subject for what it shows: "Figure 2 shows an overview of our system." [E2: Bogo 2016 §3]

No false agency for software. "Algorithms don't try, just as they don't think." [Lipton 2018] Conventional verbs such as "the model learns" are fine. [interpretation]

## 7. The trailing participial clause

Rule: in a paper, about one sentence in 40 ends in ", -ing ..." (2 to 3% in the pre-2023 exemplars, 1.9% in the Laptev group). Keep a tail only when it carries a number or a specific inference. Never use the empty kind that only evaluates (", highlighting the importance of ..."). When the tail states a relation, name the relation with a conjunction or give it a sentence.

Why: a comma followed by an "-ing" verb hides the logical relation. The reader must guess whether the tail is a cause, a result, a means or a simultaneous event. The tail also sits in the stress position, so an evaluation placed there ("highlighting the effectiveness of ...") takes the emphasis that belongs to the result. [interpretation] [Williams & Bizup 2015]

Rates:
- Instruction-tuned LLMs use present participial clauses at 2 to 5 times the human rate (GPT-4o 5.3 times). [Reinhart 2025] Seven open models over-use them in all five registers tested. [Nieth 2026]
- Pre-2023 papers: 1.9% of sentences in E1, 3.3% in E2 (about one in 30), 2.9% in E3 (0.6 to 5.6% per paper). [E1 corpus] [E2 corpus] [E3 corpus]
- Award papers from 2021 to 2025: a median of 8% of sentences, against 32% in typical AI drafts. [Best-Paper skill]
- The counting rules differ between these sources. Compare a draft with one source at a time.

Human tails carry a concrete consequence, a number or a specific inference:
- Good: "Results in Table 1, Table 2, and Figure 5 show that this simple approach fixes a large number of mislocalized detections, boosting mAP by 3 to 4 points." [E3: Girshick 2014]
- Good: "Apart from six shorter action sequences, each sequence is 50 frames long, giving 49 flow fields per clip." [E2: Butler 2012]
- Good (an inference): "We show by experiments (Fig. 7) that the learned residual functions in general have small responses, suggesting that identity mappings provide reasonable preconditioning." [E3: He 2016 §3.1]

The four rewrites:

| Relation | Before (constructed) | After (constructed) |
|---|---|---|
| cause: because | "Accuracy drops on 3DPW, reflecting the domain gap between studio and outdoor video." | "Accuracy drops on 3DPW because of the domain gap between studio and outdoor video." If the cause is not tested, write "probably because". |
| result: so | "We render each sequence from four virtual cameras, increasing the training set to 2.4M frames." | "We render each sequence from four virtual cameras, so the training set grows to 2.4M frames." |
| means: by | "The model handles occlusion, using a learned motion prior to fill in missing joints." | "The model handles occlusion by filling in missing joints with a learned motion prior." |
| separate claim: new sentence | "Our method outperforms all baselines on EMDB, highlighting the effectiveness of the contact module." | "Our method outperforms all baselines on EMDB." The claim about the contact module needs its own sentence and its own evidence: [TODO: the ablation without the contact module]. Without that evidence, cut it. |

The craft sources give the same moves [Best-Paper skill]:
- because: "Inference is 20× faster because each scale is predicted in parallel."
- by: "TaylorRand avoids the exponential graph by propagating Taylor coefficients."
- while, for two results: "Method X lowers the error from 12.4 to 8.1 while running 3× faster."

Choosing the conjunction often shows that the relation is unknown. That is a finding: hedge the claim or cut it.

Not a problem when: the "-ing" word is a preposition ("using", "including", "following", "according to"). A tail that adds a concrete consequence or a number is also fine, as in the human examples above.

## 8. Parallel form, pairs and contrast

Parallel form. Rule: give parallel content parallel form, and only parallel content. Why: "The likeness of form enables the reader to recognize more readily the likeness of content and function." [Strunk 1918] "Vary the sentence structure and the choice of words, to avoid monotony. But use parallelism when parallel concepts are being discussed." [Knuth 1989]

- Craft pair: "Formerly, science was taught by the textbook method, while now the laboratory method is employed." → "Formerly, science was taught by the textbook method; now it is taught by the laboratory method." [Strunk 1918]
- Good: "Besides the question what to measure, the question where to measure obviously has a large impact on recognition performance." [E1: Laptev 2009 §1]
- Good: "Like SCAPE, the SMPL model decomposes body shape into identity-dependent shape and non-rigid pose-dependent shape; unlike SCAPE, we take a vertex-based skinning approach that uses corrective blend shapes." [E2: Loper 2015 §3]

Pairs and triads. Rule: list as many items as there are. Two items and four items are as normal as three. Why: in argumentative essays, LLM texts use about twice as many lists of three as expert human texts (7.13 against 3.73 per 1,500-word essay). [Saying More 2026] Paired adjectives in a fixed template ("a poetic and visually stunning film") mark generated text. [Shaib 2024] Self-praise pairs and triads ("simple and scalable", "simple, effective, and scalable") occur in some good human papers, and they are a habit not to copy. [E3 corpus]

- Bad (constructed): "Our model is accurate, efficient and robust." Each adjective needs its evidence (section 2.7 of `words-and-phrases.md`). An adjective without evidence goes.

Contrast. Rule: state what is. Use "not X but Y" only against a belief the reader really holds, and at most once or twice in a paper. Why: "the reader is dissatisfied with being told only what is not; he wishes to be told what is." [Strunk 1918] In award-paper introductions such antitheses occur in a median of 3% of sentences. [Best-Paper skill] Claude models use the "not X but Y" figure at 2.2 times the human rate in speeches. In academic abstracts the ratio is similar but not significant. [Boggia 2026]

- Good (against the field's default): "Our experiments suggest the key element of Neural Radiance Fields is not the neural network but the differentiable volumetric renderer." [E2: Yu 2022 §1]
- Good (against the obvious diagnosis): "This is not a problem of vector quantization (the regions that are in common are correctly matched), but due to few features being detected for this type of scene (pavement texture)." [E3: Sivic 2003 §5.1]
- Bad (constructed): "Our method is not merely an improvement; it is a paradigm shift in motion synthesis."
- Craft pair (positive form): "He was not very often on time." → "He usually came late." [Strunk 1918]

Not a problem when: the negation is the finding ("the difference was not significant"). Keep "not" there. [sciwrite]

## 9. Punctuation

Punctuation marks the structure of a sentence. Use each mark for its function, at a human rate for the genre.

Rates per 1000 words in the exemplar corpora:

| Mark | E1 | E2 | E3 |
|---|---|---|---|
| colon | 1.9 (0.3 to 3.7) | 3.9 (Kitani group 7.0) | 3.2 (1.2 to 6.2) |
| semicolon | 1.2 (0 to 4.1) | 2.0 (Black group 3.9) | 1.2 (0 to 3.4) |
| parentheses, math included | 14.5 | 13.8 | 15.3 |
| dash | 0 in 9 of 12 papers, at most 1.4 | about 0, with spaced en dashes at 0.2 to 1.1 in five papers | 1.0 (0 to 4.7) |

For comparison: published human essays average 3.23 em dashes per 1000 words, with a range of 0.33 to 17.12 across writers. In essays, Claude models produce 7.5 to 9.1 by default and close to zero when told to avoid them. [Freeburg 2026]

| Mark | Paper | README, docs | Web page, blog |
|---|---|---|---|
| em dash | none by default, at most one per page when nothing else fits | rare | allowed at about 3 per 1000 words or fewer, never two in one paragraph |
| semicolon | allowed, rare | rare | allowed |
| contraction | none | allowed in guides and READMEs, not in reference pages | yes |
| exclamation mark | never | rare | rare |

Colon: introduces what the first clause promises (an explanation, a definition, a list) and creates a second stress position. [Gopen & Swan 1990]
- Good: "When deeper networks are able to start converging, a degradation problem has been exposed: with the network depth increasing, accuracy gets saturated (which might be unsurprising) and then degrades rapidly." [E3: He 2016 §1]

Semicolon: joins two clauses that make one point, often a contrast in parallel form (the SMPL example in section 8).

Parentheses: for glosses, short asides, numbers, units and pointers. Content that the argument needs belongs in the sentence. [Durand]
- Good: "To avoid the difficulty of manual annotation, we make use of movie scripts (or simply “scripts”)." [E1: Laptev 2008 §2]

Dash rewrites in a paper [Best-Paper skill]:

| Instead of | Write |
|---|---|
| "Our model — trained once — handles any scene." | "Trained once, our model handles any scene." |
| "This leads to a tradeoff — quality or speed." | "This forces a tradeoff between quality and speed." or a colon |
| "The answer is simple — X." | "The answer is simple: X." or a short second sentence |

"Do not use exclamation marks (ever!)." [Black 2024]

## 10. Questions

Rule: ask a question where the reader would ask it. Four places fit: opening a problem, framing an experiment, anticipating an objection, and ending on an open problem. Answer the question in the same paragraph or with a named experiment.

Why: a real question puts the reader inside the argument, and the next sentences read as the answer. In argumentative essays, expert human authors use 5.55 rhetorical questions per essay against 2.28 for LLMs. [Saying More 2026] In papers the rate is lower and varies by voice. E1 has 0.3 per 1000 words and E3 has 0.5, with 14 questions in one 4,200-word analysis paper. The Black-group papers have 0 to 4 each. [E1 corpus] [E3 corpus] [E2 corpus]

- Good (opening a problem): "But what has led to this progress?" [E2: Sun 2010 §1]
- Good (opening a problem): "Driven by the significance of depth, a question arises: Is learning better networks as easy as stacking more layers?" [E3: He 2016 §1]
- Good (stating the stake): "Will we need to collect millions of annotated images for each new visual recognition task in the future?" [E1: Oquab 2014 §1]
- Good (anticipating an objection): "With synthetic data the question always arises: Is it sufficiently realistic to tell us how optical flow algorithms will behave on real scenes?" [E2: Butler 2012 §1]
- Good (framing an experiment, run-in head): "How important is the history encoding for VLN?" [E1: Chen 2021 §4.2]
- Good (framing an experiment, indirect): "In this section we evaluate if spatio-temporal grids improve the classification accuracy and which grids perform best in our context." [E1: Laptev 2008 §4.1]
- Good (closing on an open problem): "How far can the 2-frame classical methods be pushed?" [E2: Sun 2010 Conclusions]
- Bad (constructed, decorative and never answered): "But what does this mean for the future of motion generation?"

Not a problem when: you write no question at all. A paper without questions is normal. A question that the text does not answer is the error.

## 11. Sentences with mathematics

Rule: an equation is part of a sentence. Lead into it with words and punctuate it. Define each new symbol before it or in a "where" clause right after it. Follow it with a sentence that says what it means.

Why: the reader must be able to read past a formula and keep the argument. Knuth: "your sentences should flow smoothly when all but the simplest formulas are replaced by 'blah' or some other grunting noise." [Knuth 1989]

Rules, verbatim from Knuth: "Symbols in different formulas must be separated by words." "Don't start a sentence with a symbol." "All variables must be defined, at least informally, when they are first introduced." "never say 'We have that x = y,' say 'We have x = y.'" [Knuth 1989] Black: "Treat equations as you would sentences", and do not "overload" a variable. [Black 2024] "After each key equation, one sentence on what it means or why it works." [Best-Paper skill]

- Good (lead-in with definition): "Let x ∈ X denote data (e.g., human motion) drawn from a data distribution p(x|c) where c is some conditional information (e.g., past motion)." [E2: Yuan 2020 §3]
- Good (lead-in that names the quantity): "We call this disassociation measure the normalized cut (Ncut):" [E3: Shi 2000 §2]
- Good (read-out after the equation): "The term in braces is the same as the flow energy from Eq. (1), while the last term is new." [E2: Sun 2010 §5]
- Good (a number that makes the formulation concrete): "Our policy is queried at 30Hz while the simulation is running at 450Hz, which gives the PD-controllers 15 iterations to try to reach the target positions." [E2: Yuan 2019 §3]
- Bad (constructed): "The loss can be written as follows: L = L_rec + λL_KL. L_rec is the reconstruction error and L_KL is the KL term. λ is set to 0.01."
- After (constructed): "The loss is L = L_rec + λL_KL, where L_rec is the reconstruction error, L_KL is the KL term and the weight λ is 0.01."

When a symbol returns after a long gap, name it in words once more ("the weight λ"). [Widom 2006]

## 12. Revising one sentence

Revise in this order.

1. Find the action. If it hides in a noun ("an improvement in", "the introduction of"), make it the verb. [Williams & Bizup 2015]
2. Find the actor and make it the subject. If the actor is irrelevant, a passive with the topic as subject is fine. [Williams & Bizup 2015]
3. Bring subject and verb together within the first 12 to 15 words. [Gopen & Swan 1990] [sciwrite]
4. Put the old information first and the news last. Decide what is old by reading the previous sentence. [Gopen & Swan 1990]
5. Name the relation between clauses (because, so, by, while, although). Remove a ", -ing" tail that hides it.
6. Cut what the reader already knows or does not need: a restatement, "note that", an intensifier. "Is every word doing new work?" [Zinsser 2006]
7. Check that the claim has the same strength as before the edit, and that every number, condition and qualifier survived. [Best-Paper skill]
8. Read the sentence with its neighbours: its length against theirs, its opener against the previous opener.

Worked example (constructed):
- Before: "An improvement in the temporal consistency of the predicted meshes is achieved through the introduction of a velocity-based smoothness term, as can be seen in Table 3."
- Steps 1 and 2: the actions are "improve" and "introduce". The actor is the added term.
- Steps 3 to 6: "Adding a velocity-based smoothness term makes the predicted meshes more consistent over time (Table 3)."
- Step 4 depends on the context. If the previous sentence was about temporal consistency, consistency is the old information and the term is the news: "The predicted meshes become more consistent over time when we add a velocity-based smoothness term (Table 3)."

## 13. How the internal register differs

The internal register (reports and chat answers for the owner) is in `internal.md`. At the sentence level it differs from public text as follows:
- A cap of 25 words per sentence, 20 for instruction steps, with a mean of about 15. Never drop a qualifier to meet the cap: split the sentence.
- No semicolons and no dashes as clause glue. A colon introduces only a list, a value, an example or quoted text.
- No ", -ing" tails at all. Start a new sentence with a subject and a verb.
- Passive only when the actor is unknown or irrelevant. "I" for what Claude did, "you" for the owner.
- No rhetorical questions, no short sentences for effect, no "not X but Y" staging.
- No contractions. Plain connectives that name the relation (but, so, because, then). No additive openers.
- Parallel form is required for parallel items, and lists hold only three or more parallel items or steps.
