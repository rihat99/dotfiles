# README and documentation

Prose for public text that ships with code. The two cards below are enough, together with SKILL.md, to draft a README
or a docs page. The library after the cards holds rules and examples for single problems; open it by section.

## Card: README

A README's first screen is read by someone who has never used the tool and is deciding, in a few seconds, whether it solves their problem. They want to know what the thing is and to see it work, and after that, how to get it. The rest of the page serves the reader who stayed, with the cases that need explaining and the limits.

### Length and selection

The size of the tool decides the length of the README. A small library or utility gets a small README: Flask, requests and jq each say what they need in about 250 to 370 words, code included. Large command-line tools such as fd, bat and ripgrep run to about 2,400 to 3,800 words, and the length comes from worked examples, benchmarks, integrations and install routes. Reference material (every option, environment variable and exit code) lives in the man page, `--help` or the docs, and the README points there in one sentence: "If you want to learn to use jq, read the documentation at https://stedolan.github.io/jq." [jq README, 2022-05-26]

Notes for a README nearly always hold more than the README should say. Keep what a newcomer needs to decide and to start, and the few cases where the tool surprises people. Leave the rest to the reference, and give every fact one home. When you shorten a definition, shorten the sentence and not the meaning: every condition stays, so "the first file that changed" does not become "a file that changed" (constructed).

### Order

Write the parts in this order: what it is, a first runnable example and the basic usage, install, the cases that need explanation, limits. The order follows the reader's decisions. The first sentence names the thing, puts it in the category a reader would search for, and says what sets it apart: "ripgrep is a line-oriented search tool that recursively searches the current directory for a regex pattern." [ripgrep README, 2022-11-14] The example is the proof, so it belongs on the first screen; a reader who has to scroll past a dozen install routes to find it has already left. Install matters once the reader wants the tool. A one-command install may stand right before the first example, which is the order the `code` skill's structure rules give, and both still fit on the first screen. Anything longer comes after the first example and the basic usage, as one compact table. A table of many routes is fine, and you leave out the exotic routes only when a page exists where the reader can find them.

The first example is short, about ten lines at most. It runs exactly as typed, on something that ships with the tool or that every reader has, and it shows its output when you were given the output. A command that the material gives you is used exactly as given. Building no example means inventing no command, flag or output, and the rule on placeholders is about the commands you write yourself: placeholders such as `<file>` don't belong in a command the reader is meant to copy, while a synopsis line with placeholders is a different thing, and it should look like one.

Below the first screen, explain only what the example can't show: a default that surprises, a flag that changes what the command means, a platform where the tool behaves differently. A limit that belongs to one case goes with that case. General limits come last, before the license, and you write them from the limits you were given. If you know a better tool for a case, name it; if you don't, leave the alternative out rather than guess.

### Voices

Match the maintainer's existing text when there is one, and spell American unless that text spells British. Otherwise, three voices cover most READMEs that read well:

- Dry and exact suits a Unix utility or a system tool. It uses the third person and the present tense, states things flatly, and gives every default its way out: "By default, ripgrep will respect gitignore rules and automatically skip hidden files/directories and binary files. (To disable all automatic filtering by default, use `rg -uuu`.)" [ripgrep README, 2022-11-14]
- Warm and direct suits a library that people write code against. It says "you", uses contractions and gives an opinion where that helps the reader choose: "Flask offers suggestions, but doesn't enforce any dependencies or project layout. It is up to the developer to choose the tools and libraries they want to use." [Flask README, 2021-08-10]
- Blunt suits research code. It speaks in the first person, states the limits early and sells nothing: "This is a research project, not an official Google product. Expect bugs and sharp edges." [JAX README, 2022-12-12]

Code released with a paper follows the same order with its own contents: the title block with links to the paper and the project page, one or two sentences on what goes in and what comes out, what the repository leaves out (training code, licensed body models), the OS and versions that were tested, a demo command on a sample input that ships, and the BibTeX if the authors supplied it. A sentence such as "VIBE has been implemented and tested on Ubuntu 18.04 with python >= 3.7." [VIBE README, 2021-01-05] saves a reader an afternoon.

### Leading into an example

People who talk someone through a tool don't open every example the same way, and a README shouldn't either. One formula over every block ("To <goal>, use <flag>:") reads as generated even when each instance is fine. Good READMEs mix lead-ins like these:

