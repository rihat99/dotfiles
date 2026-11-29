# Exemplars: Laptev-group papers

Load this file when drafting or revising a paper in the owner's subfield, or when the owner asks for "the Laptev style". Load it also when another file points here for a model of one function (an opening, a gap, a result, a limitation). It assumes SKILL.md is loaded. How to choose and hold a voice is in voices.md. Section-by-section paper advice is in paper.md. Other authors' excerpts, grouped by function, are in exemplars-papers.md.

## The points that matter most

1. Group (a) papers show Laptev's own hand and weigh most. Groups (b) and (c) show what survives his editing: story order, claim with evidence, fair credit, open scope, short endings. Word choice and grammar follow the student. [E1 corpus]
2. The problem arrives by sentence 2 or 3. The gap is a mismatch between what current methods or datasets assume and what real data is like, never "no one has done X". [E1 corpus]
3. Every claim carries its evidence or its price in the same sentence. Numbers do the boasting. Evaluation words stay modest ("promising", "competitive"). [E1 corpus]
4. Contributions are counted in prose. None of the 12 introductions uses a bullet list. [E1 corpus]
5. Purpose comes first ("To X, we Y"), and each section opens by saying what it does. [E1 corpus]
6. A result paragraph runs observation, explanation, consequence. Failures and broken expectations are reported in plain words. [E1 corpus]
7. Own work gets plain verbs (address, study, use, evaluate, investigate). "novel" occurs 0 times in groups (a) and (b). In his own papers "however" sits after the subject (15 of 17 uses). [E1 corpus]
8. The excerpts below are models of form. Never reuse 8 or more consecutive words from an excerpt. Never copy content.

## Contents

1. The papers and the rule of use
2. The style in 20 observations
3. The style as a recipe of measurable settings
4. Excerpt bank by function (4.1 openings to 4.15 titles)
5. Outlines of four introductions
6. Outlines of four abstracts
7. Bad and good pairs
8. Habits not to copy

## 1. The papers and the rule of use

Twelve papers published before 2023, all co-authored by Ivan Laptev. Group (a): Laptev is first author. Group (b): Laptev is last author and edited a student's draft. Group (c): Laptev is a co-author and the last author is Josef Sivic, Cordelia Schmid or Andrew Zisserman. Author order was checked on page 1 of each PDF. [E1 corpus]

| Tag | Group | Authors | Title | Venue, year |
|---|---|---|---|---|
| Laptev 2005 | a | Ivan Laptev | On Space-Time Interest Points | IJCV 64(2/3), 2005 |
| Laptev 2007 | a | Ivan Laptev, Patrick Pérez | Retrieving actions in movies | ICCV 2007 |
| Laptev 2008 | a | Ivan Laptev, Marcin Marszałek, Cordelia Schmid, Benjamin Rozenfeld | Learning realistic human actions from movies | CVPR 2008 |
| Laptev 2009 | a | Ivan Laptev | Improving object detection with boosted histograms | Image and Vision Computing 27, 2009 |
| Kantorov 2014 | b | Vadim Kantorov, Ivan Laptev | Efficient feature extraction, encoding and classification for action recognition | CVPR 2014 |
| Vu 2015 | b | Tuan-Hung Vu, Anton Osokin, Ivan Laptev | Context-aware CNNs for person head detection | ICCV 2015 (arXiv 1511.07917v1) |
| Kukleva 2020 | b | Anna Kukleva, Makarand Tapaswi, Ivan Laptev | Learning Interactions and Relationships between Movie Characters | CVPR 2020 (arXiv 2003.13158v1) |
| Chen 2021 | b | Shizhe Chen, Pierre-Louis Guhur, Cordelia Schmid, Ivan Laptev | History Aware Multimodal Transformer for Vision-and-Language Navigation | NeurIPS 2021 (arXiv 2110.13309v1) |
| Oquab 2014 | c (Sivic) | Maxime Oquab, Léon Bottou, Ivan Laptev, Josef Sivic | Learning and Transferring Mid-Level Image Representations using Convolutional Neural Networks | CVPR 2014 |
| Varol 2017 | c (Schmid) | Gül Varol, Javier Romero, Xavier Martin, Naureen Mahmood, Michael J. Black, Ivan Laptev, Cordelia Schmid | Learning from Synthetic Humans | CVPR 2017 (arXiv 1701.01370v3) |
| Hasson 2019 | c (Schmid) | Yana Hasson, Gül Varol, Dimitrios Tzionas, Igor Kalevatykh, Michael J. Black, Ivan Laptev, Cordelia Schmid | Learning joint reconstruction of hands and manipulated objects | CVPR 2019 (arXiv 1904.05767v1) |
| Miech 2020 | c (Zisserman) | Antoine Miech, Jean-Baptiste Alayrac, Lucas Smaira, Ivan Laptev, Josef Sivic, Andrew Zisserman | End-to-End Learning of Visual Representations from Uncurated Instructional Videos | CVPR 2020 (arXiv 1912.06430v4) |

Rule of use:
- An excerpt is a model of form: the move, the order of information, the sentence shape. Take the form and fill it with the owner's own content.
- Never reuse 8 or more consecutive words from an excerpt in new text. Never copy a claim, a number or an example.
- Excerpts are verbatim from the published text. "[...]" marks a cut. Citation brackets are kept as printed. Typos and non-native constructions in the originals are kept and, where they matter, noted. Do not copy them (section 8).
- "(a)" after a tag marks Laptev's own hand. Tags have the form `[E1: <first author> <year> <section>]`.

## 2. The style in 20 observations

Each observation lists the groups where it holds. Groups (a) and (b) weigh most.

1. The problem arrives by sentence 2 or 3. The first sentence is a concrete claim, often with a number or a vivid example. Groups a, b, c.
   - "Human actions are frequent and essential events within the content of feature films, documentaries, commercials, personal videos, and so forth. “Did Frodo throw the ring into the volcano?” “Did Trinity kiss Neo?”" [E1: Laptev 2007 §1] (a)
   - "Common images and videos primarily focus on people. Indeed, about 35% of pixels in movies and YouTube videos as well as about 25% of pixels in photographs belong to people [19]." [E1: Vu 2015 §1]
2. The gap is a mismatch between what current methods assume and what real data is like. The turn is often "This stands in sharp contrast with" or "This stands in a sharp contrast with". Groups a, b.
   - "Existing datasets for human action recognition (e.g. [15], see figure 8) provide samples for only a few action classes recorded in controlled and simplified settings. This stands in sharp contrast with the demands of real applications focused on natural video [...]" [E1: Laptev 2008 §1] (a)
   - "This stands in a sharp contrast with the needs of large-scale video indexing and retrieval in modern video archives." [E1: Kantorov 2014 §1]
3. Every claim travels with its evidence or its price, in the same sentence. Groups a, b, c.
   - "Our method improves the speed of video feature extraction, feature encoding and action classification by two orders of magnitude at the cost of minor reduction in recognition accuracy." [E1: Kantorov 2014 abstract]
   - "The method is shown to improve state-of-the-art results on the standard KTH action dataset by achieving 91.8% accuracy." [E1: Laptev 2008 abstract] (a)
4. Contributions are counted in prose, not bulleted. No introduction of the 12 uses a bullet list. Later papers add a run-in "Contributions." head (2014 on) or inline "(1) ... (2) ... (3)". Groups a, b, c.
   - "Our first contribution is to address this limitation and to investigate the use of movie scripts for automatic annotation of human actions in videos." [E1: Laptev 2008 abstract] (a)
   - "Keyframe Priming is shown to significantly improve action detection and constitutes the second contribution of the paper." [E1: Laptev 2007 §1] (a) ("significantly improve" with no number is a habit not to copy, section 8.)
5. Purpose-first sentences, "To X, we Y": 1.7 to 3.5 per 1000 words in group (a). The reader learns why before what. Groups a, b, c.
   - "To avoid the difficulty of manual annotation, we make use of movie scripts (or simply “scripts”)." [E1: Laptev 2008 §2] (a)
   - "To overcome the frequently limited number of positive training samples, we found it particularly useful to artificially enlarge the positive training set as follows." [E1: Laptev 2009 §4] (a)
6. Plain verbs for own work. "we propose" occurs 2 times in the four (a) papers, and "novel" 0 times in all (a) and (b) papers. His verbs: address, introduce, present, investigate, study, use, evaluate, show, demonstrate, illustrate, follow.
   - "We address recognition and localization of human actions in realistic scenarios." [E1: Laptev 2007 abstract] (a)
   - "We follow this approach and note its conceptual similarity to other methods [...]" [E1: Laptev 2009 §1] (a)
