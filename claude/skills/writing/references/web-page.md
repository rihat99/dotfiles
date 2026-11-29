# Web pages: project page and blog explainer

Prose for two kinds of public web page: the project page that accompanies a paper, and the explainer of a mechanism, a
project or a paper, as a blog post or as a page built with `explain-html` or `explain-paper`. The two cards below are
enough, together with SKILL.md, to draft either. The library after the cards holds rules and examples for single
problems. README and docs pages are in readme-and-docs.md, and the paper itself is in paper.md.

## Card: project page

A project page is read by a researcher who arrived from the arXiv listing, a talk or a colleague's message, and who gives it about a minute. In that minute they decide whether the paper is worth an afternoon. They read the title, one plain sentence, the captions of the teaser and the video, and perhaps the first sentence of a paragraph or two. The page is a caption, an abstract and links; it doesn't retell the paper.

### Length and selection

Keep the text between 300 and 800 words, BibTeX included, and let the media carry the rest. Half of the ten exemplar pages in the library below stay under 800 words, and the longer ones carry news lists, follow-up work, community applications or a long method overview. State the core claim once, in the everyday sentence, and let the abstract carry it at the depth of the paper. Nothing else restates it: a caption says what to look at, and a result sentence says what that setting shows. Most numbers stay in the paper; a result sentence may carry one, with its setting. When something is missing (a link, the BibTeX, how the shown results were picked), leave it out instead of marking the gap, and list it in your reply to the owner.

### Order

1. Title, authors and venue, then the everyday sentence (one sentence in plain words that names what goes in and what comes out) and the teaser with its caption.
2. A row of links in plain nouns: Paper, arXiv, Code, Data, Video. A link appears only when you have its URL, either given or canonical (`arxiv.org/abs/<id>` from a given arXiv id), and a label without a URL is left out.
3. The idea in one short paragraph. Reuse the abstract verbatim when the owner supplies it, as 8 of the 10 exemplar pages do. Without it, write two or three plain sentences (the problem, the idea, what it makes possible) and give them no "Abstract" heading, because they aren't the abstract.
4. Results by capability, with the video and the figures, one or two sentences next to each. A limit that bounds one result stands next to that result.
5. How it works, in more detail, if the page explains the method: the obstacle, the key idea, the mechanism, and after any equation a plain restatement of what it says. Math is written in LaTeX when the page renders it (MathJax or KaTeX) and in words when it does not.
6. The limits that bound no single result, as one line written from the limits you were given: where the method fails, or how its output must be read.
7. Related or concurrent work with one clause per work, the BibTeX if it was supplied, and the acknowledgments.

The order spends the visitor's minute well. What the work does and why it should work come first, the evidence follows, and the detail that helps a reader who stays comes last.

### Captions

A caption tells the visitor what to look at, in one or two sentences, and gives the setting when you have it: number of views, training time, capture device. "Here we visualize the view-dependent appearance encoded in our NeRF representation by fixing the camera viewpoint but changing the queried viewing direction." [NeRF page, ECCV 2020] Say how the shown results were selected only when you know it ("Random test set results" makes a strong label [CycleGAN page, ICCV 2017]); never invent a selection procedure.

### Voices

Spell American unless the paper spells British, and keep contractions out of the reused abstract. Two voices work for method papers, and a third for resources:

- The abstract-first page suits a method that researchers will judge on its technical content. The abstract sits under its heading, and each result section opens with what its figure shows, in "we", as in the NeRF caption above.
- The everyday page suits a result that a non-specialist can see. It has a headline sentence in plain words, short sections, "you" for the visitor, and a light touch that still carries a fact: "Nerfies turns selfie videos from your phone into free-viewpoint portraits." / "This Dolly zoom effect would be impossible without nerfies since it would require going through a wall." [Nerfies page, ICCV 2021]
- The resource page suits a dataset or a body model. Facts take the place of a pitch: "136M video clips with captions sourced from 1.2M Youtube videos (15 years of video)" [HowTo100M page, ICCV 2019]

Choose by what the teaser shows. A visible effect calls for the everyday page. A result that needs the paper's terms to state calls for the abstract-first page, with the everyday sentence still on top.

### What goes wrong, and the fix