- a scenario: "For example, assume that you want to find an old script of yours (the name included `netflix`):" [fd README, 2022-12-09]
- the effect as a label: "Recursively find all zip archives and unpack them:" [fd README, 2022-12-09]
- an offer: "Here's how you'd instantiate a GPT-2 (124M param version):" [minGPT README, 2022-08-03]
- a claim that the code then proves: "You can differentiate to any order with `grad`." [JAX README, 2022-12-12]

When the output doesn't make the result obvious, one sentence after the block says what happened: "If called with just a single argument like this, *fd* searches the current directory recursively for any entries that *contain* the pattern `netfl`." [fd README, 2022-12-09] Some blocks need no lead-in at all; requests puts a REPL session straight under its first sentence.

### What goes wrong, and the fix

| Habit (constructed) | Fix |
|---|---|
| Every item of the notes becomes a section, a bullet or a table row | Keep what a newcomer needs to decide and start, plus the surprising cases; the reference holds the rest. |
| Tables of options, environment variables and exit codes that repeat the man page | One sentence that points to `--help` or the man page. |
| One fact explained in a subsection, again in a table row, again in a pointer | One home per fact. |
| "To X, use Y:" over every example | Vary the lead-in, or let the code speak. |
| Sentences lifted from the notes or the request | Your own words, written for this place. |
| A bold tagline under the title, bold-label bullets, a "Features" list of adjectives, stock headings such as Overview, Key Features or Limitations | The what-it-is sentence in plain text, reasons in prose, headings that name their content ("Hidden and ignored files", "Why shouldn't I use ripgrep?"). A short list of capabilities as nouns is fine. |
| Badges, URLs, outputs or a BibTeX entry that you made up | Only what you were given; leave the rest out and list it in your reply. A URL counts as given when the material has it or when it is canonical: `arxiv.org/abs/<id>` from a given arXiv id, `doi.org/<doi>` from a given DOI, a path inside the repository. Anything else the material names without a URL is mentioned without a link, or left out. Badges appear only as given. |
| `[TODO]` inside the README | Leave the item out and name it in your reply. |
| An example that can't run as shown | Every command meant to be copied runs as typed. |
| Em-dash definition lists, a colon pitch ("Its purpose is simple: ...") | A table for parallel items, a plain sentence for the pitch. |
| Prose hard-wrapped at a fixed width | The wrapping of the repository's other Markdown files; with none to follow, one line per paragraph. |
| A closing "Happy coding!" or a summary of the README | Stop after the last section. |

### Last check

Read the draft once as a newcomer, then ask six questions.

1. From the first screen alone, can a reader say what this is and run one thing?
2. Could a newcomer run the first example exactly as shown?
3. Is anything said twice?
4. Is anything here that the man page, `--help` or the docs already hold?
5. Did I build anything I wasn't given: a URL, a badge, an output, a number, a flag, a BibTeX entry?
6. Would the maintainer have written this sentence, in these words?

## Card: docs page

A docs page serves one reader with one need, and the need decides the kind of page. Pick the kind before the first sentence. A page that mixes kinds serves nobody: the learner stalls on theory, and the person looking up a default wades through a story. The `code` skill's structure rules decide which pages exist; this card is about how each kind is written.

| Kind | What it is for | Who is addressed | How the sentences go |
|---|---|---|---|
| Tutorial | carrying a beginner along one path to a working result | "you", steps in the imperative | one action per step, then what the reader will see; at most one sentence of why; the end names what the reader built |
| How-to guide | solving a stated problem for someone who knows the basics | "you", imperative | the goal or the condition first, then the action, then the result; forks as "If you need X, do Y"; no background inside the steps |
| Reference | stating the facts of the code, in the code's structure | nobody: third person for the code, imperative only for requirements | present tense, no contractions, no opinion; units, shapes and defaults always; one fixed pattern per entry |
| Explanation | answering why, and what the thing is about | "we" for the maintainers' decisions | starts from a concrete case, weighs the alternatives, gives each opinion its "because" |

Length follows the kind. A how-to stops when the task is done, reference is as long as the code it mirrors, and an explanation holds one bounded topic. Every page opens with its point; an explanation page opens with what the reader will know at its end, said as concrete items or as the question the page answers.