7. Evaluation words are modest and numbers do the boasting: "promising results", "competitive", "encouraging", "seven out of eight". Groups a, b, c.
   - "We finally apply the method to learning and classifying challenging action classes in movies and show promising results." [E1: Laptev 2008 abstract] (a)
   - "Using a single set of parameters we demonstrate our approach to outperform all methods reported in the competition [7] for seven out of eight detection tasks and four object classes." [E1: Laptev 2009 §1] (a)
8. Each section opens by saying what it does. Long sections get a mini-roadmap. Groups a, b, c.
   - "This section describes an automatic procedure for collecting annotated video data for human actions from movies." [E1: Laptev 2008 §2] (a)
   - "In the following we first evaluate the performance of the different spatio-temporal grids in section 4.1. We then compare our approach to the state-of-the-art in section 4.2 and evaluate the influence of noisy, i.e., incorrect, labels in section 4.3." [E1: Laptev 2008 §4] (a)
9. Experiments are framed as questions. His own papers use indirect questions. Later group papers use literal questions as run-in heads.
   - "In this section we evaluate if spatio-temporal grids improve the classification accuracy and which grids perform best in our context." [E1: Laptev 2008 §4.1] (a)
   - "How important is the history encoding for VLN?" [E1: Chen 2021 §4.2]
10. A result paragraph runs observation, explanation, consequence. Groups a, b, c.
    - "Interestingly, HoGs perform better than HoFs for all real-world actions except for answering the phone. The inverse holds for KTH actions. This shows that the context and the image content play a large role in realistic settings, while simple actions can be very well characterized by their motion only." [E1: Laptev 2008 §4.1] (a)
    - "In Fig. 12 we also observe the very stable performance and complexity of detectors trained on 10% randomly selected regions only. This implies the opportunity to speed up the training procedure without penalizing the performance and the complexity of the detection." [E1: Laptev 2009 §5.2] (a)
11. Negative results and failed expectations are reported in plain words. Group a.
    - "First, the extension of OF5 classifier by shape information in OFGrad9 classifier did not improve classification performance in both tests despite our initial expectations." [E1: Laptev 2007 §4.2] (a)
    - "Notably, we find Harris-Affine regions to perform no better than random regions in our framework tested on three different object classes." [E1: Laptev 2009 §1] (a)
12. Limitations are stated where they apply, each with a cause and a possible fix. Groups a, c.
    - "Note that our representation is currently not invariant with respect to planar image rotations. Such invariance could be added by considering steerable derivatives or rotationally invariant operators in space." [E1: Laptev 2005 note 4] (a)
    - "Our method may also fail to recognize spatially co-occurring objects (e.g., person on a chair) since patches with multiple objects are currently excluded from training. This issue could be addressed by changing the training objective to allow multiple labels per sample." [E1: Oquab 2014 §4]
13. Prior work gets fair credit: the closest work named, the similarity admitted, the difference stated in one precise clause. Groups a, b, c.
    - "While being conceptually similar to [15] our method provides a number of extensions that significantly improve the results of object detection." [E1: Laptev 2009 §7] (a) ("significantly improve" with no number is a habit not to copy, section 8.)
    - "This previous work, however, designs action-specific descriptors and, hence, its speed scales linearly with the number of action classes. In contrast, we design a generic action representation [...]" [E1: Kantorov 2014 §2]
14. Scope is restricted openly, with the reason. Groups a, b.
    - "To somewhat restrict the problem, however, we will focus on the “atomic” actions or events with a reasonably well-defined structure in time." [E1: Laptev 2007 §1] (a)
    - "As our objectives are quite challenging, we make one simplifying assumption - we use trimmed (temporally localized) clips in which the interactions are known to occur." [E1: Kukleva 2020 §1]
15. In Laptev's own hand "however" goes after the subject: 15 inside versus 2 sentence-initial in group (a). Group (b) as a whole runs the other way, 5 inside versus 13 initial, although Kantorov and Vu keep his habit (4 versus 1). Group (c) also runs the other way, 5 versus 19. Group a.
    - "Automatic annotation of human actions from scripts, however, is associated with several problems." [E1: Laptev 2008 §2] (a)
    - "Motion estimation at dense grid, however, is a time-consuming process that limits the speed of feature extraction." [E1: Kantorov 2014 §1]
16. Few additive connectives. Logical ones sit inside the clause. moreover + furthermore + additionally: about 0.6 per 1000 words. "to this end": once in 50.8k words. Group a.
    - "The most “active” parts of the classifier are, hence, associated with the regions of hand motion as illustrated in Figure 4(b,bottom)." [E1: Laptev 2007 §4.1] (a)
    - "We can, therefore, predict a very good performance for the proposed automatic training scenario, where the observed amount of wrong labels is around 40%." [E1: Laptev 2008 §4.3] (a)
17. Figures are evidence, and captions tell the reader what to notice. "illustrate" occurs 1.7 to 4.4 times per 1000 words in group (a). Groups a, c.
    - "Note the high within-class variability of actions in terms of object appearance (top) and human motion (bottom). Note also the similarity of both action classes in the gross motion and the posture of people." [E1: Laptev 2007 Fig. 1] (a)
    - "Note that the model generating the predictions for the above images, which we captured with an ordinary camera, was trained only on images from our synthetic dataset, ObMan." [E1: Hasson 2019 Fig. 1]
18. Abstract arguments use concrete examples from the domain. Groups a, b, c.
    - "For example, consider a scene with a person entering a room, applauding hand gestures, a car crash or a water splash; see also the illustrations in Fig. 1." [E1: Laptev 2005 §1] (a)
    - "For instance, “bring the spoon to me” requires the agent to remember its start location after navigating to the “spoon”, while early memories are prone to fade in the recurrent state." [E1: Chen 2021 §1]
19. Conclusions are short and flat: 3 to 6 sentences of past-tense recap, then concrete future work tied to a named weakness, or no future work at all. Groups a, b.
    - "We presented a method for object detection that combines AdaBoost learning with local histogram features." [E1: Laptev 2009 §7] (a) (this conclusion has no future-work sentence)
    - "Moreover, as the current scheme of event detection is not invariant under Galilean transformations, future work should investigate the possibilities of including such invariance and making the approach independent of the relative camera motion (Laptev and Lindeberg, 2002)." [E1: Laptev 2005 §6] (a)
20. Medium sentences with moderate spread and plain vocabulary: median 19 to 23 words (his own 21.2), standard deviation about 10, only 5 to 9% of sentences under 10 words. A turn gets its own short sentence. All groups.
    - "Training with automatically retrieved samples avoids the high cost of manual data annotation. Yet, this goes in hand with the problem of wrong labels in the training set." [E1: Laptev 2008 §4.3] (a) ("goes in hand with" is non-native. Keep the shape, not the idiom.)

### What is stable across groups and what follows the student

Stable in all three groups: a fast route to the problem, the gap as a limitation of data or assumptions, and contributions in prose with ordinals. Purpose-first sentences, section openings that state their purpose and credit with a precise difference are also stable. So are modest vocabulary ("novel" at most 3 times in any paper), short conclusions with one or two concrete future-work items, and a median sentence length of 18 to 23 words. [E1 corpus]

Stable in (a) and (b), weaker in (c), so probably his editing preference [interpretation]: no "novel" (a and b 0, c 4), and an abstract that opens with "We address ..." or with a status-quo sentence followed by "While X, Y prevents Z". "however" inside the clause is his own hand and does not carry over to all students: inside to initial is 15:2 in (a), 5:13 in (b) as a whole (4:1 in Kantorov and Vu), and 5:19 in (c). [E1 corpus]

His own papers differ from the rest. Their sentences are longer and more varied (mean 23.6 versus about 20.5 words, std 12.4 versus about 9.7), with fewer under 10 words (4.6% versus about 9.5%). They use more passive (26% versus about 21%) and fewer "we" and "our" (16.3 versus about 20.8, and 3.7 versus about 8.6 per 1000 words). The thing studied is the grammatical subject more often. Contributions are woven into the narrative rather than set in a "Contributions." paragraph. Research questions are indirect. [E1 corpus]