| Habit (constructed) | Fix |
|---|---|
| The core claim in the tagline, the abstract, a bold banner, the method section and the results | Once in the everyday sentence, once in the abstract. |
| 400 words of dense results prose, six numbers to a paragraph | One or two sentences per result, next to its figure; the tables stay in the paper. |
| An "Abstract" heading over text that isn't the abstract | The real abstract, or two or three plain sentences with no heading. |
| `[TODO: ...]` or `<URL>` placeholders in the page | Leave the item out and name it in your reply. |
| A BibTeX entry, a link or a venue string built from memory | Only what you were given. |
| A caption that restates the claim, or says how results were picked without knowing | What to look at, with the setting you have. |
| Bold author names, a bold tagline, bold-label bullets for results and limits | Plain text, one sentence per result and per limit. |
| Every item of the notes covered: each result, each limit, each number | Select; the paper is one click away. |
| Sentences lifted from the notes, or from the abstract into the other sections | Your own words, written for the place. |
| Landing-page register: "Introducing", "revolutionary", a call to action | The everyday sentence and plain link labels. |

### Last check

1. From the first screen, can a visitor say what goes in, what comes out and why it matters?
2. Is the core claim stated anywhere outside the everyday sentence and the abstract?
3. Does every caption say what to look at?
4. Is anything here that belongs in the paper: a table, a derivation, a paragraph of results?
5. Did I build anything I wasn't given: a link, a BibTeX entry, a number, a selection procedure?
6. Would the authors have written this sentence?

## Card: blog explainer

An explainer, whether a blog post or a page about a method or a paper, is read by someone who followed a link and will give it three sentences. In that time they want two answers, which Michael Lynch puts as "Did the author write this for someone like me?" and how they'll benefit from reading on [Lynch 2026]. Answer both in the title and the first three sentences, the way his model opener does: "There's an excellent Go testing pattern that too few people know. I can teach it to you in 30 seconds." [Lynch 2026]

### Length and selection

Let the number of ideas set the length. Julia Evans's two posts cited in this file run to about 840 words (one idea, with real examples) and about 4,300 (a catalog of thirteen patterns), and one idea with its example rarely needs more than 1,500. A second idea is usually a second post. Leave out the history of the field, the tour of every alternative and the details a reader needs only to reproduce the work; link to the paper or the code for those. When the reader must know something first, summarize it in a sentence or two instead of sending them to part one. [interpretation]

### Order

Start with the concrete case: something the reader has seen, run or been bitten by. Then give the idea that explains it, then how it works, then where it stops working, and then stop. Define each term in one sentence where it first appears; a link adds depth but doesn't replace the definition. Give each paragraph one new idea and put it in the first sentence, so that a reader who skims first sentences still follows. If you build up a naive approach first, say up front that it's naive. The post ends on the last point of the explanation.

### Voices

- The teacher who talks writes in the first person, calls the reader "you", answers questions on the spot and exclaims where the author really would. Julia Evans opens a topic from the reader's own experience: "have you used `kill`? you've used signals!" [Evans 2021]
- The engineer's account tells what we did, what broke and what we measured, in the past tense for the story and the present for what still holds. "The only problem I've solved with Kubernetes was: we had a distributed cron job system (Chronos) that wasn't working reliably (cron jobs would sometimes just not run), and we replaced the system with Kubernetes." [Evans 2021]
- The plain expository voice suits a method or a paper. It uses "we" or the third person, makes no jokes, and gives the whole mechanism in one sentence before the detail. "All that's going on is that a sequence of indices feeds into a Transformer, and a probability distribution over the next index in the sequence comes out." [minGPT README, 2022-08-03]

Use the voice the author already has. For an explainer page about someone else's paper, the plain expository voice fits best. Humor comes from a specific detail or not at all: "one of the easiest ways to be funny is to be specific when it's not called for" [Spolsky 2000]. Spell American unless the author spells British.

### What goes wrong, and the fix

| Habit (constructed) | Fix |
|---|---|
| "Have you ever wondered...?" or "In this post, we will explore..." | The first fact or the concrete case. |
| The definition first, the example late or never | The example first. |
| Every point of the notes, one per section | One idea with its example; the rest is another post or a link. |
| The main idea restated at the top of every section | Once, where the reader is ready for it; later sections build on it. |
| Staged reveals: "Here's the kicker", "The result? Stunning." | The result, with its number. |
| A heading every two paragraphs, bold-label bullets | Paragraphs that open with their point, and few headings. |
| The same lead-in before every code block or figure | Vary it, as people do when they talk someone through a thing. |
| Invented anecdotes, links or citations | Only what you were given; specific facts carry the voice. |
| "In conclusion, ..." or "Thanks for reading!" | Stop at the last point. |

### Last check