Five mistakes account for most weak docs pages, and each has a plain fix.

1. A tutorial or an explanation that opens with "you will learn". Say what the reader will build, or which question the page answers.
2. A reference entry that restates the signature ("`load(path)`: Loads the file from the given path.", constructed). Say what it returns, with shapes, units and defaults.
3. Steps that every competent reader takes anyway, such as clone, change directory and install as three headed steps. One code block does it.
4. An explanation that starts with the definition. Start with the example or the failure, then generalize.
5. Words that date the page: new, now, currently, soon, no longer. State the fact as it holds, and name the version when it holds for one version only. Release notes and dated posts are the exception.

The last check of the README card applies to every docs page, with one change: in place of the first-screen question, ask whether the first paragraph alone tells the reader what to do or what they will know.

## Library contents

Rules for every genre (G1 to G6) · README · Research-code README · Reference (with error messages and CLI help) ·
How-to guide · Tutorial · Explanation page · Release notes and changelog · Checking a draft

The `code` skill's `references/07-documentation.md` holds the structure rules of the docs: which pages exist and what
goes on each. Where a section below relies on one of them, it states the rule in one line. Where the two files
disagree on structure, the structure rules win.

Quoted excerpts are verbatim human text from before 2023 unless the tag names a style guide or a later year. They are
models of form. Do not copy a sentence, or a sequence of eight or more words, from an excerpt into new text.

## Rules for every genre

The voice of each kind of page is in the two cards. Settings shared by all of them: em dashes and semicolons are rare,
bold marks only UI names and warnings, and connectives are few and plain. No hedge sits inside an instruction.
"Novel", "state-of-the-art", "robust", "efficient" and "significantly" as praise of the project appear only next to a
number. Technical senses ("robust estimator") are fine. Humor never appears in steps, reference entries or claims.
[Google dev style] [GitLab style] [Red Hat SSG]

**G1. Say what a command does.** Lead into a command with its effect, never with "Run the following command". After
it, one sentence on its output files or non-obvious flags. Why: the reader sees at once whether the step applies.
[Google dev style] [DigitalOcean]
- Bad (constructed): "Run the following command:" followed by `python prepare.py`.
- Good: "This will create a `train.bin` and `val.bin` which holds the GPT2 BPE token ids in one sequence, stored as raw
  uint16 bytes." [nanoGPT README, 2022-12-30]

**G2. A condition goes before the instruction.** When a step applies only in some cases, the condition or the goal
comes first: "If <condition>, <action>." Why: a reader whose case differs can skip the sentence after its first words.
This rule is for conditional steps. It is not a template for every lead-in: a README in which each example opens with
"To <goal>, use <flag>:" reads as generated. The README card shows other lead-ins. [Google dev style]
- Bad (constructed): "Run `torchrun --nproc_per_node=4 train.py` if you want to train on four GPUs."
- Good: "To train using PyTorch Distributed Data Parallel (DDP) run the script with torchrun. For example to train on a
  node with 4 GPUs run:" [nanoGPT README, 2022-12-30]

**G3. An adjective only with its evidence.** "Fast", "accurate" and "lightweight" stay only when the same sentence
gives the number, the hardware or data, or the code that earns them. Why: on one test site with 51 users, a version
without promotional adjectives scored 27% higher on measured usability (only its satisfaction gain was significant),
and a reader who doubts one claim discounts the rest. [Google TW] [GitLab style] [Morkes & Nielsen 1997]
- Bad (constructed): "A blazing fast, robust and flexible library for 3D human pose estimation."
- Good: "is fast, up-to 30 FPS on a RTX2080Ti (see this table)," [VIBE README, 2021-01-05]
- Template praise goes the same way: "blazing fast", "seamless", "cutting-edge", "next-gen", "batteries included",
  "zero config", "it just works", "plug and play". Each becomes the concrete property ("needs no config file") if that
  is true, or goes. [avoid-ai-writing] [18F]
- Not a problem when: the word is part of a term ("linear blend skinning"). Pre-2023 human READMEs also contain
  unbacked praise (fzf "Blazingly fast", einops "Flexible and powerful"). Those are their weakest lines, not models.