The student's voice shows through in (b) and (c). Kukleva CVPR20 has personal stance and literal questions ("We are fascinated", "we believe" 4 times, sentence-initial "However" 9 times). Chen NeurIPS21 has "we propose" 11 times and non-native grammar. Hasson CVPR19 has "We find that" 9 times and "We" opening 27% of sentences. Miech CVPR20 has an epigraph, "leverage" 5 times and ablation heads as one-line findings. What survives his editing is structure, not micro-style. [E1 corpus] [interpretation]

## 3. The style as a recipe of measurable settings

Scope: body text from Introduction to References, citations removed, about 50.8k words in 12 papers. Passive voice and pattern counts are regex estimates. Laptev IJCV05 is inflated by display equations. Its median is more reliable than its mean. [E1 corpus]

| Setting | (a) first author | (b) last author | (c) Sivic/Schmid/Zisserman last | All 12 |
|---|---|---|---|---|
| Median sentence length (words) | 21.2 [19–23] | 18.8 [18–20] | 19.5 [18–21] | 19.8 |
| Mean sentence length | 23.6 [20.4–29.7] | 20.6 [19.7–21.6] | 20.5 [18.8–22.0] | 21.6 |
| Std of sentence length | 12.4 [9.0–20.0] | 9.8 [8.7–10.7] | 9.6 [8.4–10.7] | 10.6 |
| Sentences under 10 words | 4.6% [1.3–7.6] | 9.4% [6.3–15.3] | 9.5% [6.2–12.3] | 7.8% |
| Sentences over 35 words | 10.0% [2.9–21.3] | 7.5% [6.8–8.2] | 6.6% [2.7–10.8] | 8.0% |
| Sentences with a passive | 26.3% [16.3–33.8] | 21.2% [15.3–23.6] | 20.7% [15.7–26.0] | 22.7% |
| "we" per 1000 words | 16.3 | 19.8 | 21.7 | 19.3 |
| "our" per 1000 words | 3.7 | 8.2 | 9.0 | 7.0 |
| "however" per 1000 words | 1.2 [0.6–2.3] | 1.0 [0.6–2.0] | 1.5 [1.0–1.8] | 1.2 |
| "however" initial / inside the sentence | 2 / 15 | 13 / 5 (Kantorov and Vu: 1 / 4) | 19 / 5 | 34 / 25 |
| moreover + furthermore + additionally per 1000 | 0.7 | 0.4 | 0.7 | 0.6 |
| Purpose-first "To X, we" per 1000 | 1.7–3.5 | 0.4–2.2 | 1.0–2.1 | 0.4–3.5 |
| Semicolons per 1000 | 1.6 | 1.7 | 0.2 | 1.2 |
| Colons per 1000 | 1.3 | 2.6 | 1.7 | 1.9 |
| Parentheses per 1000 (math included) | 13.6 | 15.9 | 13.9 | 14.5 |
| "e.g." per 1000 | 0.6 | 1.2 | 0.6 | 0.8 |

Further settings, with their scope:
- Dashes (em dash or spaced en dash): 0 per 1000 words in 9 of 12 papers; Laptev CVPR08 1.4, Kukleva CVPR20 0.7, Vu ICCV15 0.2. [E1 corpus]
- Sentence openers: in group (a) the most frequent are "The", "In", "To", "We". "We" opens 5 of 155 sentences (IJCV05) to 25 of 172 (IVC09). In Hasson CVPR19 it opens 70 of 261. [E1 corpus]
- Verbs after "we" in group (a), summed over each paper's ten most frequent (so lower bounds): use 34, consider 8, investigate 8, evaluate 7, compare 7, follow 6, introduce 5, study 4, present 4, observe 4, show 3, propose 2, illustrate 2. In (b), Chen NeurIPS21 alone has "propose" 11 times. [E1 corpus]
- "we propose": 2 in group (a) (all in IJCV05), 14 in (b) (11 in Chen NeurIPS21), 5 in (c). "novel": 0 in (a) and (b); 4 in (c) (Hasson CVPR19 3, Miech CVPR20 1). [E1 corpus]
- "state of the art" in any spelling: 0 to 8 per paper; "promising": 0 to 2 per paper. [E1 corpus]
- "illustrate" (figures as evidence): 1.7 to 4.4 per 1000 words in (a); 0 to 1.8 elsewhere. [E1 corpus]
- Sentence-opening "Note that": up to 7 per paper (Laptev CVPR08). Useful as a pointer once or twice, a tic at seven (section 8). [E1 corpus]
- Connectives per 1000 words, group (a) ranges: however 0.6–2.3; hence 0.5–1.7; while 0.2–2.3; also 0.9–1.7; in particular 0–1.2; note that 0–1.7; notably 0–1.0; moreover 0–1.3; furthermore 0–1.0; additionally 0 in all four. "to this end" once in all 12 papers. [E1 corpus]
- Over 29 discourse markers together: about 6.0 per 1000 words. Trailing ", -ing" clauses: about 1.9% of sentences. Hedges from a fixed list: about 3.1 per 1000 words. Questions: about 0.3 per 1000 words. [E1 corpus]
- Typical LLM vocabulary: delve, pivotal, showcase, underscore, landscape, realm, seamless, harness, paradigm, tapestry, meticulous, holistic, nuanced and similar words occur 0 times. The non-zero ones are rare and mostly technical ("robust" to label noise). The core list runs at about 0.45 per 1000 words. [E1 corpus]
- Contribution format: prose with ordinals in all 12; a run-in "Contributions." paragraph in Kantorov CVPR14, Kukleva CVPR20, Miech CVPR20; inline "(1) ... (3)" in Chen NeurIPS21; 0 bullet lists. [E1 corpus]
- Conclusions: 3 to 6 sentences. Laptev IVC09 and Kantorov CVPR14 have no future-work sentence. Caption length varies widely (mean 21 to 119 words per paper). [E1 corpus]

## 4. Excerpt bank by function

Each line: the excerpt, what it does, the tag. "(a)" marks Laptev's own hand.

### 4.1 Opening sentences

- "Analyzing and interpreting video is a growing topic in computer vision and its applications." Field-level claim in one line. The next sentence already names the data and its uses. [E1: Laptev 2005 §1] (a)
- "Human actions are frequent and essential events within the content of feature films, documentaries, commercials, personal videos, and so forth. “Did Frodo throw the ring into the volcano?” “Did Trinity kiss Neo?”" A claim, then two concrete questions as the hook. [E1: Laptev 2007 §1] (a)
- "In the last decade the field of visual recognition had an outstanding evolution from classifying instances of toy objects towards recognizing the classes of objects and scenes in natural images. Much of this progress has been sparked by the creation of realistic image datasets as well as by the new, robust methods for image description and classification." A historical analogy that already holds the paper's two contributions, data and method. [E1: Laptev 2008 §1] (a)
- "Among the vast variety of existing approaches to object recognition there is a remarkable success of methods using histogram-based image descriptors. An influential work by Swain and Ballard [26] proposed color histograms as a simple and efficient image descriptor for object recognition." Opens with the history of the idea. Named authors are the subjects and each sentence advances the timeline. [E1: Laptev 2009 §1] (a)
- "The amount of video has increased dramatically over recent years and continues to grow. Striking indications of this development include 6000 years of video uploaded to YouTube yearly and millions of surveillance cameras installed only in the UK." Numbers as the hook, right after the claim. [E1: Kantorov 2014 §1]
- "Common images and videos primarily focus on people. Indeed, about 35% of pixels in movies and YouTube videos as well as about 25% of pixels in photographs belong to people [19]." A short claim, then the number that proves it. [E1: Vu 2015 §1]
- "A salient aspect of being human is our ability to interact with other people and develop various relationships over the period of our lives." A wide human opening that reaches the data source within three sentences. [E1: Kukleva 2020 §1]
- "Vision-and-language navigation (VLN) has recently received growing attention [1–5]. VLN requires an agent to understand natural language instructions, perceive the visual world, and perform navigation actions to arrive at a target location." Field first, then a definition by what the agent must do. [E1: Chen 2021 §1]
- "Convolutional Neural Networks provide significant gains to problems with large amounts of training data." The first step of a three-sentence route to the gap (data-rich tasks, then data-poor ones). [E1: Varol 2017 §1]
- "Accurate estimation of human hands, as well as their interactions with the physical world, is vital to better understand human actions and interactions." Importance stated once, then applications. [E1: Hasson 2019 §1]

### 4.2 Problem statement