1. Do the title and the first three sentences say who the post is for and what they'll get?
2. Does each term have its one-sentence definition where it first appears?
3. Is anything said twice?
4. Is anything here that the paper or the docs already hold and that the reader doesn't need to follow the idea?
5. Did I build anything I wasn't given?
6. Would the author say this sentence to a colleague?

## Library contents

How people read on screens · Project page: exemplar pages · Project page: rules P1 to P9 · Project page: typical
failures · Blog explainer: rules B1 to B9

Quoted excerpts are verbatim human text from before 2023 unless the tag gives a later year. They are models of form.
Do not copy a sentence, or a sequence of eight or more words, from an excerpt into new text.

## How people read on screens

Most readers scan: 79% of test users scanned any new page, and 16% read word by word [Nielsen 1997]. Users read about
20% of the words on an average page, and each extra 100 words added 4.4 seconds of reading time [Nielsen 2008]. On one
test site with 51 users, measured usability rose 58% for concise text, 47% for scannable text and 27% for objective
text without promotional claims, and 124% for all three together [Morkes & Nielsen 1997]. First sentences and the
first words of each line get the most attention [Morkes & Nielsen 1997] [Pernice 2017]. Scope: web pages, small
samples, users of 1997 to 2008; the direction is stable, the percentages are not laws. For a project page it follows
that most visitors read the one-line summary, the captions and the first sentence of each paragraph. [interpretation]

"Novel", "state-of-the-art", "robust", "efficient" and "significantly" as praise of the work appear only next to a
number. Technical senses ("novel view synthesis") are fine. Time words are fine in a dated blog post and in a dated
News list. [Google dev style] [interpretation]

## Project page: exemplar pages

The project-page rules rest on ten pages: NeRF, pixelNeRF, SMPL, HMR, CycleGAN, pix2pix, DensePose, HowTo100M,
Instant-NGP and Nerfies. Their full text runs from about 280 to 1,640 words (median about 860), with link labels,
BibTeX, news lists and community sections included; five of the ten stay under 800 words. Eight of the ten reuse the
paper's abstract verbatim (HMR and pixelNeRF without an "Abstract" heading). DensePose replaces it with two
contribution sentences and HowTo100M with dataset facts. The media carry the rest. The page is a caption, an abstract
and links, and it does not retell the paper. [NeRF page, ECCV 2020] [Nerfies page, ICCV 2021] [CycleGAN page, ICCV
2017] [interpretation]

## Project page: rules

**P1. The one-line summary (sentence).** The card calls it the everyday sentence: one sentence in everyday words that
names what goes in and what comes out, without the paper's jargon. It sits under the title or the teaser, above the
abstract. Why: most visitors read this line and the captions only. [interpretation]
- Bad (constructed): "We propose a novel deformable neural radiance field paradigm for photorealistic free-viewpoint
  synthesis of non-rigid human subjects."
- Good (a model or resource): "SMPL is a realistic 3D model of the human body that is based on skinning and blend
  shapes and is learned from thousands of 3D body scans." [SMPL site, 2020 capture]

**P2. Abstract: reuse, or two or three plain sentences (paragraph).** When the owner supplies the abstract, reuse it
verbatim, as 8 of the 10 exemplar pages do. When it is not at hand, write two or three plain sentences (the problem,
the idea, what it makes possible) and put no "Abstract" heading over them, because they are not the abstract. The page
adds what the abstract lacks: the one-liner above it, captions and per-result sentences below it. For a dataset or a
system, short factual sentences can replace the abstract. Never paraphrase the abstract into a vaguer copy, and do not
repeat the one-liner as the abstract's first sentence. How to write the abstract itself: paper.md. [GOV.UK]
[interpretation]
- Bad (constructed): "Our approach leverages cutting-edge neural representations to deliver high-quality results on
  challenging real-world data."
- Good (dataset facts): "136M video clips with captions sourced from 1.2M Youtube videos (15 years of video)"
  [HowTo100M page, ICCV 2019]
- Good (a contribution sentence): "We introduce DensePose-COCO, a large-scale ground-truth dataset with
  image-to-surface correspondences manually annotated on 50K COCO images." [DensePose page, 2019 capture]

**P3. Captions (sentence).** One or two sentences: what is shown, what to look at, and the setting (steps, number of
views, capture device, hardware). Write the caption before choosing the figure. Say how the shown results were
selected when you know it; never invent a selection procedure, and never leave a gap marker in its place. Why: a
scanning visitor reads captions, not paragraphs. [Google TW] [interpretation]
- Bad (constructed): "Qualitative results of our method on real scenes."
- Good: "Both models can be rendered in real time and were trained in under 5 minutes from casually captured data: the
  left one from an iPhone video and the right one from 34 photographs." [Instant-NGP page, SIGGRAPH 2022]