**G4. No word that dates the page.** Avoid new, now, currently, recently, latest, soon, no longer, at present, as of
this writing, in the future. State the fact as it holds. If it holds only for one version, name the version. Promise
no future feature. Why: the time word turns false while nobody edits the page. Release notes and dated posts are
exempt. [Google dev style] [GitLab style] (The structure rules say the same: pages speak in the present tense to a
reader with no history.)
- Bad (constructed): "The loader now supports the new SMPL-X model; multi-person tracking is coming soon."
- After (constructed): "The loader supports SMPL-X. Multi-person tracking is not supported."

**G5. Link text names the target.** The words of the link say where it goes, and the sentence makes sense without the
link. Never "here", "this" or "click here". Why: readers scan links, and screen readers list them out of context.
[Google dev style] [Pernice 2017]
- Bad (constructed): "For the evaluation protocol, click here."
- Good: "See `doc/eval.md` to reproduce the results in this table or evaluate a pretrained model." [VIBE README,
  2021-01-05]

**G6. No difficulty words, no politeness padding, a plain verb.** Delete "simply", "just", "easy", "easily",
"quickly", "obviously", "please". Replace "allows you to", "enables you to", "leverage" and "utilize". Why: what is
easy for the author is often hard for the reader, who then feels at fault. [Google dev style] [DigitalOcean] [18F]
- Bad (constructed): "Simply run the script to easily get started!"
- Good: "Here's how you'd instantiate a GPT-2 (124M param version):" [minGPT README, 2022-08-03]
- Bad (constructed): "MeshView allows you to seamlessly compare two meshes."
- Good: "`bat` communicates with `git` to show modifications with respect to the index (see left side bar):" [bat
  README, 2022-10-17]

## README

Order: what it is, a first runnable example and the basic usage, install (one compact table when it takes more than
one command), the cases that need explanation, limits. The
structure rule for the first screen: one sentence of what it is, visual proof, install and one runnable example of
about ten lines with its real output, with unavoidable setup shrunk to one line and a link. A one-command install may
therefore sit before the example. A long install never does, because a dozen install routes push the example off the
first screen. Below it the page narrows: the cases that need explanation, why use it and why not, details or links,
license. A reader can leave at any point with what they need to decide. [art-of-readme] [standard-readme]

Most important, in order: R-S1, R-C1, R-C2, G3, R-C4, R-D1. The prefix of each rule names its level: P phrase, S
sentence, C paragraph, D document.

**R-P1. The escape hatch next to the default.** When the tool does something by default, say in the same place how to
turn it off. Why: the default is where users get surprised. [interpretation]
- Bad (constructed): "By default, the tracker skips frames with no detected person."
- Good: "By default, ripgrep will respect gitignore rules and automatically skip hidden files/directories and binary
  files. (To disable all automatic filtering by default, use `rg -uuu`.)" [ripgrep README, 2022-11-14]

**R-S1. The what-it-is sentence.** "<Name> is a <category> that <distinctive property>.", about 15 to 30 words, with
no welcome, no "This README provides…", no adjective before the category and no emoji. The category is the word a
reader would search for ("fuzzy finder", "body model"), never "solution", "platform" or "ecosystem". Why: the category
says what to compare it with, and the property says why this one. A tagline may replace it if it holds both.
[art-of-readme] [makeareadme] [GOV.UK]
- Bad (constructed): "Welcome to MotionKit! <rocket emoji> MotionKit is a powerful, flexible and easy-to-use framework
  that seamlessly empowers researchers."
- Good: "Pandoc is a Haskell library for converting from one markup format to another, and a command-line tool that
  uses this library." [pandoc README, 2022-08-04]

**R-S2. Numbers carry their conditions.** Name the hardware, the data, the exact command and what was held equal. Give
a reference point when the number alone means little. The structure rule: every number names its oracle, its
conditions and the command that produced it. [interpretation]
- Bad (constructed): "MotionKit is 9x faster than the baseline."
- Good: "For this particular example, `fd` is approximately nine times faster than `find -iregex` and about five times
  faster than `find -iname`." / "The options `--hidden` and `--no-ignore` are needed for a fair comparison" [fd README,
  2022-12-09]
- Good (reference point): "Random chance at init is -ln(1/50257) = 10.82." [nanoGPT README, 2022-12-30]