- "Image structures in video are not restricted to constant velocity and/or constant appearance over time. On the contrary, many interesting events in video are characterized by strong variations in the data along both the spatial and the temporal dimensions." The problem as a property of the world set against what current tools assume. [E1: Laptev 2005 §1] (a)
- "To delimit the problem, previous work used a number of simplifying assumptions for example (a) restricted camera motion; (b) specific scene context, e.g. in field sports or surveillance scenes; (c) reliable spatial segmentation; and (d) restricted variation of view points." Names the assumptions of prior work as an inline list. [E1: Laptev 2007 §1] (a)
- "The invariance and the descriptive power of histograms, however, crucially depend on (i) the type of local image measurements and (ii) the image regions used to accumulate histograms." Two numbered design questions that organise the paper. [E1: Laptev 2009 §1] (a)
- "Besides the question what to measure, the question where to measure obviously has a large impact on recognition performance." A memorable pair that hands over to the question the paper answers. [E1: Laptev 2009 §1] (a)
- "Learning CNNs, however, amounts to estimating millions of parameters and requires a very large number of annotated image samples. This property currently prevents application of CNNs to problems with limited training data." Cost, then its consequence. [E1: Oquab 2014 abstract]
- "As much as this result is promising and exciting, it is also worrysome. Will we need to collect millions of annotated images for each new visual recognition task in the future?" A concession, then a question that states the problem ("worrysome" is a typo in the original). [E1: Oquab 2014 §1]
- "People might talk about something before actually demonstrating it, but they might also omit to talk about something that is happening because it is clear enough visually." The difficulty described as concrete behaviour in the data. [E1: Miech 2020 §1]
- "For example, state-of-the-art object detectors [13] reach only 65% Average Precision for the person class on the Pascal VOC benchmark." A number shows that the problem is still open. [E1: Vu 2015 §1]
- "Yet, reconstructing hands and objects during manipulation is a more challenging task due to significant occlusions of both the hand and object." A "Yet" turn with its cause. [E1: Hasson 2019 abstract]

### 4.3 Gap

- "Notably, action recognition has not yet been addressed in unrestricted scenarios such as in feature films." The gap in one short sentence, after the list of prior assumptions. [E1: Laptev 2007 §1] (a)
- "It remains, however, an open question whether and how these results generalize to the recognition of realistic human actions, e.g., in feature films or personal videos." The gap as an open question, with "however" after the verb. [E1: Laptev 2008 §1] (a)
- "This challenging but important subject has mostly been ignored in the past due to several problems one of which is the lack of realistic and annotated video datasets." The gap with its cause. The cause becomes contribution 1 in the next sentence. [E1: Laptev 2008 abstract] (a)
- "None of these two alternatives, however, guarantees an optimal choice of histogram regions for subsequent recognition." Both existing options judged in one clause. [E1: Laptev 2009 §1] (a)
- "Although very effective for many tasks, both of these techniques have limitations. Optic flow approaches mostly capture first-order motion and may fail when the motion has sudden changes." Credit first, then the limitation with its failure condition. [E1: Laptev 2005 §1] (a)
- "While the recognition accuracy has been continuously improved, current methods remain limited to relatively small datasets due to the low speed of video processing, often ranging in the order of 1-2 frames per second." Progress conceded, the limit stated with a number. [E1: Kantorov 2014 §1]
- "Most of existing methods, however, treat objects independently and model appearance inside object bounding boxes only." The shared assumption of the field, then (next sentence) what it ignores. [E1: Vu 2015 §1]
- "Interactions and relationships have been addressed separately in literature." Two topics studied apart. The paper joins them. [E1: Kukleva 2020 §1]
- "Given the “data-hungry” nature of CNNs and the difficulty of collecting large-scale image datasets, the applicability of CNNs to tasks with limited amount of training data appears as an important open problem." Two facts combined into a named open problem. [E1: Oquab 2014 §1]
- "Although synthetic data has been used for many years, realism has been limited." A one-line gap that concedes the history. [E1: Varol 2017 §1]
- "Most of this work, however, targets sparse keypoint estimation which is not sufficient for reasoning about hand-object contact." Ends a short history with what the history cannot do. [E1: Hasson 2019 §1]

### 4.4 Key idea

- "We build upon the intuition that such events in video can be treated similarly to the objects in images (see [21] for the related discussion in psychology). By taking this approach, we can benefit from the recent progress achieved in object class detection and recognition" The idea as an analogy to a solved problem, with its payoff in the next sentence. [E1: Laptev 2007 §3.1] (a)
- "More generally, points with non-constant motion correspond to accelerating local image structures that may correspond to accelerating objects in the world. Hence, such points can be expected to contain information about the forces acting in the physical environment and changing its structure." A physical argument for why the chosen feature carries information. [E1: Laptev 2005 §1] (a)
- "The CNN architecture of [24] contains more than 60 million parameters. Directly learning so many parameters from only a few thousand training images is problematic. The key idea of this work is that the internal layers of the CNN can act as a generic extractor of mid-level image representation, which can be pre-trained on one dataset (the source task, here ImageNet) and then re-used on other target tasks" Fact, problem, key idea, in three sentences. [E1: Oquab 2014 §3]
- "While presenting challenges, manipulations may also simplify the problem since the physics of contact restricts the space of valid hand-object configurations. For example, during manipulation, the hand and object should be in contact but not interpenetrate." The difficulty turned into the source of the solution. [E1: Hasson 2019 abstract]
- "Interactions impose constraints on relative configurations of hands and objects. For example, stable object grasps require contacts between hand and object surfaces, while solid objects prohibit penetration." The same idea in the introduction, as a plain fact plus an example. [E1: Hasson 2019 §1]
- "As the history plays an important role in environment understanding and instruction grounding, we propose to explicitly encode the history as a sequence of previous actions and observations instead of using recurrent states." The reason first, then the design and the alternative it replaces. [E1: Chen 2021 §1]
- "We note that interactions are informed by a mixture of visual and dialog cues, and present a multimodal architecture to extract meaningful information from them." An observation about the data that motivates the architecture. [E1: Kukleva 2020 abstract]

### 4.5 Contribution statements

- "The main contribution of this paper is to undertake such a step and to address action class recognition and localization in movies with realistic variations of actions due to the changes of subjects, scenes, viewing angles, scales and other factors." The main contribution named as a step the previous paragraph asked for. [E1: Laptev 2007 §1] (a)
- "Keyframe Priming is shown to significantly improve action detection and constitutes the second contribution of the paper." The contribution is counted inside the narrative. [E1: Laptev 2007 §1] (a) ("significantly improve" with no number is a habit not to copy, section 8.)
- "Our first contribution is to address this limitation and to investigate the use of movie scripts for automatic annotation of human actions in videos." The contribution is tied to the limitation just stated. [E1: Laptev 2008 abstract] (a)
- "As a part of our contribution to object learning, we adapt the boosting framework to vector-valued histogram features and design a weak learner based on Weighted Fischer Linear Discriminant (WFLD)." Places the technical part inside the broader contribution ("Fischer" is a typo for Fisher). [E1: Laptev 2009 §1] (a)
- "As one contribution of this paper, we show that the use of sparse MPEG flow instead of the dense OF improves the speed of feature extraction by two orders of magnitude and implies only minor reduction in classification performance." Contribution with its gain and its cost. [E1: Kantorov 2014 §1]
- "First, we design and thoroughly evaluate an efficient motion descriptor based on the video compression which is 100x faster to compute at a minor degradation of recognition performance compared to the state-of-the-art [35]." First item of a run-in "Contributions." paragraph. The cost is stated in the item. [E1: Kantorov 2014 §2]
- "Here, we demonstrate that our dataset, while being synthetic, reaches the level of realism necessary to support training for multiple complex tasks. This opens up opportunities for training deep networks using graphics techniques available now." The claim, then its significance in one sentence. [E1: Varol 2017 §1]
- "In summary we make the following contributions. First, we design the first end-to-end learnable model for joint 3D reconstruction of hands and objects from RGB data." Ordinals in prose instead of bullets. [E1: Hasson 2019 §1]
- "We summarize our contributions as follows: (1) We introduce HAMT to efficiently model long-horizon history of observed panoramas and actions via hierarchical vision transformer; (2) [...]; (3) We validate our method and outperform state of the art in a diverse range of VLN tasks, while demonstrating larger gains for long-horizon navigation." Inline numbering in one sentence. The last item says where the gain is largest. [E1: Chen 2021 §1]

### 4.6 Method overview