- Good (why the result matters): "This Dolly zoom effect would be impossible without nerfies since it would require
  going through a wall." [Nerfies page, ICCV 2021]

**P4. Claims outside the paper (sentence, word).** The page claims a subset of what the paper claims, at the same
strength or lower. The setting stays in the same sentence, because the page has no room for the paper's
qualifications. A comparison names the other method and the cause. [interpretation]
- Bad (constructed): "Our method significantly outperforms all prior work and generalizes to any scene."
- Good: "We show that our method can also conduct wide-baseline view synthesis on more complex real scenes from the DTU
  MVS dataset, producing reasonable results when given only 1-3 views at inference time." [pixelNeRF page, CVPR 2021]
- Good: "SRN performs extremely poorly here due to the lack of a consistent canonical space." [pixelNeRF page, CVPR
  2021]
- Good: "During inference, our system operates at 25fps on 320x240 images and 4-5fps on 800x1100 images using a GTX1080
  graphics card." [DensePose page, 2019 capture]

**P5. The limit line (paragraph).** One or more sentences on where the method fails or how its output must be read,
written from the limits you were given. A short "Failure cases" section is better when there are several. Give the
condition under which it fails. Why: the visitors whose opinion counts are researchers, and they trust a page that
names its limits. [interpretation]
- Bad (constructed): "While our method achieves impressive results, there is still room for future improvement."
- Good: "Our model does not work well when a test image looks unusual compared to training images, as shown in the
  left figure." [CycleGAN page, ICCV 2017]
- Good: "For example, on the task of dog ↔ cat transfiguration, the learned translation degenerates into making
  minimal changes to the input." [CycleGAN page, ICCV 2017]
- Good (a demo caveat): "Please note that to make the search through hundreds of millions of video clips run in real
  time, this demo uses a lighter (and less accurate) version of the model than the one described in the paper."
  [HowTo100M page, ICCV 2019]

**P6. The overview in the authors' own words (paragraph).** When the page explains the method beyond the abstract,
give the problem as its concrete obstacles, then the key idea, then the mechanism. After equations, restate the idea in
plain words. [interpretation]
- Bad (constructed): "Our framework consists of three modules. The first module processes the input, the second
  refines it, and the third produces the output."
- Good: "First is the lack of large-scale ground truth 3D annotation for in-the-wild images." [HMR page, CVPR 2018]
- Good (plain restatement): "The idea is that, given an image, the network has to infer the 3D mesh parameters and the
  camera such that the 3D keypoints match the annotated 2D keypoints after projection." [HMR page, CVPR 2018]

**P7. Related and concurrent work (paragraph).** Credit generously, with one clause per work on how it relates.
[interpretation]
- Bad (constructed): "Many other methods address this problem [1-12]."
- Good: "There's a lot of excellent work that was introduced around the same time as ours." / "D-NeRF and NR-NeRF both
  use deformation fields to model non-rigid scenes." [Nerfies page, ICCV 2021]

**P8. Links and BibTeX (word).** The link row uses plain nouns: Paper, arXiv, Code, Data, Video, Supplementary. It
holds only the links you were given. The BibTeX appears only when the authors supplied it, copied as given in a code
block under "BibTeX" or "Citation"; never build one from the title and the venue. [interpretation]
- Bad (constructed): "Check out our code here! Star us on GitHub if you like it."
- Good: the NeRF page's link row is three labels, "Paper", "</Code>" and "Data". [NeRF page, ECCV 2020]

**P9. Personality (word).** Allowed in small doses, never in the abstract or in a claim. The aside still carries a
fact. [interpretation]
- Bad (constructed): "Our results are simply magical, and we think you will love them!"
- Good: "the network is trained from scratch—but converges so quickly you may miss it if you blink!" [Instant-NGP
  page, SIGGRAPH 2022]
- Good: "This webpage template is taken from humans working on 3D who borrowed it from some colorful folks." [HMR page,
  CVPR 2018]

## Project page: typical failures