**R-C1. Paragraph 1: what it is, for whom, and the nearest alternatives.** Prose, no bullets. A comparison with a tool
the reader knows replaces adjectives. [Bugayenko 2019] [Stacoviak 2011] [makeareadme]
- Bad (constructed): "Unlike existing tools, MotionKit offers a unique, next-generation approach."
- Good: "ripgrep is similar to other popular search tools like The Silver Searcher, ack and grep." [ripgrep README,
  2022-11-14]

**R-C2. Reasons instead of a feature list.** Say what problem the project solves and why someone picks it over the
alternative. A weak reason beats none. Why: the reader came to decide whether it fits their problem. [Evans 2021]
[Write the Docs]
- Bad (constructed): a "Features" section with "Fast: optimized for performance", "Easy to use: intuitive API" and
  "Flexible: highly customizable", each label in bold.
- Good: "It's a re-write of minGPT, which I think became too complicated, and which I am hesitant to now touch."
  [nanoGPT README, 2022-12-30]
- Not a problem when: the items are nouns a reader checks against a need ("Keep-Alive & Connection Pooling", "Sessions
  with Cookie Persistence" [requests README, 2022-03-25]), or each item carries its evidence: "Intuitive syntax:
  `fd PATTERN` instead of `find -iname '*PATTERN*'`." [fd README, 2022-12-09]

**R-C3. Show the problem instead of asserting it.** Put the painful thing on the page: the old command, or the two
versions of the code side by side. [interpretation]
- Bad (constructed): "Existing tensor code is notoriously hard to read and error-prone."
- Good: "While these two lines are doing the same job in *some* context, the second one provides information about the
  input and output." [einops README, 2022-12-27]

**R-C4. Limits as plain statements, and when not to use it.** Write this part from the limits you were given: each
case where the tool fails or does not fit, stated flat. Name a better tool for a case when you know one; never invent
one, and never leave a gap marker where it would go. Why: an author who knows the limits makes the other claims
credible. [interpretation]
- Bad (constructed): "While MotionKit strives to be robust, some edge cases may not be fully supported at this time."
- Good: "You need a portable and ubiquitous tool. While ripgrep works on Windows, macOS and Linux, it is not ubiquitous
  and it does not conform to any standard such as POSIX. The best tool for this job is good old grep." [ripgrep README,
  2022-11-14]
- Good: "SQLite does not compete with client/server databases. SQLite competes with fopen()." [SQLite whentouse]

**R-C5. Warn at the real failure points.** Spend words where users get stuck (a name clash, a port, a CUDA version)
and none on steps every reader knows. [thoughtbot] [Diátaxis]
- Bad (constructed): three paragraphs on creating a virtual environment, and nothing on the CUDA version needed.
- Good: "Note there is an old broken package called `htmx`. This is `htmx.org`." [htmx README, 2022-12-01]
- Good: "If you are running on a remote machine, you will need to port forward the websocket port (defaults to 7007)."
  [nerfstudio README, 2022-12-28]

**R-D1. Only the sections the project needs.** Each section answers a question that this project's reader has.
Templates add to every project the sections that some projects need. [Spolsky 2000] [standard-readme] [slategit 2026]
- No table of contents under about 100 lines. Flask (82 lines) has none, and fzf (711 lines) has one.
- No "Contributing" paragraph from a template. The common "Pull requests are welcome. For major changes, please open an
  issue first…" is the makeareadme template text. One sentence and a link suffice: "For guidance on setting up a
  development environment and how to make a contribution to Flask, see the contributing guidelines." [Flask README,
  2021-08-10] A solo research repository leaves the section out.
- No roadmap of vague promises, no "Overview", "Introduction", "Key Features" or "Conclusion" heading, and no closing
  "Happy coding!". [Google dev style] [GitLab style] [GOV.UK]
- No badge wall in front of the first sentence: badges before the first example push the proof off the first screen.
  A badge appears only when its URL was given. Acknowledgments name the borrowed code, the data and the funding.
- Route instead of duplicating: the basic install takes a couple of lines or one table, and the rest is a link when a
  page holds it. "This README is just
  a fast *quick start* document. You can find more detailed documentation at redis.io." [redis README, 2022-10-11]
  [Write the Docs]