- "To detect spatio-temporal interest points, we build on the idea of the Harris and Förstner interest point operators (Harris and Stephens, 1988; Förstner and Gülch, 1987) and describe the detection method in Section 2." Purpose, base method, pointer. [E1: Laptev 2005 §1] (a)
- "As events often have characteristic extents in both space and time [...], we investigate the behavior of interest points in spatio-temporal scale-space and adapt both the spatial and the temporal scales of the detected features in Section 3." A roadmap sentence that gives the reason for the section. [E1: Laptev 2005 §1] (a)
- "This section presents our approach for action classification. It builds on existing bag-of-features approaches for video description [3, 13, 15] and extends recent advances in static image classification to videos [2, 9, 12]." What the method builds on and what it extends, in two sentences. [E1: Laptev 2008 §3] (a)
- "Automatic annotation of human actions from scripts, however, is associated with several problems. Firstly, scripts usually come without time information and have to be aligned with the video. Secondly, actions described in scripts do not always correspond with the actions in movies. Finally, action retrieval has to cope with the substantial variability of action expressions in text." The problems are listed, then (next sentence) mapped to subsections. [E1: Laptev 2008 §2] (a)
- "In this work, similar to [15], we select the position and the shape of histogram features to minimize the training error for a given recognition task." Credit inside the method sentence. [E1: Laptev 2009 §1] (a)
- "In this paper we alleviate the expense of both of these steps by (i) re-using motion estimates available from video compression and (ii) constructing descriptors from very sparse motion measurements." The design answers a measured cost profile stated just before. [E1: Kantorov 2014 §3]
- "Our pipeline for generating synthetic data is illustrated in Figure 2. A human body with a random 3D pose, random shape and random texture is rendered from a random viewpoint for some random lighting and a random background image. Below we define what “random” means in all these cases." Figure first, one-sentence pipeline, then a promise of precision about a vague word. [E1: Varol 2017 §3.1]
- "In practice, a pair is composed of a short 3.2 seconds video clip (32 frames at 10 FPS) together with a small number of words (not exceeding 16) that correspond to what the person is saying in the video. For example, someone might be sanding wood while mentioning the action “sanding down” or the object “sander” as illustrated in Figure 2a." A concrete data example before the formalism. [E1: Miech 2020 §3]
- "Equipped with the differentiable shape-based hand model, we next design a network architecture [...]" Components introduced in order of dependency. [E1: Hasson 2019 §1]

### 4.7 Design justification

- "Treatment of generic video scenes imposes constraints on the choice of suitable methods for action interpretation. For example, we should not commit to the pre-defined locations and scales of actions in the scene, neither should we rely on static backgrounds nor on the presence of only one action at any time." Requirements before the method. [E1: Laptev 2007 §3] (a)
- "To overcome the frequently limited number of positive training samples, we found it particularly useful to artificially enlarge the positive training set as follows." A practical trick reported as a finding, purpose first. [E1: Laptev 2009 §4] (a)
- "The analysis in [35] indicates that most of the running time (61%) is spent on the computation of optical flow, while the second most expensive operation (36%) is aggregation of dense flow measurements into histogram descriptors" Measurement before design. [E1: Kantorov 2014 §3]
- "The choice of heads is motivated by frequent occlusions of other body parts. When visible, however, other body parts and the rest of the scene constrain locations of heads in the image." The choice, its reason, and the reason for the second model. [E1: Vu 2015 §1]
- "Since our history contains a sequence of all previous observations, its encoding is computationally expensive. To resolve complexity issues, we propose a hierarchical vision transformer as shown in Figure 2 [...]" Each component is introduced by the problem it solves. [E1: Chen 2021 §1]
- "Localizing the pair of interacting characters in video is a time-consuming process, instead, we train our model to learn from clip-level weak labels." A cost motivates the supervision choice (comma splice in the original). [E1: Kukleva 2020 abstract]
- "Hands and objects should not share the same physical space. To measure whether this rule is violated, we report the intersection volume between the object and the hand [...]" A metric defined by the rule it checks. [E1: Hasson 2019 §5.1]

### 4.8 Equation lead-in and read-out

These four are taken from the extracted paper text. Math symbols are left out.

- "Similar to the spatial domain, we consider a spatio-temporal second-moment matrix, which is a 3-by-3 matrix composed of first order spatial and temporal derivatives averaged using a Gaussian weighting function" Lead-in: names the object and its parts in words before the symbol appears. [E1: Laptev 2005 §2.2] (a)
- "Using a separate scale parameter for the temporal domain is essential, since the spatial and the temporal extents of events are in general independent." Read-out after an equation: why the formula has this form. [E1: Laptev 2005 §2.2] (a)
- "We use the multi-channel Gaussian kernel defined by:" Lead-in that names the object. The equation completes the sentence. [E1: Laptev 2008 §3.3] (a)
- "The u part captures the first-order differences, the v part captures the second-order differences." Read-out: what each term of the equation captures. [E1: Kantorov 2014 §4.2]

### 4.9 Experiment framing

- "In this section we study the relative performance of classification methods introduced in Section 3. To assess the difficulty of the problem we in particular analyze the classification of drinking actions among either random motion patterns or among similar actions of the class “smoking”." The purpose, then the test that measures difficulty. [E1: Laptev 2007 §4] (a)
- "To better understand the performance of different methods we first study their properties." Analysis before numbers. [E1: Laptev 2007 §4.1] (a)
- "Training with automatically retrieved samples avoids the high cost of manual data annotation. Yet, this goes in hand with the problem of wrong labels in the training set. In this section we evaluate the robustness of our action classification approach to labeling errors in the training set." Motivation in two sentences, then the purpose of the subsection. [E1: Laptev 2008 §4.3] (a)
- "Our method differs from the one proposed by Levi and Weiss [15] in three main respects: (i) we introduce WFLD weak learner for vector-valued features, (ii) we use position-dependent histogram features and (iii) we artificially enlarge the positive training set." The differences to the closest work, listed before they are tested. [E1: Laptev 2009 §4] (a)
- "We next investigate whether the boosted histogram detector can be improved by using Harris interest regions for training." An indirect question as the opening of an analysis. [E1: Laptev 2009 §5.2] (a)
- "Which loss is better for learning the joint embedding?" A literal question as a run-in head. [E1: Miech 2020 §4.3]
- "The more negatives, the better." A one-line finding as a run-in head. [E1: Miech 2020 §4.3]
- "We did several experiments to answer questions such as ‘How much data should we synthesize?’, ‘Is CMU MoCap enough?’, ‘What’s the effect having clothing variation?’." Design choices framed as quoted questions ("effect having" is a slip). [E1: Varol 2017 §5.6]
- "FSitting and Human3.6M are relatively simple datasets with limited background clutter, few subjects, single person per image, full body visible. In this section, we test the generalization of our model on more challenging images." The test sets are characterised before they are used. [E1: Varol 2017 §5.5]
- "Our output is structured, and a single metric does not fully capture performance. We therefore rely on multiple evaluation metrics." The reason for several metrics, in two sentences. [E1: Hasson 2019 §5.1]
- "With this setup, we can systematically study the effect of occlusions on ObMan, which would be impractical outside of a synthetic setup." Says why the data allows the study. [E1: Hasson 2019 §5.3]
- "This subset of downstream tasks has been chosen for their simplicity of evaluation and because they cover a wide range of tasks." Justifies the choice of evaluation subset. [E1: Miech 2020 §4.3]

### 4.10 Result statements