| Failure (constructed) | Fix |
|---|---|
| Hero slogan: "Redefining human motion understanding." | The one-line summary with input and output (P1). |
| Marketing words: unlock, unleash, supercharge, seamless, game-changer, world-class, cutting-edge, transformative | Delete, or give the number the word stands for. [18F] [Nielsen 1997] |
| Feature grid: icons with "Real-time", "Accurate", "Flexible" | Captions with the setting and the number (P3). |
| "Whether you're a researcher or a practitioner…" | What the reader needs: the input, the hardware, the license. |
| Uniform praise, no failure shown | The limit line (P5), and random results labeled as random when they are. |
| The abstract paraphrased into bullets of adjectives | The abstract reused, or factual sentences (P2). |

## Blog explainer: rules

**B1. Opening: who it is for and what they get (document).** The title and the first three sentences tell the reader
whether the post is for them and what they will be able to do after it. No preamble: no quote, no history of the
field, no "In today's fast-paced world". The card quotes a good opener. [Lynch 2026]
- Bad (constructed): "In today's rapidly evolving landscape of 3D vision, body models have never been more important.
  Let's dive in!"

**B2. Concrete before abstract (paragraph).** Start from something the reader has seen or done, then generalize. "If
you're going to be making a complicated point, start with a concrete example." [Scott Alexander 2016] [Evans 2021]
- Bad (constructed): "A body model is a differentiable function from a low-dimensional shape and pose space to a
  triangle mesh."

**B3. One new idea per paragraph (paragraph).** Introduce one concept, give it its example, then move on. A scanner
skips any idea that is not in the first words of a paragraph. Short paragraphs are normal on the web. [Evans 2021]
[Nielsen 1997] [Scott Alexander 2016]
- Bad (constructed): one paragraph that introduces blend shapes, linear blend skinning, pose correctives and the joint
  regressor at once.

**B4. Define a term where it first appears (sentence).** One sentence of definition in place. A link gives depth, but
it does not replace the definition. The reader should be able to follow the post without clicking. [Lynch 2026] [Google
dev style]
- Bad (constructed): "We regularize the fit with VPoser (see the link)."
- Good: "Docker is a tool for packaging your app so that it has a consistent, reproducible environment wherever it
  runs." [Lynch 2026]
- Good: "Almost every C program includes header files. For example, if you've ever written `#include <stdio.h>` at the
  beginning of a C program, `stdio.h` is a header file." [Evans 2021]
- Jargon that sounds specific ("cryptographically secure", "highly optimized") gets its meaning in this place, or goes.
  A statement without support ("X is crucial for Y", constructed) becomes the case where Y fails without X. [Evans 2021]

**B5. Name the wrong intuition as wrong (paragraph).** Showing the naive approach helps. Hiding that it is naive until
later misleads. Say it up front in one of four ways: frame it as an experiment, state the belief the reader may hold,
name a common mistake, or tell a mistake of your own. [Evans 2021]
- Bad (constructed): three paragraphs that build a per-frame fitting method, followed by "Unfortunately, this does not
  work."
- Good: "You might think that the command line tool would need to run as root (because it's talking to the kernel,
  but…" [Evans 2021]

**B6. Examples from real code (paragraph).** Take a real use from the author's own code and remove what is
irrelevant. Do not invent `foo` and `bar`. [Evans examples 2021]
- Bad (constructed): `result = process(foo, bar)`
- Good: `sorted_events = sorted(events, key=lambda x: x['date'])` [Evans examples 2021]

**B7. The author's own voice (word, sentence).** Write what the author would say to a colleague, minus the filler.
First person and contractions are normal. Test each sentence: "Is this the way I'd say this if I were talking to a
friend?" [Graham 2015] [Lynch 2026]
- Bad (constructed): "A comprehensive evaluation of several pose estimators was conducted by the team over the course
  of the project."
- Good: "We tried a few static analyzers on this project." [Lynch 2026]
- Humor comes from a specific detail (the card quotes Spolsky), and a personal reason beats a feature list (the card
  quotes Evans). Never force humor: a device used everywhere becomes a new formula. [Scott Alexander 2016]

**B8. An analogy carries one idea (sentence).** One or two sentences, then drop it. [Evans 2021]
- Bad (constructed): the motion pipeline as a river, carried through five paragraphs of tributaries, dams and a delta.
- Good: "I don't wash my socks as soon as I take them off, because lumping them in with the next load is free."
  (Jessica Kerr, quoted in [Evans 2021])

**B9. Standalone, and stop when done (document).** Summarize the prerequisites in the post instead of "In part one, we
learned…". End when the explanation ends: no "In conclusion", no recap of what was just said, no request to share.
[Lynch 2026]