**R-D2. Say what is distinctive, as it is now.** Text that restates the code ("The `utils/` folder contains utility
functions.", constructed) says nothing. Say what only this file does: "mingpt/bpe.py contains a mildly refactored Byte
Pair Encoder that translates between text and sequences of integers exactly like OpenAI did in GPT" [minGPT README,
2022-08-03]. Diff-anchored text ("This function was added to replace the old loop.", constructed) becomes the current
behavior, and the history goes to the changelog. [humanizer]

The other machine and marketing habits of this genre (emoji headings, bold-label bullets, arrow chains in prose,
boilerplate sections, closing lines) are in the README card's table and in `llm-tells.md`. Pre-2023 human READMEs
show them too (a 2022 NeRF library README has emoji bullets and "We welcome any and all contributions!"). They are a
register to avoid, not proof of authorship. [interpretation]

## Research-code README

The README that ships with a paper has three readers, in this order. The first checks that the code does what the
paper does. The second runs the demo on their own data. The third reproduces a table. The structure rule for the
first screen holds here too: it shows one command on a sample input with its expected output. [interpretation]

1. Title block: paper title, authors, venue and year, links to the paper, the project page and the video. No prose.
   [HMR README, 2021-08-23]
2. One or two sentences on what the method does, as input and output. Then what the repository contains and what it
   leaves out (training code, evaluation code, licensed body models).
   - Good: "_**V**ideo **I**nference for **B**ody Pose and Shape **E**stimation_ (VIBE) is a video pose and shape
     estimation method. It predicts the parameters of SMPL body model for each frame of an input video." [VIBE README,
     2021-01-05]
3. Teaser figure or GIF with a one-line caption.
4. Install, with the OS and versions that were tested, and a plain note on what was not.
   - Good: "TensorFlow tested on version 1.3, demo alone runs with TF 1.12" / "This is only partialy tested." (sic) [HMR
     README, 2021-08-23]
5. Data and models: each licensed asset (SMPL, a dataset) as one line with its link and the folder it goes into.
6. Demo on a sample input that ships, with its expected output and the conditions on the reader's own input.
   - Good: "Images should be tightly cropped, where the height of the person is roughly 150px." [HMR README, 2021-08-23]
7. Results: a table with the metric name, its unit and its direction, and the command that reproduces each number.
   Every speed names its hardware (R-S2).
   - Good: "Evaluation metric is Procrustes Aligned Mean Per Joint Position Error (PA-MPJPE) in mm." / "See
     `doc/eval.md` to reproduce the results in this table or evaluate a pretrained model." [VIBE README, 2021-01-05]
8. Training: the command, and where the data must be before it runs.
9. Differences from the paper and corrections, stated plainly.
   - Good: "Due to a mistake in dataset preprocessing, VIBE trained with 3DPW results in Table 1 of the original paper
     are not correct." [VIBE README, 2021-01-05]
10. Citation: the BibTeX in a code block, copied as the authors supplied it and never built from the title and the
    venue. One plain line that asks for a citation is conventional and enough.
11. License, then acknowledgments that name each borrowed component.
    - Good: "Pretrained HMR and some functions are borrowed from SPIN." [VIBE README, 2021-01-05]

Leave out a retold abstract (link the paper and the project page) and a "Features" list of adjectives. A dated news
list breaks the present-tense rule for docs and belongs on the project page or in the changelog. Typical length: 60
to 300 lines. "We" is for what the authors did and chose ("we trained on 4 GPUs"). [interpretation]

## Reference

Voice as in the docs card: austere, no contractions, no personality. A reader consults reference for one fact and
leaves. [Diátaxis] [GitLab style]

- Word: requirement words keep one meaning. "Must", "must not" and "requires" state obligations, and "can" states an
  option. Avoid "needs", "should probably" and "may be able to". [GitLab style] [GOV.UK]
  - Bad (constructed): "You should probably pass a float64 tensor here."
  - Good (pattern): "You must use a. You must not apply b unless c. Never d." [Diátaxis]
- Word: units, ranges, defaults and shapes are always stated.
  - Bad (constructed): "The model has a large number of vertices and joints."
  - Good: "*SMPL-X* uses standard vertex based linear blend skinning with learned corrective blend shapes, has N = 10,
    475 vertices and K = 54 joints, which include joints for the neck, jaw, eyeballs and fingers." [SMPL-X README, 2020-11-03]