- "The experiment shows that the performance of our method degrades gracefully in the presence of labeling errors. Up to p = 0.2 the performance decreases insignificantly, i.e., by less than two percent. At p = 0.4 the performance decreases by around 10%. We can, therefore, predict a very good performance for the proposed automatic training scenario, where the observed amount of wrong labels is around 40%." Verdict, two thresholds with numbers, consequence for the setting. [E1: Laptev 2008 §4.3] (a)
- "The classification results are good for the manual training set and lower for the automatic one. However, for all classes except “HandShake” the automatic training obtains results significantly above chance level." A mixed result stated as mixed, with the exception named. [E1: Laptev 2008 §4.4] (a)
- "This suggests that the main difficulty with our automatic approach is the low number of correctly labeled examples and not the percentage of wrong labels." Diagnosis of the result, hedged by "suggests". [E1: Laptev 2008 §4.4] (a)
- "This could be due to the fact that those actions are usually pictured either in a wide setting (where a scene-aligned grid should work) or as a closeup (where a uniform grid should perform well)." A hedged explanation with the two cases spelled out. [E1: Laptev 2008 §4.1] (a)
- "The combination of shape and motion information, hence, indeed appears to be crucial for action recognition." The thing studied is the subject. "hence" sits inside. [E1: Laptev 2007 §6] (a)
- "Interestingly, the learned keyframe classifier appears to be complementary to the space-time classifier by the location of selected features both in space and time. We use this property to combine classifiers in Section 5." Reads the learned model, then states the design consequence. [E1: Laptev 2007 §4.1] (a)
- "This indicates that image features selected by the popular Harris function may not always be the best choice in a recognition system." The implication of a surprising finding, carefully scoped. [E1: Laptev 2009 §5.2] (a)
- "The success of our method is due to the low ambiguity and simplicity of the matching scheme originating from the distinct and stable nature of the spatio-temporal features." Says why the method works, not only that it works. [E1: Laptev 2005 §5.3] (a)
- "When comparing the speed of feature extraction for both methods measured on videos with 640 × 480 pixels spatial resolution, our method achieves 168fps which is about 7 times faster than real-time and 140 times faster compared to [35]." Number with its unit, its condition and two reference points. [E1: Kantorov 2014 §5.1]
- "Compared to [35] we save ∼66% by avoiding OF computation, ∼4% by sparser descriptor sampling and ∼29% by the aggregation of sparse motion vectors." Accounts for where the gain comes from. [E1: Kantorov 2014 §5.1]
- "To identify the source of ∼4% mAP drop of our method compared to [35], we simplify DT features by first approximating free-shape trajectories in DT features by constant velocity trajectories (DT V*)." Diagnoses the loss instead of hiding it. [E1: Kantorov 2014 §5.1]
- "We observe that the Global and Pairwise models consistently improve the performance of the baseline Local model. The combination of all three models demonstrates the best performance on all three datasets." Two short direct result sentences. [E1: Vu 2015 §5.1]
- "We observe that the amount of the training data and, maybe more importantly, its diversity helps to improve the performance." A hedge placed on the uncertain part only. [E1: Vu 2015 §5.4]
- "Dialogs have a stronger impact on model performance as compared to visual features owing to the prevalence of conversation based interactions in movies. However, both modalities are complementary and when taken together provide a 2.6% increase in accuracy." Observation with its reason, then the qualification with a number. [E1: Kukleva 2020 §4.3]
- "HAMT optimized by RL achieves much better performance than that when fine-tuning with IL on the SR metric. It indicates that RL is able to learn better exploration strategy on unseen environments. However, as the reward for RL focuses more on shortest paths rather than path fidelity with instructions, the improvement on SPL metric is relatively small compared to SR metric." Result, mechanism, and the mechanism behind the smaller gain. [E1: Chen 2021 §4.2]
- "We find that using LR in isolation efficiently minimizes the maximum penetration depth, reducing it by 33% for ObMan and 68% for FHBC." "We find that" plus two numbers. The trailing clause carries the numbers. [E1: Hasson 2019 §5.4]
- "There is some saturation, training with 55k frames is sufficient, and it is more evident on Human3.6M after a certain point. We explain this by the lack of diversity in Human3.6M test set and the redundancy of MoCap poses." Observation, then an explanation labelled as theirs. [E1: Varol 2017 §5.6]

### 4.11 Comparison with prior work

- "Our script-based annotation of human actions is similar in spirit to several recent papers using textual information for automatic image collection from the web [10, 14] [...]. Differently to this work we use more sophisticated text classification tools to overcome action variability in text." Similarity first, then the difference ("Differently to" is non-native. Write "Unlike".). [E1: Laptev 2008 §1.1] (a)
- "Similar to ours, several recent methods explore bag-of-features representations for action recognition [3, 6, 13, 15, 19], but only address human actions in controlled and simplified settings." Shared method, different setting, in one sentence. [E1: Laptev 2008 §1.1] (a)
- "Such methods assume in addition that actions can be recognized from the outlines of the body which is not always the case for many actions such as drinking actions studied in this paper." Prior work grouped by its assumption, with the cost of that assumption. [E1: Laptev 2007 §1.1] (a)
- "The method in [19], however, provides action localization in time only while in [10] action detection was studied for simple scenes with restricted view variations." The two closest works, each with its exact difference. [E1: Laptev 2007 §1.1] (a)
- "Note that results obtained by Jhuang et al. [6] and Wong et al. [19] are not comparable to ours, as they are based on non-standard experimental setups: they either use more training data or the problem is decomposed into simpler tasks." A fair-comparison caveat with the reasons. [E1: Laptev 2008 §4.2] (a)
- "As mentioned earlier, OF5 classifier is closely related to [10]. Hence, we expect Keyframe priming would improve the performance of [10] significantly." A careful extrapolation to prior work, marked as an expectation. [E1: Laptev 2007 §6] (a) ("significantly" stands without a number. Copy the hedge, not the adverb.)
- "An arguably more attractive approach proposed by Levi and Weiss [15] and confirmed in [12,32] consists of learning class-specific histogram regions from the training data. We follow this approach [...]" Openly builds on one prior method. [E1: Laptev 2009 §1] (a)
- "The work [1, 38, 39] is particularly related to ours as it makes use of motion information from video compression for fast action recognition. This previous work, however, designs action-specific descriptors and, hence, its speed scales linearly with the number of action classes. In contrast, we design a generic action representation and evaluate its accuracy and efficiency on many action classes in challenging settings." Closest work, its consequence, the contrast. [E1: Kantorov 2014 §2]
- "While LTP was claimed to run in real time, no quantitative evaluation of its speed was reported in [37]." A pointed remark that stays factual. [E1: Kantorov 2014 §2]
- "We believe that modeling relationships requires looking at long-term temporal interactions between pairs of people, something that still image works do not allow. Thus, our work is fundamentally different from above literature." A topic paragraph that ends by placing the paper. [E1: Kukleva 2020 §2]
- "Our dataset differs from [7] by having a richer, per-pixel ground truth, thus allowing to train for pixel-wise predictions and multi-task scenarios. In addition, we argue that the realism in our synthetic images is better (see sample videos in [1]), thus resulting in a smaller gap between features learned from synthetic and real images." A factual difference, then a softer claim marked with "we argue". [E1: Varol 2017 §2]

### 4.12 Limitations and failed expectations

- "It should be noted, however, that the presented algorithm has been developed for processing pre-recorded video sequences." A limitation stated in the method section, where it applies. [E1: Laptev 2005 §3.2] (a)
- "In conclusion we make two observations. First, the extension of OF5 classifier by shape information in OFGrad9 classifier did not improve classification performance in both tests despite our initial expectations. Second, the relatively high performance of all methods in the second test suggests that an improved performance can be achieved by a combination of complementary classifiers." A section summary in counted observations, including a failed expectation. [E1: Laptev 2007 §4.2] (a)
- "The STIP-NN and the keyframe classifier failed this test given the close to chance performance for both methods." A negative result in one plain sentence. [E1: Laptev 2007 §4.2] (a)
- "The detection speed for the Keyframe primed methods is currently around 3 seconds per frame using our implementation partly running in Matlab. We believe the detection speed can be improved with the faster implementation at least by the factor of ten." A cost stated with its cause and a bounded expectation. [E1: Laptev 2007 §6] (a)
- "Among the false positives many display features not unusual for the classified action, for example the rapid getting up is typical for “GetOutCar” or the stretched hands are typical for “HugPerson”. Most of the false negatives are very difficult to recognize, see for example the occluded handshake or the hardly visible person getting out of the car." Failure analysis of qualitative results with named examples. [E1: Laptev 2008 §4.4] (a)
- "To somewhat restrict the problem, however, we will focus on the “atomic” actions or events with a reasonably well-defined structure in time." Scope restricted up front, with the class of cases kept. [E1: Laptev 2007 §1] (a)
- "Top-ranked false positives in Figure 5 correspond to samples closely resembling target object classes. Resolving some of these errors may require high-level scene interpretation. Our method may also fail to recognize spatially co-occurring objects (e.g., person on a chair) since patches with multiple objects are currently excluded from training. This issue could be addressed by changing the training objective to allow multiple labels per sample." A "Failure modes" paragraph: each failure, its cause, a possible fix. [E1: Oquab 2014 §4]
- "Although our method has not been explicitly designed for the task of localization, we have observed strong evidence of object and action localization provided by the network at test time." A claim beyond the design, bounded by its first clause. [E1: Oquab 2014 §4]