- Sentence: no "will" or "would" for what code does, and no human verbs (knows, understands, decides) for software.
  [Google dev style] [GitLab style]
  - Bad (constructed): "The solver will then understand that it has converged and would return early."
  - Good: "If you send an unsubscribe message, the server removes you from the mailing list." [Google dev style] / "The
    agent parses natural language inputs." [GitLab style]
- Entry and page: one fixed pattern per entry (signature, one-line summary, parameters with types, shapes and
  defaults, returns, raises, example). A warning sits in the entry it applies to. The page mirrors the structure of the
  code. Examples are welcome. The reason for a design goes to a linked explanation page. [Diátaxis]
- Error message: it answers "What went wrong?" and "How does the user fix that problem?". It names the value that
  failed and the expected form, without contractions, blame or "Oops". [Google error messages] [GitLab style]
  - Bad (constructed): "Error: invalid input." Good: "You need an ID that looks like this: someone@example.com"
    [Microsoft style]
- CLI help: one line per command or option, with what it does in plain words, its default and its unit.
  - Bad (constructed): "--fps  FPS". Good: "z foo # cd into highest ranked directory matching foo" [zoxide README, 2022-12-08]
- Failures: a summary that restates the signature, parameters or defaults that the code does not have, "This function
  is useful for…", and the words "simply", "handy" and "powerful". [GitLab style]

## How-to guide

Voice as in the docs card. A how-to assumes that the reader knows what they want, and gives action only. [Diátaxis]

- Title names the goal ("How to <goal>", or a bare infinitive such as "Fit a clip"). The first line states the task in
  one sentence, with no history before the steps. [Diátaxis] [Google dev style] [Red Hat SSG]
  - Bad (constructed): "Custom datasets". Good: "How to integrate application performance monitoring" [Diátaxis]
- Step: goal, then location, then action, then result. The action starts with a verb.
  - Bad (constructed): "Click Export in the viewer to save the motion as FBX."
  - Good: "To start a new document, click File > New > Document." / "Click Run. The query results appear after the
    query runs." [Google dev style]
- Forks use conditional imperatives. [Diátaxis]
  - Good: "If you would rather `bat` work like `cat` all the time (never page output), you can set `--paging=never` as
    an option, either on the command line or in your configuration file." [bat README, 2022-10-17]
- After a step that can fail, one line says what success looks like. Options and background go behind a link.
  - Good: "If everything works, you should see training progress like the following:" [nerfstudio README, 2022-12-28]
  - Good: "Refer to `doc/demo.md` for more details about the demo code." [VIBE README, 2021-01-05]
- Failures: the words "simply", "just", "please" and "let's", an intro that repeats the heading, an explanation in the
  middle of the steps, and a recap after the last step. [Google dev style] [Diátaxis]

## Tutorial

Voice as in the docs card, with "you will see" for expected output and mild encouragement only at the end.
[Diátaxis]

- Prerequisites are precise and linked. [DigitalOcean] [Google TW]
  - Bad (constructed): "Familiarity with 3D geometry is recommended."
  - Good: "This document assumes that you understand matrix multiplication and the fundamentals of backpropagation."
    [Google TW]
- Every step gives a visible result. The text says what the reader should see and what a failure looks like.
  - Good (pattern): "After a few moments, the server responds with …" / "If the output doesn't show …, you have
    probably forgotten to …" [Diátaxis]
- One path, and at most one sentence of why per step: "We're using HTTPS because it's more secure." (pattern,
  [Diátaxis]). Alternative flags and best-practice detours stay out. After a command with non-obvious flags, one
  sentence per flag: "The `-a` switch shows all files, including hidden ones, and the `-l` switch shows a long listing
  including timestamps and file sizes." [DigitalOcean]
- The end names what the reader built ("you configured", "you built") and what to read next. [DigitalOcean]
- Failures (constructed wording): "you will learn", "whether you're a beginner or an expert", difficulty words, three
  ways to do one step, and a closing "Congratulations, you have mastered…". [Diátaxis] [DigitalOcean]

## Explanation page

Voice as in the docs card: discursive, opinion welcome with its reason. [Diátaxis]

- Title: a noun phrase that could follow "About", such as "Rotation conventions" (constructed). Never "Overview",
  "Introduction" or "How it works". [Diátaxis] [GitLab style]
- Opening: the structure rules require an explanation page to open with what the reader will know at its end, said
  with concrete items or as the question the page answers. [Diátaxis] [GitLab style]
  - Good (the model in the structure rules): "After this page you will know what the library is made of, see one
    complete inverse-kinematics (IK) solve on a batch of targets, and know which section of the docs to open next."
  - Good (question form, constructed): "Why does `so3.py` store quaternions scalar-last, and what must a caller
    convert?"
- Support every general statement with an example that the reader can check. [Evans 2021]
  - Bad (constructed): "Quaternions are crucial for robust rotation handling."
  - Good: "Almost every C program includes header files. For example, if you've ever written `#include <stdio.h>` at
    the beginning of a C program, `stdio.h` is a header file." [Evans 2021]
- Weigh the alternatives and say why they lost. Opinion belongs here and only here, always with its "because".
  [Diátaxis]
  - Bad (constructed): "Our design is cleaner and more modern than other approaches."
  - Good: "Most frameworks such as TensorFlow, Theano, Caffe, and CNTK have a static view of the world. One has to
    build a neural network and reuse the same structure again and again." [PyTorch README, 2022-12-30]
- An analogy carries one idea in one or two sentences, then stops: "I don't wash my socks as soon as I take them off,
  because lumping them in with the next load is free." (Jessica Kerr, quoted in [Evans 2021])
- Define each term where it is first needed. Keep one concept per page. When the text turns into steps, stop and link
  the how-to. [Google TW] [GitLab style]

## Release notes and changelog

The structure rule for the changelog: an Unreleased section on top, entries grouped by change type, one user-facing
line each, a migration for each removal. Release notes on a release page are prose. Both are dated, so the old state
may appear in the past tense.

- Voice: changelog entries in the declarative present, as in the structure rules ("`self_collision_pairs` takes
  capsules."), one form per file. Prose notes put the old state in the past and the new state in the present. "We"
  appears only in the intro paragraph. The release date carries the time, so "now" adds nothing to an entry. [Red Hat
  SSG] [Google dev style]
- Each entry is self-describing and reads correctly without its heading. [Common Changelog]
  - Bad (constructed): "- `write()` method" under "Added".
  - Good: "Django 4.0 makes `zoneinfo` the default implementation." [Django 4.0 notes, 2021-12-07]
- A bug fix gives the cause, the consequence, the fix and the result. [Red Hat SSG]
  - Bad (constructed): "Fixed a bug with TCP connections."
  - Good: "Before this update, when an IPsec connection with the `ondemand` option was configured by using the TCP
    protocol, the connection failed to establish. With this update, the new Libreswan package makes sure that the
    initial IKE negotiation completes over TCP." [Red Hat SSG]
- Say who is affected and what they must do. [Willison 2022]
  - Good: "if you are working with non-UTC time zones, and using the `pytz` `normalize()` and `localize()` APIs,
    possibly with the `TIME_ZONE` setting, you will need to audit your code" [Django 4.0 notes, 2021-12-07]
- State the trade-off when the release makes one.
  - Good: "The new scrypt password hasher is more secure and recommended over PBKDF2. However, it's not the default as
    it requires OpenSSL 1.1+ and more memory." [Django 4.0 notes, 2021-12-07]
- A large release opens with a short paragraph of highlights. A known issue gives its workaround in the imperative and
  never promises a fix date. [Willison 2022] [Red Hat SSG]
- Failures: a dump of commit subjects ("Refactor utils", "Update README", "Fix typo"), "Various improvements and bug
  fixes", "We're excited to announce", "This release brings a host of powerful new features", and a removal without
  its migration. [Keep a Changelog]

## Checking a draft

The six questions at the end of the README card come first. Two further tests:

- Swap test: "could this paragraph describe a different project?" If yes, the paragraph lacks a detail that only this
  project has. [slategit 2026]
- Reader test, for long pages: give a reader with no context (a fresh subagent, where allowed) only the page and five
  to ten realistic questions. Fix each place where an answer is wrong or needs outside knowledge. [Anthropic doc-coauthoring]