### 4.13 Conclusion endings

- "We have described an interest point detector that finds local image features in space-time characterized by a high variation of the image values in space and non-constant motion over time. From the presented examples, it follows that many of the detected points indeed correspond to meaningful events." Recap in the present perfect, then what the examples show. [E1: Laptev 2005 §6] (a)
- "Another extension should consider the invariance of spatio-temporal descriptors with respect to the direction of motion, changes in image contrast and rotations." A future-work item tied to named invariances. [E1: Laptev 2005 §6] (a)
- "While this work examined one class of actions (drinking), we expect the presented analysis to generalize to other “atomic” actions and interactions such as “shaking hands”, “kissing”, etc. One of the current obstacles for action recognition is the lack of annotated data for natural human actions. This problem should be considered in the future." Limitation, expectation, and the obstacle the next paper solves. [E1: Laptev 2007 §7] (a)
- "This paper has presented an approach for automatically collecting training data for human actions and has shown that this data can be used to train a classifier for action recognition." A one-sentence recap. [E1: Laptev 2008 §5] (a)
- "In the long term we plan to move away from bag-of-features based representations by introducing detector style action classifiers." Ends on a long-term direction that names the method to leave behind. [E1: Laptev 2008 §5] (a)
- "We presented a method for object detection that combines AdaBoost learning with local histogram features. While being conceptually similar to [15] our method provides a number of extensions that significantly improve the results of object detection." Recap plus self-placement. This conclusion has no future work. [E1: Laptev 2009 §7] (a) ("significantly improve" with no number is a habit not to copy, section 8.)
- "We present an efficient method for extracting and encoding local video descriptors for action recognition. We show that sparse motion vectors from video compression enable accurate action recognition at reduced computational cost." Recap with the price-gain pair. No future work. [E1: Kantorov 2014 §6]
- "We believe that our context-aware models can be extended to tackle general object classes. In particular, the Microsoft COCO dataset [21] contains many small object classes with implied spatial constraints." Future work made concrete by a named dataset and a reason. [E1: Vu 2015 §6]
- "Future work could extend our history-aware transformer to VLN with continuous actions [54] and could benefit from pretraining on larger navigation datasets." One future-work sentence with two concrete items. [E1: Chen 2021 §5]
- "Our work is part of the recent evidence [10, 17, 42, 52] that convolutional neural networks provide means to learn rich mid-level image features transferrable to a variety of visual recognition tasks." Places the work in a wider trend instead of claiming the trend. [E1: Oquab 2014 §5]
- "In our future work, we plan to integrate the person into the background in a more realistic way by taking into account the lighting and the 3D scene layout. We also plan to augment the data with more challenging scenarios such as occlusions and multiple people." Future work that names the current shortcuts. [E1: Varol 2017 §6]

### 4.14 Figure captions

- "Examples of two action classes (drinking and smoking) from the movie “Coffee and Cigarettes”. Note the high within-class variability of actions in terms of object appearance (top) and human motion (bottom). Note also the similarity of both action classes in the gross motion and the posture of people." What is shown, then two things to notice, with panel positions. [E1: Laptev 2007 Fig. 1] (a)
- "Realistic samples for three classes of human actions: kissing; answering a phone; getting out of a car. All samples have been automatically retrieved from script-aligned movies." Short and factual. The second sentence carries the surprising fact. [E1: Laptev 2008 Fig. 1] (a)
- "Note how annotation noise adds simulated affine deformations to the novel training samples." A caption sentence that directs the eye to the effect. [E1: Laptev 2009 Fig. 5] (a)
- "Results of head detection for a sample movie frame. The output of our method (bottom) is obtained from the combination of Local, Global and Pairwise CNN models." Label, then how the shown output is produced. [E1: Vu 2015 Fig. 1]
- "We generate photo-realistic synthetic images and their corresponding ground truth for learning pixel-wise classification problems: human part segmentation and depth estimation. The convolutional neural network trained only on synthetic data generalizes to real images sufficiently for both tasks." A teaser caption that states the claim of the paper. [E1: Varol 2017 Fig. 1]
- "Our method jointly reconstructs hand and object meshes from a monocular RGB image. Note that the model generating the predictions for the above images, which we captured with an ordinary camera, was trained only on images from our synthetic dataset, ObMan." Adds the fact a reader would otherwise doubt. [E1: Hasson 2019 Fig. 1]

### 4.15 Titles

The 12 titles, as printed: "On Space-Time Interest Points"; "Retrieving actions in movies"; "Learning realistic human actions from movies"; "Improving object detection with boosted histograms"; "Efficient feature extraction, encoding and classification for action recognition"; "Context-aware CNNs for person head detection"; "Learning Interactions and Relationships between Movie Characters"; "History Aware Multimodal Transformer for Vision-and-Language Navigation"; "Learning and Transferring Mid-Level Image Representations using Convolutional Neural Networks"; "Learning from Synthetic Humans"; "Learning joint reconstruction of hands and manipulated objects"; "End-to-End Learning of Visual Representations from Uncurated Instructional Videos". [E1 corpus]

What the list shows: every title is a descriptive noun or gerund phrase of what is done, on what data or for what task. Five of 12 begin with "Learning". None uses a colon, a question, a pun or the method's acronym (HAMT, SURREAL, ObMan and MIL-NCE appear only in the text). [E1 corpus]

## 5. Outlines of four introductions

One line per paragraph, in my words. The quoted words anchor the paragraph start.

Laptev ICCV07, group (a), six paragraphs. [E1: Laptev 2007 §1]
1. "Human actions are frequent and essential events": why actions matter; two film questions as a hook; the consequence for video search.
2. "Interpretation of human actions is a well recognized problem": why it is hard; prior work's four simplifying assumptions as an inline (a)–(d) list; the gap in one short sentence.
3. "To deploy action recognition in video indexing applications": the main contribution as the step the gap asks for; scope restricted to "atomic" actions, with the reason.
4. "To assess the difficulty of the problem": the first study (classification) and the methods compared.
5. "We next turn to the problem of action detection.": the second study; the exhaustive approach is weak; Keyframe Priming, counted as the second contribution.
6. "The rest of the the paper is organized as follows.": roadmap (typo in the original).

Laptev CVPR08, group (a), four paragraphs plus a one-paragraph related work. [E1: Laptev 2008 §1]
1. "In the last decade the field of visual recognition": image recognition progressed through datasets and methods. The aim is to transfer both to video.
2. "Existing datasets for human action recognition": gap 1 (data): controlled settings against real demands; answer 1: collect realistic samples through script alignment.
3. "Action recognition from video shares common problems": gap 2 (method): bag-of-features works for images. Whether it works for realistic actions is open.
4. "Building on the recent experience with image classification,": answer 2 (space-time pyramids, kernels) and the validation plan: benchmark, movies, a fully automatic setup.
- The parallel is deliberate: paragraph 1 names data and methods, paragraph 2 handles data, paragraphs 3 and 4 handle method. [interpretation]

Laptev IVC09, group (a), seven paragraphs. [E1: Laptev 2009 §1]
1. "Among the vast variety of existing approaches": a history of histogram descriptors told through named authors, in order.
2. "Histograms represent distributions of spatially unordered": what histograms give; two numbered design questions; "what to measure" against "where to measure".
3. "Global histograms [26,23] have recently achieved": the gap on question (ii): fixed grids or region detectors, neither optimal; adopts one prior approach by name.
4. "In this work, similar to [15],": the method with credit; three extensions; "a substantial improvement with respect to [15]".
5. "To validate the proposed method,": evaluation with a precise count (seven of eight tasks); three advantages as an inline (i)–(iii) list.
6. "We further investigate the framework": further analyses, including the negative finding on Harris-Affine regions.
7. "The rest of the paper is organised as follows.": roadmap, one sentence per section.

Hasson CVPR19, group (c), six paragraphs. [E1: Hasson 2019 §1]
1. "Accurate estimation of human hands,": importance and applications.
2. "Hand analysis in images and videos has a long history": articulated models, then depth sensors, then CNNs on RGB. The gap: sparse keypoints cannot support reasoning about contact.
3. "Interactions impose constraints on relative configurations": the key idea (contact, no penetration) with an example; the method in order of dependency.
4. "Real images with ground truth shape": real data is scarce; named datasets and their limits.
5. "Synthetic datasets are an attractive alternative": the synthetic dataset; large and diverse enough to train, realistic enough to transfer.
6. "In summary we make the following contributions.": three contributions with "First", "Second", "Third", in prose.

## 6. Outlines of four abstracts

One line per sentence, in my words. The quoted words anchor each sentence.

Laptev ICCV07, six sentences. [E1: Laptev 2007 abstract]
1. "We address recognition and localization": the task, verb "address".
2. "In contrast to the previous work": the gap as a contrast with controlled settings; the variation listed.
3. "We introduce a new annotated": contribution 1, dataset and evaluation of existing methods.
4. "We in particular focus on": contribution 2, the method, its coined name in quotes.
5. "Keyframe priming is shown": the result claim, passive, no number.
6. "We present detection results": the scope of evaluation, open about its small size (one class, two episodes).

Laptev CVPR08, nine sentences. [E1: Laptev 2008 abstract]
1. "The aim of this paper": the aim.
2. "This challenging but important subject": the gap and its cause (no realistic datasets).
3. "Our first contribution": contribution 1, tied to that cause.
4. "We evaluate alternative methods": evidence for contribution 1.
5. "Using the retrieved action samples": a transition that chains contribution 1 to the next problem.
6. "We present a new method": contribution 2, with the ideas it builds on.
7. "The method is shown to improve": one number on a standard benchmark.
8. "Given the inherent problem of noisy labels": a property tied to the setting (tolerance to label noise).
9. "We finally apply the method": the hard application, "promising results".

Kantorov CVPR14, six sentences. [E1: Kantorov 2014 abstract]
1. "Local video features provide": the status quo.
2. "While the accuracy of action recognition": the gap as "While X, Y prevents Z".
3. "We address this issue and first": step 1, features from video compression.
4. "We next explore feature encoding": step 2, encoding and fast classifiers.
5. "Our method improves the speed": the result with its price in the same sentence.
6. "We validate our approach": the validation scope (four datasets).

Hasson CVPR19, ten sentences. [E1: Hasson 2019 abstract]
1. "Estimating hand-object manipulations is essential": importance.
2. "Previous work has made significant progress": progress, but on hands and objects in isolation.
3. "Yet, reconstructing hands and objects": the turn, with its cause (occlusion).
4. "While presenting challenges, manipulations may also simplify": the key idea; the difficulty becomes the constraint.
5. "For example, during manipulation,": the constraint in concrete terms.
6. "In this work, we regularize": what the paper does.
7. "We present an end-to-end learnable model": model and loss.
8. "Our approach improves grasp quality metrics": the result.
9. "To train and evaluate the model,": the dataset, purpose first.
10. "We demonstrate the transferability": transfer to real data.

## 7. Bad and good pairs

Bad examples are constructed, not from any paper. Good examples are verbatim. [E1 corpus]

| Pattern | Bad (constructed) | Good (verbatim) | Source |
|---|---|---|---|
| Gain with its price | 'Our novel framework significantly enhances efficiency while maintaining robust performance.' | "Our method improves the speed of video feature extraction, feature encoding and action classification by two orders of magnitude at the cost of minor reduction in recognition accuracy." | [E1: Kantorov 2014 abstract] |
| Gap as a mismatch with reality | 'However, existing methods still face significant challenges in real-world scenarios.' | "Existing datasets for human action recognition (e.g. [15], see figure 8) provide samples for only a few action classes recorded in controlled and simplified settings. This stands in sharp contrast with the demands of real applications [...]" | [E1: Laptev 2008 §1] (a) |
| Contribution in prose, counted | 'Our key contributions are: • Novel architecture: ... • Comprehensive evaluation: ...' | "Keyframe Priming is shown to significantly improve action detection and constitutes the second contribution of the paper." | [E1: Laptev 2007 §1] (a). Copy the counting, not "significantly improve" (section 8). |
| Purpose first | 'We leverage movie scripts, which crucially enables scalable annotation.' | "To avoid the difficulty of manual annotation, we make use of movie scripts (or simply “scripts”)." | [E1: Laptev 2008 §2] (a) |
| Credit the closest work | 'Unlike prior approaches, which suffer from severe limitations, our method ...' | "In this work, similar to [15], we select the position and the shape of histogram features to minimize the training error for a given recognition task." | [E1: Laptev 2009 §1] (a) |
| Observation, then explanation | 'The results clearly demonstrate the superiority of our approach, underscoring its effectiveness.' | "Interestingly, HoGs perform better than HoFs for all real-world actions except for answering the phone. The inverse holds for KTH actions. This shows that the context and the image content play a large role in realistic settings [...]" | [E1: Laptev 2008 §4.1] (a) |
| Report a failed expectation | (an LLM draft usually omits it) | "First, the extension of OF5 classifier by shape information in OFGrad9 classifier did not improve classification performance in both tests despite our initial expectations." | [E1: Laptev 2007 §4.2] (a) |
| Scope restriction with its reason | 'Our method is general and applicable to a wide range of scenarios.' | "To somewhat restrict the problem, however, we will focus on the “atomic” actions or events with a reasonably well-defined structure in time." | [E1: Laptev 2007 §1] (a) |
| Limitation with cause and fix | 'Future work will explore further improvements.' | "Our method may also fail to recognize spatially co-occurring objects (e.g., person on a chair) since patches with multiple objects are currently excluded from training. This issue could be addressed by changing the training objective to allow multiple labels per sample." | [E1: Oquab 2014 §4] |
| Flat conclusion | 'In conclusion, this work paves the way for a new paradigm in video understanding.' | "We presented a method for object detection that combines AdaBoost learning with local histogram features. While being conceptually similar to [15] our method provides a number of extensions that significantly improve the results of object detection." | [E1: Laptev 2009 §7] (a). Copy the recap, not "significantly improve" (section 8). |
| "however" inside the clause | 'However, motion estimation is time-consuming.' | "Motion estimation at dense grid, however, is a time-consuming process that limits the speed of feature extraction." | [E1: Kantorov 2014 §1] |
| Caption that directs the eye | 'Figure 1: Overview of our results.' | "Note the high within-class variability of actions in terms of object appearance (top) and human motion (bottom). Note also the similarity of both action classes in the gross motion and the posture of people." | [E1: Laptev 2007 Fig. 1] (a) |

## 8. Habits not to copy

These occur in the 12 papers and are not part of the style. [E1 corpus]

- Typos and slips that survived review: "The rest of the the paper" (Laptev ICCV07); "precision-seed tradeoff" and "Weighted Fischer Linear Discriminant" for Fisher (Laptev IVC09); "worrysome" (Oquab CVPR14); "implementation of out method", "demontrating" (Kantorov CVPR14).
- Non-native constructions: "Differently to this work" and "goes in hand with" (Laptev CVPR08); "urge reliable methods" and "enables to fine-tune" (Vu ICCV15); "Though achieved promising results" and "one of the most effective approach" (Chen NeurIPS21). Copy the structure, not the idiom.
- A parenthetical citation used as a noun: "Model-based solutions for this problem have been presented by (Black and Jepson, 1998)." (Laptev IJCV05).
- Lower-case "figure 1" and "section 2" (Laptev CVPR08); "Sec .3.1" (Vu ICCV15).
- "Note that" as a sentence opener seven times in one paper (Laptev CVPR08). Once or twice is a pointer. Seven times is a tic.
- Very long sentences wrapped around display equations (Laptev IJCV05, up to about 60 real words). Split at the logical joints.
- "The rest of the paper is organized as follows" paragraphs that only list sections (Laptev ICCV07, Kantorov CVPR14, Vu ICCV15, Varol CVPR17). The better model gives a reason per section, as in Laptev IJCV05 (excerpt in 4.6).
- "Better viewed in color." (Laptev IVC09), a print-era note.
- "state-of-the-art" as a noun ("outperforms the state-of-the-art", Laptev CVPR08, Kantorov CVPR14). Use "the state of the art" for the noun and the hyphenated form only before a noun.
- An epigraph (Miech CVPR20) and personal enthusiasm ("We are fascinated", "this exciting area", Kukleva CVPR20). Legitimate, but not the house style.
- An abstract that ends on "show promising results" without saying how promising (Laptev CVPR08, Oquab CVPR14). A number is stronger.
- "significantly improve" with no number or test behind it (Laptev ICCV07 §1 and §6, Laptev IVC09 §7). Several model excerpts in sections 2, 4 and 7 contain it, and each is marked. Copy their structure and give the difference instead of the adverb.
