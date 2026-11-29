"""Style statistics for markdown or plain text, to compare writers with each other and with humans.

Usage (Python 3 standard library only):
    python3 textstats.py FILE [FILE ...]                          # one headline row per file
    python3 textstats.py FILE ... --full                          # plus all metrics, one row per metric
    python3 textstats.py FILE ... --genre paper                   # all metrics, marked against human range
    python3 textstats.py FILE ... --ranges human_ranges.json --genre paper   # same, explicit ranges file
    python3 textstats.py FILE ... --json                          # JSON instead of tables
    python3 textstats.py FILE --sentences                         # every sentence with detector tags
    python3 textstats.py FILE --genre paper --show                # plus the words and sentences behind each ">"

Genres in human_ranges.json: paper (abstract + introduction, 500 words or more), paper_body (whole
bodies), paper_body_500 (the bodies cut into 500-word windows; use it for body passages under about
1000 words), readme. With --genre and no --ranges, the human_ranges.json next to this script is used;
with --ranges and no --genre, the genre is paper.
Range marks: "." inside [p10, p90] of the human files, "<" below p10, ">" above p90.
- Two-sided metrics get both marks. The closing tally "N of M two-sided metrics outside the human
  10th-90th percentile band" counts them; it leaves out size counts (words, sentences, paragraphs).
  By construction a typical human text falls outside on roughly 20% of them; compare tallies
  between writers, never aim at zero.
- One-sided metrics (ONE_SIDED_FLAGS: the flag-word groups llm_style, llm_glue, intensifier, filler,
  signpost, claude, and the contrast family notxy_per_k, colon_reveal, question_answer) get only
  ">" above p90, never "<": a low count of a tell is not a fault. They are counted apart as
  "K one-sided flags". The five raw contrast counts (CONTRAST_COUNTS) are marked one-sided too and
  counted only through their rate notxy_per_k.
- Paper genres (paper, paper_body, paper_body_500) have no band for PAPER_UNMEASURED (lists, bold,
  headers, tables, code blocks, images, emoji): the PDF extraction of the corpus cannot see them.
  Their counts still print, without a mark and outside the tally.
- With a paper genre, a text under SHORT_TEXT_WORDS (300) words gets a one-line note and counts
  without marks: the bands describe abstract plus introduction or longer, not an abstract alone.
- --show (needs a genre) prints, after the table, what lies behind each ">" mark: for a flag-word
  group (FLAG_WORDS) the matched words with their counts; for participle_tail_share, triad_per_k
  and the contrast family (notxy_per_k, colon_reveal, question_answer) each matched sentence, cut
  to its first SHOW_WORDS (12) words, after its tag.

CLEANING (in this order)
- Removed: HTML comments, fenced code blocks (``` or ~~~), indented code blocks (4 spaces or tab
  after a blank line, not inside a list item), tables (a line with "|" followed by a |---| line,
  and the "|" lines after it), display math ($$...$$, \\[...\\], \\begin{equation}...\\end{equation}),
  reference-style link definitions ("[x]: url"), images, HTML tags (inner text kept).
- Replaced: inline code -> the word CODE; inline math $...$ / \\(...\\) -> the word MATH;
  [text](url) and [text][ref] -> text; bare URLs and <url> -> removed.
- Citations removed as for the reference corpus: numeric "[3, 5]" and author-year "(Smith, 2001)"
  (any parenthesis that ends with a year). Bold/italic markers are counted, then removed.
- Blocks: ATX headings ("# x") and setext headings (line + ===/---) are counted, not analysed;
  a list item ("- x", "* x", "+ x", "1. x", "1) x") plus its continuation lines is one block;
  other runs of non-blank lines are prose paragraphs; "> " is stripped from block quotes.

DEFINITIONS
- Words: tokens matching [A-Za-z0-9À-ÿ][A-Za-z0-9À-ÿ'’-]* (corpus rule), counted over all prose
  paragraphs and list items. All "per_k" rates are per 1000 of these words.
- Sentences: each block is split with the corpus splitter (split after . ! ? followed by space
  and a capital, opening bracket or quote; common abbreviations and initials protected). In
  addition, a block is split before a lowercase word that follows a full stop and a space (a sentence
  that opens with a tool name such as "ripgrep chooses ..."), except after a protected abbreviation
  ("e.g. the", "et al. show"), a single letter ("U.S. and", initials), a number, an ellipsis or a
  word in NO_LOWER_SPLIT_AFTER ("etc. and"). The last
  fragment of a block counts even without final punctuation. Only sentences with >= 3 words are
  kept (as for the corpus) for every sentence-level metric, except question_answer (needs the
  short ones). Paragraphs: prose paragraphs (not list items, not headings) with >= 1 sentence.
- sent_len_*: words per sentence; std is the population std; cv = std / mean.
  share_lt10 / share_gt35: share of sentences with < 10 / > 35 words.
  longest_similar_run: longest run of consecutive sentences (document order, across blocks)
  in which each sentence differs from the previous one by <= 3 words; 1 = no two neighbours alike.
  para_len_mean / para_len_std: sentences per prose paragraph.
- Punctuation per_k: em_dash "—" (all); en_dash_spaced " – "; hyphen_dash " - " plus "--" between
  words or spaced; dash_total = the three together; semicolon ";"; colon ":" (not between digits);
  paren "("; question "?"; exclamation "!". Counted on cleaned text, so code, URLs and citations
  do not count.
- participle_tail_share: share of sentences whose final clause is ", <word>ing ..." (e.g. ",
  highlighting", ", enabling", ", making it"), optionally after thereby/thus/while/... Not counted
  when: the -ing word is in ING_STOP (including, according, during, ...) or shorter than 5 letters;
  fewer than 4 words precede the comma (no main clause yet: "However, learning alone is ...");
  the word before the comma ends in -ing (list of gerunds); the -ing word is followed within 3
  words by "(,) and/or", directly by ",", or "-" (a list item or compound); a later "and/or Xing"
  follows (list of gerund phrases); a finite verb (is/are/has/can/...) follows within 4 words (the
  -ing word heads a subject) or after a later comma (an appositive inside the subject); a ";" or
  ":" follows; or a later ", we/they/it/the/a/..." starts a new clause.
- connective_start_share: share of sentences that start with a connective from CONNECTIVES (five
  groups: additive, contrastive, causal, emphasis, summary); conn_<group>_per_k: such sentence
  starts per 1000 words. Entries ending in "," need the comma ("Further," but not "Further work").
  connective_any_per_k: discourse markers anywhere in the sentence per 1000 words, over the 29
  markers of CONNECTIVES_ANY (the list of the exemplar-corpus analysis): however, moreover,
  furthermore, in addition, additionally, in particular, to this end, in contrast, indeed, hence,
  thus, therefore, consequently, notably, instead, whereas, similarly, nevertheless, nonetheless,
  on the other hand, as a result, for example, for instance, in fact, rather, overall,
  specifically, importantly, interestingly. Whole words, case-insensitive, every sense counts
  ("rather than", "overall accuracy"), as in that analysis.
- Contrast/reveal family (counts, and notxy_per_k for their sum):
  not_only_but ("not only ... but" in one sentence); not_just (sentence contains "not
  just/merely/simply/only" and did not match not_only_but);
  isnt_its ("It's not X. It's Y", "isn't X — it's Y", "is not X; it is Y", "not about X, it's
  about Y"; counted on whole blocks, so it can span two sentences);
  rather_than_merely ("rather than merely/just/simply"); less_about ("less about ... more about");
  colon_reveal (prose sentence opening with <= 4 words that end in a reveal noun + ":" , e.g.
  "The result:", "Short answer:", "The catch:"); question_answer (a question of <= 6 words
  followed by another sentence in the same block, e.g. "The result? It fails.", "Why? Because ...").
- triad_per_k: coordinations "A, B, and C" / "A, B and C" (items of 1-3 words, in one sentence)
  per 1000 words; list4_per_k the same for 4 or more items. A sentence-opening phrase ("In this
  paper, X, Y and Z", "For example, ...") is not an item. A match is dropped when a later item
  contains a subject/object pronoun or "and"/"or" (a clause, not an item), starts with a word in
  LIST_STARTER_STOP (including, which, while, no, of, ...) or with an -ing/-ed word unless the first
  item starts the same way, or when a middle item starts with a be/modal verb (BE_MODAL).
- Flag words: FLAG_WORDS maps group -> source subgroup -> terms. Terms are case-insensitive,
  whole-word; a trailing "*" matches any word ending; terms without letters (e.g. "→") are
  counted literally; all-capital matches of 3+ letters (dataset names such as RICH) are ignored
  in the group rates. Per group, overlapping subgroups are merged so each text position counts
  once: <group>_per_k. Subgroup counts and the top terms are in the JSON output. The llm_style
  group excludes its "glue" subgroups (very frequent words), which are reported as llm_glue_per_k.
- Markdown: headers_per_k; bullet_item_share = list items / (list items + prose paragraphs);
  bullet_word_share = words in list items / all words; bold_per_k = **x** / __x__ spans;
  bold_leadin_share = share of list items that start with a bold span; emoji = pictographic
  characters plus GitHub ":shortcode:"; tables and code_blocks = counts.
- passive_share: share of sentences with a be-verb + past participle (regex estimate, as for the corpus).
  we_per_k: we/our/us/ours; i_per_k: I/me/my/mine ("I" only in capitals).
  nominal_per_k: words of >= 6 letters ending in -tion(s), -sion(s), -ment(s), -ness(es),
  -ity/-ities. mean_word_len: letters per word. ttr500: distinct / total lowercased words over
  the first 500 words (None when the text has fewer than 500 words).
"""
import argparse
import collections
import json
import pathlib
import re
import statistics
import sys
from typing import Optional

# ---------------------------------------------------------------------------------------------
# Word lists. Edit here.
# ---------------------------------------------------------------------------------------------

# Flag words per group and source subgroup. Sources: catalogs of AI-writing tells and word-frequency
# studies of LLM text (references/sources.md), plus lists of intensifiers, hedges, fillers and
# signposts made for this checker. Subgroup names keep the labels of the source lists.
# A trailing "*" is a word-ending wildcard.
FLAG_WORDS: dict[str, dict[str, list[str]]] = {
    "llm_style": {
        "r2b_D1_wikipedia_aivocab": [
            "additionally", "align with", "aligns with", "aligned with", "boasts", "bolster*", "crucial",
            "deep dive", "delv*", "emphasizing", "emphasising", "enduring", "enhance", "enhances",
            "enhanced", "enhancing", "foster*", "garner*", "highlight", "highlights", "highlighted",
            "highlighting", "interplay", "intricate", "intricacies", "landscape", "meticulous*", "pivotal",
            "robust", "showcas*", "tapestry", "testament", "underscor*", "valuable", "vibrant"],
        "r2b_D1_wikipedia_2026": [
            "challenge", "clearer", "dependable", "echoed", "leverag*", "matters", "multifaceted",
            "practical", "prioritiz*", "prioritis*", "quietly", "steady", "universally"],
        "r2b_D1_pew": [
            "essential", "perfectly", "significant", "key idea", "key insight", "key challenge",
            "key component", "key factor", "key role", "key contribution", "key aspect", "key feature",
            "key takeaway", "key difference", "key advantage", "key step", "key element", "key point",
            "key question", "key finding", "key to"],
        "r2b_D1_humanizer": ["actually", "gate", "gated", "gating", "quietly"],
        "r2b_D1_willison": ["bustling", "multifaceted", "seamless", "seamlessly", "commendable",
                            "ever-evolving"],
        "r2b_D1_avoid_tier1": [
            "realm", "paradigm", "paradigms", "embark*", "beacon", "comprehensive", "comprehensively",
            "cutting-edge", "game-changer", "nestled", "thriving", "unpack*", "complexities", "daunting",
            "holistic", "holistically", "actionable", "impactful", "learnings", "thought leader",
            "best practices", "synergy", "keen", "genuinely", "symphony", "embrace*", "load-bearing"],
        "r2b_D1_avoid_tier2": [
            "harness*", "navigat*", "elevat*", "unleash*", "streamlin*", "empower*", "spearhead*",
            "resonat*", "revolutioniz*", "revolutionis*", "facilitat*", "underpin*", "nuanced", "myriad",
            "plethora", "encompass*", "catalyz*", "reimagin*", "galvaniz*", "augment*", "cultivat*",
            "illuminat*", "elucidat*", "juxtapos*", "paradigm-shifting", "transformative", "cornerstone",
            "paramount", "poised", "burgeoning", "nascent", "quintessential", "overarching", "ecosystem"],
        "r2b_D1_avoid_tier3": [
            "innovative", "dynamic", "scalable", "compelling", "unprecedented", "exceptional",
            "sophisticated", "instrumental", "world-class", "best-in-class"],
        "r2b_D1_promotional": [
            "boasts a", "rich", "profound", "exemplif*", "commitment to", "in the heart of",
            "groundbreaking", "renowned", "diverse array"],
        "r2a_W1_style_core": [
            "delv*", "underscor*", "showcas*", "intricate", "meticulous*", "pivotal", "realm", "tapestry",
            "testament", "landscape", "commendable", "noteworthy", "notable", "garner*", "boast", "boasts",
            "surpass*", "groundbreaking", "transformative", "unparalleled", "seamless*", "multifaceted",
            "nuanced", "foster*", "harness*", "leverag*", "bolster*", "elevat*", "unveil*", "unravel*",
            "navigat*", "embark*", "burgeoning", "invaluable", "vibrant", "profound", "palpable",
            "camaraderie", "amidst", "grappl*", "resonat*", "paramount", "interplay", "unlock*", "empower*",
            "streamlin*", "endeavor*", "endeavour*", "embrac*"],
        "r2a_W3_evaluative": [
            "versatile", "fascinating", "intriguing", "insightful", "laudable", "admirable", "lucid",
            "methodically", "thoughtfully", "elegantly", "compellingly", "effortlessly"],
        "r2b_D4_inflation_phrases": [
            "stands as a testament", "serves as a reminder", "a testament to", "plays a crucial role",
            "plays a pivotal role", "plays a vital role", "plays a key role", "marking a pivotal",
            "a key turning point", "watershed moment", "reflects broader", "underscores its importance",
            "highlighting the significance", "setting the stage for", "indelible mark", "deeply rooted",
            "evolving landscape", "rich tapestry", "raising questions about", "contributes to the broader",
            "transformative power", "enduring legacy", "despite these challenges", "faces several challenges",
            "continues to thrive", "challenges remain", "remains to be seen", "only time will tell",
            "the future looks bright", "exciting times ahead", "a step in the right direction",
            "paves the way", "pave the way", "paving the way", "sheds light on", "shed light on",
            "shedding light on", "opens new avenues", "open new avenues", "opens up new avenues",
            "bridges the gap", "bridge the gap", "bridging the gap", "of paramount importance",
            "has the potential to revolutionize", "provide new insights", "provides new insights",
            "valuable insights", "the complex interplay", "powerful reminder", "newfound sense",
            "will define the next era", "something entirely new"],
        # glue: very frequent words; reported separately as llm_glue_per_k
        "glue_r2a_A1_kobak_common": [
            "across", "additionally", "comprehensive", "crucial", "enhancing", "exhibited", "insights",
            "notably", "particularly", "within"],
        "glue_r2a_W2": [
            "significant", "crucial", "additionally", "furthermore", "moreover", "comprehensive", "enhance",
            "potential", "findings", "insights", "notably", "particularly", "within", "across", "highlight",
            "various", "these", "valuable", "capabilities", "effectively", "essential",
            "robust", "ensure", "strategy"],
        # "suggest" and "role" of the source list are left out: a paper hedges an interpretation with
        # "suggests", and "role" is ordinary technical prose; neither marks generated text there.
    },
    "intensifier": {
        "brief_selfpraise": [
            "novel", "significantly", "substantially", "considerably", "dramatically", "drastically",
            "greatly", "vastly", "remarkable", "remarkably", "impressive", "impressively", "powerful",
            "seamless", "seamlessly", "comprehensive", "robust", "state-of-the-art", "state of the art",
            "cutting-edge", "groundbreaking", "unprecedented", "superior", "outstanding", "exceptional",
            "exceptionally", "extremely", "highly", "very", "truly", "incredibly", "effortless",
            "effortlessly", "elegant", "elegantly", "versatile", "compelling", "promising", "excellent",
            "unique", "uniquely", "revolutionary", "game-changing", "massive", "massively", "tremendous",
            "tremendously", "undeniably", "superb", "best-in-class", "world-class", "clearly",
            "strongly", "substantial", "dramatic"],
    },
    "hedge": {
        "e1_stats_hedges_plus": [
            "may", "might", "could", "possibly", "perhaps", "likely", "unlikely", "suggest", "suggests",
            "appear", "appears", "seem", "seems", "somewhat", "relatively", "approximately", "roughly",
            "partly", "partially", "to some extent", "in general", "typically", "often", "usually",
            "arguably", "presumably", "potentially", "generally", "tend to", "tends to",
            "it is possible that", "we believe", "we hypothesize", "we hypothesise"],
    },
    "filler": {
        "brief_filler_phrases": [
            "it is worth noting", "it's worth noting", "worth noting", "it is important to note",
            "it's important to note", "it should be noted", "it is worth mentioning", "needless to say",
            "it goes without saying", "in order to", "due to the fact that", "the fact that", "in terms of",
            "a wide range of", "a wide variety of", "a variety of", "a number of", "a plethora of",
            "a myriad of", "plays a crucial role", "plays an important role", "plays a key role",
            "plays a vital role", "plays a significant role", "when it comes to", "at the end of the day",
            "first and foremost", "as a matter of fact", "in today's", "in the realm of",
            "in the context of", "with respect to", "with regard to", "serves as", "stands as", "acts as a",
            "at its core", "the power of", "in light of", "the ability to", "is able to", "are able to",
            "on a daily basis", "for all intents and purposes", "in the field of", "in the domain of"],
    },
    "signpost": {
        "brief_meta": [
            "in this section", "in this paper", "in this work", "in this article", "in this post",
            "in this guide", "in this report", "in this document", "let's", "let us", "here's", "here is",
            "here are", "below we", "below, we", "as shown below", "as follows", "we now", "next, we",
            "in the next section", "in the following", "to summarize", "to summarise", "in summary",
            "in conclusion", "to conclude"],
        "r2b_D3_staging": [
            "here's the thing", "here's what you need to know", "here's the kicker",
            "here's where it gets interesting", "here's what most people miss", "here's the deal",
            "here's the twist", "let's dive in", "let's break this down", "let's unpack", "let's explore",
            "without further ado", "the truth is", "the reality is", "it turns out", "turns out",
            "let me be clear", "in an era where", "as technology continues to evolve", "in a world where",
            "imagine a world", "think of it as", "picture this", "plot twist", "real talk",
            "let that sink in", "read that again", "full stop", "make no mistake", "this matters",
            "that distinction matters", "that's the whole point", "that's not nothing", "sit with that",
            "worth naming", "deserves a moment", "and that's okay", "think about it", "honest caveat",
            "the honest answer", "to be fully transparent", "i want to be upfront", "i'll be honest",
            "let's be honest", "i won't pretend", "to be clear", "don't get me wrong", "i'm not saying",
            "this is the interesting part", "the trap is", "is doing a lot of work", "earns its keep",
            "it's worth stating plainly"],
        "r2b_D2_chat_residue": [
            "i hope this helps", "you're absolutely right", "would you like", "is there anything else",
            "let me know", "great question", "excellent point", "want me to", "should i continue",
            "feel free to", "i'd be happy to", "here's a breakdown", "as an ai", "as of my last",
            "i'm happy to", "certainly!", "of course!", "absolutely!"],
    },
    "claude": {
        "r2b_F1_F2_salience": [
            "it's not just", "isn't just", "this matters", "that matters", "matters more",
            "here's the part", "the whole point", "deserves a moment", "worth internalising",
            "worth internalizing", "worth stating plainly"],
        "r2b_F3_honesty": ["honest caveat", "the honest answer", "honest framing", "flagged honestly",
                           "to be fully transparent", "honestly"],
        "r2b_F4_metaphor": [
            "load-bearing", "earns its keep", "earns its place", "carry the argument",
            "carries the argument", "doing a lot of work", "a dial worth turning", "the unlock",
            "the lever", "the trap is", "smoking gun", "sit with that", "wedged", "dodged"],
        "r2b_F5_verdict": ["genuinely", "crucially", "full stop", "the single most important"],
        "r2b_F6_jargon": ["hand-waving", "reflexive hedging", "oracle", "constellation", "prose"],
        "r2b_F7_arrow": ["→"],
        "r2b_F9_delta": ["what changed", "what holds up", "does not survive contact",
                         "the prior runs the other way", "retracted"],
        "r2b_F10_F11_chat": ["you're absolutely right", "here's where i'd push back", "push back",
                             "hold the line", "can help you", "is especially helpful"],
    },
}

CONNECTIVES: dict[str, list[str]] = {
    "additive": ["moreover", "furthermore", "additionally", "in addition", "also,", "besides",
                 "likewise", "similarly", "further,"],
    "contrastive": ["however", "nevertheless", "nonetheless", "in contrast", "by contrast",
                    "on the other hand", "on the contrary", "conversely", "yet", "still,", "instead,",
                    "that said", "but"],
    "causal": ["thus", "hence", "therefore", "consequently", "as a result", "accordingly", "so,",
               "to this end", "for this reason"],
    "emphasis": ["notably", "importantly", "crucially", "indeed", "interestingly", "specifically",
                 "in particular", "significantly,", "remarkably", "critically,", "fundamentally,",
                 "essentially,", "clearly,", "in fact", "of course", "surprisingly", "strikingly"],
    "summary": ["overall", "ultimately", "in summary", "in conclusion", "to summarize", "to summarise",
                "to sum up", "in short", "all in all", "taken together", "in sum"],
}

# Discourse markers counted anywhere in a sentence (connective_any_per_k); the list of the
# exemplar-corpus analysis, kept as is so that the band and the corpus rates stay comparable.
CONNECTIVES_ANY = ["however", "moreover", "furthermore", "in addition", "additionally", "in particular",
                   "to this end", "in contrast", "indeed", "hence", "thus", "therefore", "consequently",
                   "notably", "instead", "whereas", "similarly", "nevertheless", "nonetheless",
                   "on the other hand", "as a result", "for example", "for instance", "in fact", "rather",
                   "overall", "specifically", "importantly", "interestingly"]

ING_STOP = {"during", "including", "according", "regarding", "concerning", "notwithstanding", "following",
            "thing", "nothing", "something", "anything", "everything", "string", "strings", "spring",
            "morning", "evening", "ceiling", "sibling", "pudding", "king", "ring", "wing", "bring",
            "assuming", "excluding", "pending", "remaining", "corresponding", "starting"}
SUBJECT_PRONOUNS = {"we", "they", "it", "he", "she", "i", "you", "there", "which", "who", "this", "these",
                    "those", "that", "one"}
INTRO_WORDS = {"in", "for", "however", "thus", "to", "as", "on", "at", "with", "by", "unlike", "like",
               "since", "although", "while", "when", "if", "because", "after", "before", "here", "first",
               "second", "third", "finally", "moreover", "furthermore", "additionally", "overall",
               "specifically", "notably", "instead", "similarly", "consequently", "therefore", "hence",
               "indeed", "recently", "typically", "currently", "today", "eg", "ie", "also", "then",
               "next", "lastly", "importantly", "interestingly", "again", "so", "yet", "but", "and",
               "or", "namely", "including", "such", "especially", "particularly", "usually", "often"}
OPENING_ADVERBS = {"but", "and", "or", "so", "yet", "also", "then", "thus", "hence", "however", "moreover",
                   "furthermore", "additionally", "overall", "specifically", "notably", "instead", "similarly",
                   "consequently", "therefore", "indeed", "finally", "first", "second", "third", "lastly",
                   "next", "again", "importantly", "interestingly", "recently", "typically", "currently",
                   "today", "usually", "often", "especially", "particularly", "namely", "here"}
LIST_STARTER_STOP = {"while", "whereas", "including", "which", "that", "where", "when", "because", "since",
                     "although", "though", "if", "so", "but", "no", "not", "never", "also", "then", "thus",
                     "hence", "therefore", "respectively", "eg", "ie", "version", "even", "especially",
                     "particularly", "such", "like", "unlike", "as", "of", "than", "whose", "who", "what"}
BE_MODAL = {"is", "are", "was", "were", "has", "have", "had", "can", "will", "would", "could"}  # not as a middle item
REVEAL_NOUNS = (r"result|results|answer|catch|kicker|twist|point|problem|reason|fix|truth|takeaway|upshot|"
                r"lesson|trick|idea|key|verdict|bottom line|short version|difference|surprise|cause|"
                r"culprit|good news|bad news|thing|irony|outcome|punchline|secret|insight")

ABBREVIATIONS = ["e.g.", "i.e.", "et al.", "Fig.", "Figs.", "fig.", "Eq.", "Eqs.", "eq.", "Sec.", "Secs.",
                 "Tab.", "vs.", "cf.", "Cf.", "c.f.", "resp.", "approx.", "w.r.t.", "No.", "Ref.", "Refs.",
                 "Dr.", "Mr.", "St.", "ca.", "Prof.", "Ch.", "Sect.", "Eqn.", "eqn.", "Alg.", "etc.)"]
# Words after whose full stop a lowercase word does not start a new sentence. Kept apart from
# ABBREVIATIONS because "etc. The" does end a sentence.
NO_LOWER_SPLIT_AFTER = {"etc", "vs", "viz", "cf", "incl", "esp", "approx", "resp", "sec", "secs", "min",
                        "max", "vol", "pp", "no", "nos", "fig", "figs", "eq", "eqs", "eqn", "al", "ca",
                        "ref", "refs", "tab", "sect", "alg", "ch", "dr", "mr", "st", "prof", "wrt", "dept",
                        "et", "sup", "supp", "mat", "comp"}
PARTICIPLE = (r"(?:\w+ed|known|shown|seen|given|taken|made|done|found|built|chosen|drawn|written|held|set|"
              r"run|put|kept|left|brought|thought|meant|sent|spent|lost|caught|taught|sought|split|fed|led|"
              r"read|won|cut|broken|spoken|hidden|driven|grown|thrown|worn|born|borne|begun|struck|stuck|"
              r"spun|bound|proven|understood|chosen|undertaken|overcome|withdrawn|forgotten|got|gotten)")
PASSIVE = re.compile(r"\b(?:is|are|was|were|be|been|being)\s+(?:\w+ly\s+|not\s+)?" + PARTICIPLE + r"\b",
                     re.IGNORECASE)
WORD = re.compile(r"[A-Za-z0-9À-ÿ][A-Za-z0-9À-ÿ'’\-]*")
EMOJI = re.compile("[\U0001F000-\U0001FAFF☀-➿⭐⭕✅❌✨]")
SHORTCODE = re.compile(r"(?<![\w:]):[a-z0-9_+\-]{2,30}:(?![\w:])")
LIST_ITEM = re.compile(r"^\s{0,6}(?:[-*+]|\d{1,3}[.)])\s+(.*)$")
TABLE_SEP = re.compile(r"^\s*\|?\s*:?-{2,}:?\s*(?:\|\s*:?-{2,}:?\s*)*\|?\s*$")

# ---------------------------------------------------------------------------------------------
# Markdown parsing and cleaning
# ---------------------------------------------------------------------------------------------


def strip_inline(text: str) -> str:
    """Inline cleaning of one block: code, math, links, URLs, HTML, emphasis markers, citations."""
    text = re.sub(r"`[^`\n]+`", " CODE ", text)
    text = re.sub(r"\\\((.+?)\\\)", " MATH ", text)
    text = re.sub(r"(?<![\\$\w])\$(?=[^\s$])([^$\n]{1,200}?)(?<=[^\s\\$])\$(?![\w$])", " MATH ", text)
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"\[([^\]]+)\]\[[^\]]*\]", r"\1", text)
    text = re.sub(r"<(?:https?|ftp)://[^>]+>", " ", text)
    text = re.sub(r"https?://\S+|www\.\S+", " ", text)
    text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"(\*\*|__)(?=\S)(.+?)(?<=\S)\1", r"\2", text)
    text = re.sub(r"(?<![\w*])\*(?=\S)([^*\n]+?)(?<=\S)\*(?![\w*])", r"\1", text)
    text = re.sub(r"(?<![\w_])_(?=\S)([^_\n]+?)(?<=\S)_(?![\w_])", r"\1", text)
    text = re.sub(r"\s?\[[\d,\s–\-]+\]", "", text)
    text = re.sub(r"\s?\([^()]*\b(?:19|20)\d\d[a-z]?\)", "", text)
    text = text.replace("¶", " ")
    return re.sub(r"[ \t]+", " ", text).strip()


def parse_blocks(raw: str) -> tuple[list[tuple[str, str]], dict]:
    """Split text into blocks [(kind, raw_text)] with kind in heading/para/item; also count markup.

    Returns the blocks (inline markup not yet removed) and counts of headers, tables, code blocks,
    images and markdown-only features measured on raw text.
    """
    raw = raw.replace("\r\n", "\n").replace("\f", "\n")
    raw = re.sub(r"<!--.*?-->", " ", raw, flags=re.S)
    counts = {"code_blocks": 0, "tables": 0, "headers": 0}
    raw, n_display = re.subn(r"\$\$.*?\$\$|\\\[.*?\\\]|\\begin\{(equation|align|eqnarray)\*?\}.*?\\end\{\1\*?\}",
                             "\n", raw, flags=re.S)
    lines = raw.split("\n")
    blocks: list[tuple[str, str]] = []
    current: Optional[list] = None  # [kind, [lines]]

    def flush() -> None:
        nonlocal current
        if current and any(part.strip() for part in current[1]):
            blocks.append((current[0], " ".join(part.strip() for part in current[1])))
        current = None

    i = 0
    in_fence: Optional[str] = None
    previous_blank = True
    while i < len(lines):
        line = lines[i]
        stripped = line.strip()
        if in_fence:
            if stripped.startswith(in_fence):
                in_fence = None
            i += 1
            continue
        fence = re.match(r"^\s*(```+|~~~+)", line)
        if fence:
            flush()
            in_fence = fence.group(1)[:3]
            counts["code_blocks"] += 1
            i += 1
            continue
        if not stripped:
            flush()
            previous_blank = True
            i += 1
            continue
        last_kind = blocks[-1][0] if blocks else None
        if re.match(r"^(?: {4}|\t)", line) and previous_blank and current is None and last_kind != "item":
            counts["code_blocks"] += 1
            while i < len(lines) and (re.match(r"^(?: {4}|\t)", lines[i]) or not lines[i].strip()):
                i += 1
            previous_blank = True
            continue
        if "|" in line and i + 1 < len(lines) and TABLE_SEP.match(lines[i + 1]):
            flush()
            counts["tables"] += 1
            i += 2
            while i < len(lines) and "|" in lines[i] and lines[i].strip():
                i += 1
            previous_blank = False
            continue
        if re.match(r"^\s{0,3}\[[^\]]+\]:\s*\S+", line):
            flush()
            i += 1
            continue
        heading = re.match(r"^\s{0,3}#{1,6}\s+(.*)$", line)
        if heading:
            flush()
            blocks.append(("heading", heading.group(1)))
            counts["headers"] += 1
            i += 1
            previous_blank = False
            continue
        if (i + 1 < len(lines) and re.match(r"^\s{0,3}(=+|-+)\s*$", lines[i + 1])
                and not LIST_ITEM.match(line) and (current is None or len(current[1]) == 0)):
            flush()
            blocks.append(("heading", stripped))
            counts["headers"] += 1
            i += 2
            previous_blank = False
            continue
        if re.match(r"^\s{0,3}([-*_])(\s*\1){2,}\s*$", line):  # horizontal rule
            flush()
            i += 1
            continue
        item = LIST_ITEM.match(line)
        if item:
            flush()
            current = ["item", [item.group(1)]]
            i += 1
            previous_blank = False
            continue
        text = re.sub(r"^\s*>\s?", "", line)
        if current is None:
            current = ["para", [text]]
        else:
            current[1].append(text)
        previous_blank = False
        i += 1
    flush()
    counts["display_math"] = n_display
    return blocks, counts


# Only after a full stop: a lowercase word after "?" or "!" was almost always inside one sentence
# ("(what next? and why)", "Do I need to configure anything? the answer is").
LOWER_BOUNDARY = re.compile(r"(?<=\.)[\"”’)]?\s+(?=[a-z])")


def lower_split_allowed(before: str) -> bool:
    """True if a lowercase word after `before` (text ending in a full stop) starts a sentence."""
    if re.search(r"[.…]\s?\.$", before):
        return False  # an ellipsis ("...", ". . .") continues the sentence
    last = before.split()[-1].replace("<DOT>", ".") if before.split() else ""
    core = re.sub(r"^[\"“(\[]+|[.!?\"”’)\]]+$", "", last)
    segment = core.split(".")[-1]
    if len(segment) == 1 and segment.isalpha():
        return False  # initials, "U.S.", "Ph.D.", "a.k.a."
    return not (segment.isdigit() or segment.lower() in NO_LOWER_SPLIT_AFTER)


def split_sentences(text: str) -> list[str]:
    """Split on . ! ? followed by space and a capital (corpus rule), or by a lowercase sentence start.

    Abbreviations and initials are protected; see lower_split_allowed for the lowercase case.
    """
    protected = text
    for abbr in ABBREVIATIONS:
        protected = protected.replace(abbr, abbr.replace(".", "<DOT>"))
    protected = re.sub(r"\b([A-Z])\.(?=\s?[A-Z]\.)", r"\1<DOT>", protected)
    parts = []
    for part in re.split(r"(?<=[.!?])[\"”’)]?\s+(?=[A-Z(\[“\"])", protected):
        start = 0
        for match in LOWER_BOUNDARY.finditer(part):
            if lower_split_allowed(part[start:match.start()]):
                parts.append(part[start:match.start()])
                start = match.end()
        parts.append(part[start:])
    return [p.replace("<DOT>", ".").strip() for p in parts if p.strip()]


def words_of(text: str) -> list[str]:
    """Word tokens as for the reference corpus."""
    return WORD.findall(text)


# ---------------------------------------------------------------------------------------------
# Detectors
# ---------------------------------------------------------------------------------------------

PART_TAIL = re.compile(r",\s+(?:(?:thereby|thus|while|further|also|ultimately|effectively|significantly|"
                       r"potentially|greatly|directly)\s+)?([a-z]+ing)(?![\w\-])")
MAIN_CLAUSE_AFTER = re.compile(r",\s+(?:we|they|it|this|these|the|our|he|she|i|you|there|which|a|an)\b",
                               re.IGNORECASE)
FINITE_VERB = re.compile(r"\b(?:is|are|was|were|has|have|had|can|could|will|would|may|might|should|must|"
                         r"does|do|did)\b", re.IGNORECASE)
PREPOSITIONS = {"even", "despite", "given", "without", "during", "using", "through", "from", "upon", "within",
                "beyond", "under", "over", "among", "across", "against", "between", "into", "about"}


def participle_tail(sentence: str) -> Optional[str]:
    """Return the -ing word if the sentence ends in a trailing participle clause, else None."""
    for match in PART_TAIL.finditer(sentence):
        word = match.group(1)
        if word in ING_STOP or len(word) < 5:
            continue
        before = sentence[:match.start()]
        previous = re.findall(r"[A-Za-z]+", before)
        if len(previous) < 4 or previous[-1].lower().endswith("ing"):
            continue  # no main clause before the comma, or a list of gerunds
        if (previous[0].lower() in INTRO_WORDS | PREPOSITIONS and not MAIN_CLAUSE_AFTER.search(before)
                and not FINITE_VERB.search(before)):
            continue  # only an opening phrase before the comma ("Even with X, adding Y outperforms Z")
        rest = sentence[match.end():]
        if (re.match(r"(?:,?\s+[\w\-]+){0,3},?\s+(?:and|or)\b", rest) or re.match(r"\s*,", rest)
                or re.search(r",?\s+(?:and|or)\s+[a-z]+ing\b", rest)
                or re.match(r"(?:\s+[\w\-]+){1,6},\s+(?:and|or)\s+(?![a-z]+ing\b)", rest)):
            continue  # a list item ("limbs, missing details, or ..."), or a list of gerund phrases
        if re.search(r",\s+(?:is|are|was|were|has|have|can|will|may)\b", rest):
            continue  # an appositive inside the subject ("the features, representing X, are ...")
        if re.match(r"\s*(?:[\w'’\-]+\s+){0,3}(?:is|are|was|were|has|have|had|can|could|will|would|may|might|"
                    r"should|must|does|do|did|remains|becomes)\b", rest):
            continue  # the -ing word heads the subject of a new clause ("..., learning alone is ...")
        if re.search(r"[;:]", rest) or MAIN_CLAUSE_AFTER.search(rest):
            continue
        return word
    return None


def build_connective_regex() -> list[tuple[str, re.Pattern]]:
    """One start-of-sentence regex per connective group."""
    out = []
    for group, entries in CONNECTIVES.items():
        alternatives = []
        for entry in entries:
            if entry.endswith(","):
                alternatives.append(re.escape(entry[:-1]) + r",")
            else:
                alternatives.append(re.escape(entry) + r"(?=[,\s])")
        out.append((group, re.compile(r"^[\"“(\[]?(?:" + "|".join(alternatives) + ")", re.IGNORECASE)))
    return out


CONNECTIVE_RES = build_connective_regex()
CONNECTIVE_ANY_RE = re.compile(r"(?<![\w-])(?:" + "|".join(re.escape(c) for c in CONNECTIVES_ANY) + r")(?![\w-])")


def connective_group(sentence: str) -> Optional[str]:
    """Group name of the connective that starts the sentence, or None."""
    for group, pattern in CONNECTIVE_RES:
        if pattern.match(sentence):
            return group
    return None


ITEM = r"[\w'’/\-]+(?: [\w'’/\-]+){0,2}"
LIST_RE = re.compile(rf"(?<![\w'’/\-])(?P<items>{ITEM}(?:, {ITEM})+)(?P<serial>,?) (?:and|or) (?P<last>{ITEM})")


def coordinations(sentence: str) -> list[list[str]]:
    """Lists 'A, B(,) and C' in a sentence (items of 1-3 words); each returned as its item list."""
    text = re.sub(r"\be\.g\.,?", "eg", sentence)
    text = re.sub(r"\bi\.e\.,?", "ie", text)
    found = []
    intro_phrases = {"for example", "for instance", "eg", "ie", "in particular", "in this paper",
                     "in this work", "in addition", "as a result", "in practice", "in contrast"}
    for match in LIST_RE.finditer(text):
        items = match.group("items").split(", ")
        last = match.group("last")
        prefix = text[:match.start()].strip(" \"“(")
        opening = (prefix.split() or items[0].split() or [""])[0].lower()
        # the first item is (part of) a sentence-opening phrase: "In this paper, X, Y and Z"
        if items[0].lower() in intro_phrases:
            items = items[1:]
        elif "," not in prefix and opening in INTRO_WORDS:
            # "But A, B and C": keep A; "In this setting, A, B and C": drop the opening phrase
            if not (opening in OPENING_ADVERBS and not prefix and len(items[0].split()) > 1):
                items = items[1:]
        # a second opening phrase: "For example, during manipulation, the hand and object ..."
        while ("," not in prefix and len(items) >= 2
               and items[0].lower().split()[0] in INTRO_WORDS | PREPOSITIONS
               and items[1].lower().split()[0] != items[0].lower().split()[0]):
            items = items[1:]
        if len(items) < 2:
            continue
        later = items[1:] + [last]
        first_word = items[0].lower().split()[0]
        if any(set(part.lower().split()) & (SUBJECT_PRONOUNS | {"them", "and", "or"}) for part in later):
            continue  # a clause, not a list item
        starts = [part.lower().split()[0] for part in later]
        if any(s in LIST_STARTER_STOP and s != first_word for s in starts):
            continue  # "..., including X and Y", "..., no longer needs ..."
        if any(s in BE_MODAL and s != first_word for s in starts[:-1]):
            continue  # "the features, at each frame, are averaged and pooled"
        if any(re.search(r"(?:ing|ed)$", s) and not re.search(r"(?:ing|ed)$", first_word) for s in starts):
            continue  # "..., resulting in X and Y"
        found.append(items + [last])
    return found


NOT_ONLY = re.compile(r"\bnot only\b[^.?!]{0,200}?\bbut\b", re.IGNORECASE)
NOT_JUST = re.compile(r"\bnot (?:just|merely|simply|only)\b", re.IGNORECASE)
ISNT_ITS = re.compile(
    r"(?:\b(?:is|was|are|were)|['’]s)(?: not|n['’]t)\b[^.;:!?—]{1,80}[.;:—–]\s+(?:it|this|that|they|these|he|she)"
    r"(?:['’]s|['’]re| is| was| are| were)\b"
    r"|\bnot about\b[^.;!?]{1,80}[,;.—–]\s*(?:it['’]s|it is|but) about\b", re.IGNORECASE)
RATHER_MERELY = re.compile(r"\brather than (?:merely|just|simply|only)\b", re.IGNORECASE)
LESS_ABOUT = re.compile(r"\bless about\b[^.?!]{0,120}\bmore about\b|\bless (?:a|an) \w+ than (?:a|an)\b",
                        re.IGNORECASE)
COLON_REVEAL = re.compile(r"^(?:[\w'’]+ ){0,3}(?:" + REVEAL_NOUNS + r")\s?:\s+\S", re.IGNORECASE)
SENTENCE_CONTRAST_TAGS = {"NOT_ONLY", "NOT_JUST", "RATHER_MERELY", "LESS_ABOUT", "COLON_REVEAL"}


def compile_terms(terms: list[str]) -> re.Pattern:
    """One regex for a list of flag terms (whole words, '*' suffix wildcard, literal symbols)."""
    parts = []
    for term in sorted(set(terms), key=len, reverse=True):
        if not re.search(r"[A-Za-z]", term):
            parts.append(re.escape(term))
            continue
        body = re.sub(r"['’]", "['’]", re.escape(term.rstrip("*")))
        body = body.replace(r"\ ", r"\s+")
        tail = r"[\w\-]*" if term.endswith("*") else ""
        ending = "" if term.endswith(("!", "?", ":")) else r"(?![\w\-])"
        parts.append(r"(?<![\w\-])" + body + tail + ending)
    return re.compile("|".join(parts), re.IGNORECASE)


FLAG_RES = {group: {sub: compile_terms(terms) for sub, terms in subs.items()} for group, subs in FLAG_WORDS.items()}
GROUP_RES = {
    group: compile_terms([t for sub, terms in subs.items() if not sub.startswith("glue") for t in terms])
    for group, subs in FLAG_WORDS.items()}
GLUE_RE = compile_terms([t for sub, terms in FLAG_WORDS["llm_style"].items() if sub.startswith("glue")
                         for t in terms])

# ---------------------------------------------------------------------------------------------
# Analysis
# ---------------------------------------------------------------------------------------------


def is_acronym(token: str) -> bool:
    """True for all-capital matches such as dataset names (RICH, KEY), which are not flag words."""
    return len(token) > 2 and token.isupper()


def per_k(count: float, n_words: int) -> float:
    """Count per 1000 words, 2 decimals."""
    return round(1000.0 * count / max(n_words, 1), 2)


def analyse_text(raw: str, name: str = "") -> dict:
    """All metrics for one text. Returns a flat dict of numbers plus '_detail' and '_sentences'."""
    blocks, counts = parse_blocks(raw)
    bold_spans = 0
    bold_leadin = 0
    emoji = len(EMOJI.findall(raw)) + len(SHORTCODE.findall(re.sub(r"```.*?```|`[^`]*`", " ", raw, flags=re.S)))
    images = len(re.findall(r"!\[[^\]]*\]\(|<img\b", raw, flags=re.I))
    text_blocks = []  # (kind, cleaned text)
    for kind, text in blocks:
        if kind == "heading":
            continue
        n_bold = len(re.findall(r"(\*\*|__)(?=\S)(.+?)(?<=\S)\1", re.sub(r"`[^`]*`", " ", text)))
        bold_spans += n_bold
        if kind == "item" and re.match(r"^\s*(\*\*|__)(?=\S).+?(?<=\S)\1", text):
            bold_leadin += 1
        cleaned = strip_inline(text)
        if words_of(cleaned):
            text_blocks.append((kind, cleaned))

    all_sentences = []  # (block index, kind, sentence) including short ones
    for index, (kind, text) in enumerate(text_blocks):
        for sentence in split_sentences(text):
            all_sentences.append((index, kind, sentence))
    sentences = [(b, k, s) for b, k, s in all_sentences if len(words_of(s)) >= 3]
    lengths = [len(words_of(s)) for _, _, s in sentences]
    n_words = sum(len(words_of(t)) for _, t in text_blocks)
    item_words = sum(len(words_of(t)) for k, t in text_blocks if k == "item")
    n_items = sum(1 for k, _ in text_blocks if k == "item")
    para_sentence_counts = collections.Counter(b for b, k, _ in sentences if k == "para")
    para_lengths = list(para_sentence_counts.values())
    plain = " ".join(t for _, t in text_blocks)
    lower = plain.lower()

    run, best_run = 1, 1 if lengths else 0
    for previous, current in zip(lengths, lengths[1:]):
        run = run + 1 if abs(current - previous) <= 3 else 1
        best_run = max(best_run, run)

    tags = []
    participle_count = 0
    connective_counts = collections.Counter()
    triads = 0
    list4 = 0
    family = collections.Counter()
    contrast_hits = []  # (tag, sentence) of the contrast family, for --show
    for b, kind, s in sentences:
        sentence_tags = []
        word = participle_tail(s)
        if word:
            participle_count += 1
            sentence_tags.append(f"PART:{word}")
        group = connective_group(s)
        if group:
            connective_counts[group] += 1
            sentence_tags.append(f"CONN:{group}")
        for items in coordinations(s):
            if len(items) == 3:
                triads += 1
                sentence_tags.append("TRIAD:" + " | ".join(items))
            elif len(items) >= 4:
                list4 += 1
                sentence_tags.append(f"LIST{len(items)}")
        if NOT_ONLY.search(s):
            family["not_only_but"] += 1
            sentence_tags.append("NOT_ONLY")
        elif NOT_JUST.search(s):
            family["not_just"] += 1
            sentence_tags.append("NOT_JUST")
        if RATHER_MERELY.search(s):
            family["rather_than_merely"] += 1
            sentence_tags.append("RATHER_MERELY")
        if LESS_ABOUT.search(s):
            family["less_about"] += 1
            sentence_tags.append("LESS_ABOUT")
        if kind == "para" and COLON_REVEAL.match(s):
            family["colon_reveal"] += 1
            sentence_tags.append("COLON_REVEAL")
        contrast_hits += [(tag, s) for tag in sentence_tags if tag in SENTENCE_CONTRAST_TAGS]
        if PASSIVE.search(s):
            sentence_tags.append("PASSIVE")
        tags.append((s, sentence_tags))
    for _, text in text_blocks:
        family["isnt_its"] += len(ISNT_ITS.findall(text))
    for (b1, _, s1), (b2, _, s2) in zip(all_sentences, all_sentences[1:]):
        if b1 == b2 and s1.rstrip().endswith("?") and len(words_of(s1)) <= 6:
            family["question_answer"] += 1
            contrast_hits.append(("QUESTION_ANSWER", s1 + " " + s2))
    for _, text in text_blocks:
        for match in ISNT_ITS.finditer(text):
            # from the start of the sentence that holds the match, so the writer can find it
            start = max(text.rfind(end, 0, match.start()) for end in (". ", "? ", "! "))
            contrast_hits.append(("ISNT_ITS", text[start + 2 if start >= 0 else 0:]))

    detail = {"flag_subgroups": {}, "flag_top_terms": {}}
    flag_rates = {}
    flag_matches = {}
    for group, subs in FLAG_RES.items():
        detail["flag_subgroups"][group] = {sub: len(rx.findall(plain)) for sub, rx in subs.items()}
        matches = [m.group(0).lower() for m in GROUP_RES[group].finditer(plain) if not is_acronym(m.group(0))]
        detail["flag_top_terms"][group] = collections.Counter(matches).most_common(12)
        flag_matches[f"{group}_per_k"] = collections.Counter(matches)
        flag_rates[f"{group}_per_k"] = per_k(len(matches), n_words)
    glue_matches = [m.group(0).lower() for m in GLUE_RE.finditer(plain) if not is_acronym(m.group(0))]
    detail["flag_top_terms"]["llm_glue"] = collections.Counter(glue_matches).most_common(12)
    flag_matches["llm_glue_per_k"] = collections.Counter(glue_matches)
    flag_rates["llm_glue_per_k"] = per_k(len(glue_matches), n_words)

    first500 = [w.lower() for w in words_of(plain)][:500]
    word_letters = [len(re.sub(r"[^A-Za-zÀ-ÿ]", "", w)) for w in words_of(plain)]
    nominal = [w for w in words_of(lower) if len(w) >= 6
               and re.search(r"(?:tions?|sions?|ments?|ness(?:es)?|ity|ities)$", w)]
    n_sent = len(lengths)
    mean_len = statistics.mean(lengths) if lengths else 0.0
    std_len = statistics.pstdev(lengths) if lengths else 0.0
    colons = len(re.findall(r"(?<!\d):(?!\d)", plain))
    dash_em = plain.count("—")
    dash_en = plain.count(" – ")
    dash_hy = plain.count(" - ") + len(re.findall(r"(?<=\w)--(?=\w)|\s--\s", plain))
    family_total = sum(family.values())

    metrics = {
        "file": name,
        "words": n_words,
        "sentences": n_sent,
        "paragraphs": len(para_lengths),
        "sent_len_mean": round(mean_len, 1),
        "sent_len_median": statistics.median(lengths) if lengths else 0,
        "sent_len_std": round(std_len, 1),
        "sent_len_cv": round(std_len / mean_len, 3) if mean_len else 0.0,
        "share_lt10": round(sum(n < 10 for n in lengths) / n_sent, 3) if n_sent else 0.0,
        "share_gt35": round(sum(n > 35 for n in lengths) / n_sent, 3) if n_sent else 0.0,
        "longest_similar_run": best_run,
        "para_len_mean": round(statistics.mean(para_lengths), 2) if para_lengths else 0.0,
        "para_len_std": round(statistics.pstdev(para_lengths), 2) if para_lengths else 0.0,
        "em_dash_per_k": per_k(dash_em, n_words),
        "en_dash_spaced_per_k": per_k(dash_en, n_words),
        "hyphen_dash_per_k": per_k(dash_hy, n_words),
        "dash_total_per_k": per_k(dash_em + dash_en + dash_hy, n_words),
        "semicolon_per_k": per_k(plain.count(";"), n_words),
        "colon_per_k": per_k(colons, n_words),
        "paren_per_k": per_k(plain.count("("), n_words),
        "question_per_k": per_k(plain.count("?"), n_words),
        "exclamation_per_k": per_k(plain.count("!"), n_words),
        "participle_tail_share": round(participle_count / n_sent, 3) if n_sent else 0.0,
        "connective_start_share": round(sum(connective_counts.values()) / n_sent, 3) if n_sent else 0.0,
        **{f"conn_{g}_per_k": per_k(connective_counts[g], n_words) for g in CONNECTIVES},
        "connective_any_per_k": per_k(len(CONNECTIVE_ANY_RE.findall(lower)), n_words),
        "not_only_but": family["not_only_but"],
        "not_just": family["not_just"],
        "isnt_its": family["isnt_its"],
        "rather_than_merely": family["rather_than_merely"],
        "less_about": family["less_about"],
        "colon_reveal": family["colon_reveal"],
        "question_answer": family["question_answer"],
        "notxy_per_k": per_k(family_total, n_words),
        "triad_per_k": per_k(triads, n_words),
        "list4_per_k": per_k(list4, n_words),
        **flag_rates,
        "headers_per_k": per_k(counts["headers"], n_words),
        "bullet_item_share": round(n_items / max(n_items + len(para_lengths), 1), 3),
        "bullet_word_share": round(item_words / max(n_words, 1), 3),
        "bold_per_k": per_k(bold_spans, n_words),
        "bold_leadin_share": round(bold_leadin / n_items, 3) if n_items else 0.0,
        "emoji": emoji,
        "tables": counts["tables"],
        "code_blocks": counts["code_blocks"],
        "images": images,
        "passive_share": round(sum(bool(PASSIVE.search(s)) for _, _, s in sentences) / n_sent, 3) if n_sent else 0.0,
        "we_per_k": per_k(len(re.findall(r"\b(?:we|our|us|ours)\b", lower)), n_words),
        "i_per_k": per_k(len(re.findall(r"\bI\b", plain)) + len(re.findall(r"\b(?:me|my|mine)\b", lower)), n_words),
        "nominal_per_k": per_k(len(nominal), n_words),
        "mean_word_len": round(statistics.mean(word_letters), 2) if word_letters else 0.0,
        "ttr500": round(len(set(first500)) / 500, 3) if len(first500) >= 500 else None,
    }
    metrics["_detail"] = detail
    metrics["_sentences"] = tags
    metrics["_flag_matches"] = flag_matches
    metrics["_contrast_hits"] = contrast_hits
    return metrics


def analyse_file(path: pathlib.Path) -> dict:
    """Metrics for one file."""
    return analyse_text(path.read_text(encoding="utf-8", errors="replace"), f"{path.parent.name}/{path.name}")


# ---------------------------------------------------------------------------------------------
# Output
# ---------------------------------------------------------------------------------------------

HEADLINE = [("words", "words"), ("sentences", "sent"), ("sent_len_mean", "len"), ("sent_len_cv", "cv"),
            ("share_lt10", "<10"), ("share_gt35", ">35"), ("longest_similar_run", "run"),
            ("dash_total_per_k", "dash/k"), ("semicolon_per_k", ";/k"), ("participle_tail_share", "part"),
            ("connective_start_share", "conn"), ("notxy_per_k", "notxy/k"), ("triad_per_k", "tri/k"),
            ("llm_style_per_k", "llm/k"), ("intensifier_per_k", "int/k"), ("bullet_item_share", "bul"),
            ("bold_per_k", "bold/k")]


CONTRAST_COUNTS = {"not_only_but", "not_just", "isnt_its", "rather_than_merely", "less_about"}
ONE_SIDED_FLAGS = {"llm_style_per_k", "llm_glue_per_k", "intensifier_per_k", "filler_per_k", "signpost_per_k",
                   "claude_per_k", "notxy_per_k", "colon_reveal", "question_answer"}
ONE_SIDED = ONE_SIDED_FLAGS | CONTRAST_COUNTS
TALLY_EXCLUDE = {"words", "sentences", "paragraphs"} | CONTRAST_COUNTS
PAPER_UNMEASURED = ("headers_per_k", "bullet_item_share", "bullet_word_share", "bold_per_k", "bold_leadin_share",
                    "emoji", "tables", "code_blocks", "images")
SHORT_TEXT_WORDS = 300


def metric_names(result: dict) -> list[str]:
    """Numeric metric keys in display order."""
    return [k for k in result if k != "file" and not k.startswith("_")]


def mark(value, rng: Optional[dict], one_sided: bool = False) -> str:
    """'.', '<' or '>' for a value against a {p10, p90} range; '' when not comparable.

    A one-sided metric is never marked '<'.
    """
    if rng is None or value is None or rng.get("p10") is None:
        return ""
    if value < rng["p10"] and not one_sided:
        return "<"
    if value > rng["p90"]:
        return ">"
    return "."


def tally_line(result: dict, ranges: dict) -> str:
    """'N of M two-sided metrics outside ...; K one-sided flags' for one file."""
    two_sided = [mark(result[n], ranges.get(n)) for n in metric_names(result)
                 if n not in TALLY_EXCLUDE and n not in ONE_SIDED]
    flags = [n for n in metric_names(result) if n in ONE_SIDED_FLAGS and mark(result[n], ranges.get(n), True) == ">"]
    line = (f"{result['file']}: {sum(m in ('<', '>') for m in two_sided)} of {sum(m != '' for m in two_sided)} "
            f"two-sided metrics outside the human 10th-90th percentile band; {len(flags)} one-sided flags")
    return line + (f" ({', '.join(flags)})" if flags else "")


def fmt(value) -> str:
    """Compact number formatting."""
    if value is None:
        return "-"
    if isinstance(value, float):
        return f"{value:.3g}" if abs(value) < 1 else f"{value:.1f}"
    return str(value)


def headline_table(results: list[dict]) -> str:
    """One row per file with the headline metrics."""
    header = ["file"] + [short for _, short in HEADLINE]
    rows = [[r["file"][:28]] + [fmt(r[key]) for key, _ in HEADLINE] for r in results]
    widths = [max(len(str(x)) for x in col) for col in zip(header, *rows)]
    lines = ["  ".join(str(x).ljust(w) for x, w in zip(header, widths))]
    lines += ["  ".join(str(x).ljust(w) for x, w in zip(row, widths)) for row in rows]
    return "\n".join(lines)


def full_table(results: list[dict], ranges: Optional[dict], unmarked: list[bool]) -> str:
    """One row per metric, one column per file; with ranges, a human p10-p90 column and marks.

    Files flagged in `unmarked` (too short for the genre) show counts without marks and no tally.
    """
    names = metric_names(results[0])
    header = ["metric"] + (["human p10-p90 (median)"] if ranges else []) + [r["file"][:22] for r in results]
    rows = []
    for name in names:
        rng = ranges.get(name) if ranges else None
        row = [name + (" (1-sided)" if ranges and name in ONE_SIDED else "")]
        if ranges:
            row.append(f"{fmt(rng['p10'])}-{fmt(rng['p90'])} ({fmt(rng['median'])})" if rng and rng.get("p10") is not None else "-")
        row += [(fmt(r[name]) + " " + ("" if skip else mark(r[name], rng, name in ONE_SIDED))).strip()
                for r, skip in zip(results, unmarked)]
        rows.append(row)
    widths = [max(len(str(x)) for x in col) for col in zip(header, *rows)]
    lines = ["  ".join(str(x).ljust(w) for x, w in zip(header, widths))]
    lines += ["  ".join(str(x).ljust(w) for x, w in zip(row, widths)) for row in rows]
    if ranges:
        lines += [""] + [tally_line(r, ranges) for r, skip in zip(results, unmarked) if not skip]
    return "\n".join(lines)


SHOW_WORDS = 12
SHOW_SENTENCE_METRICS = {"participle_tail_share": ("PART:",), "triad_per_k": ("TRIAD:",)}
CONTRAST_METRICS = ("notxy_per_k", "colon_reveal", "question_answer")


def first_words(sentence: str) -> str:
    """The first SHOW_WORDS words of a sentence, with '...' when it is longer."""
    parts = sentence.split()
    return " ".join(parts[:SHOW_WORDS]) + (" ..." if len(parts) > SHOW_WORDS else "")


def show_marks(result: dict, ranges: dict) -> str:
    """What lies behind each '>' mark of one file: matched flag words, or matched sentences."""
    lines = [f"--- behind the '>' marks: {result['file']}"]
    for name, counter in result["_flag_matches"].items():
        if mark(result[name], ranges.get(name), name in ONE_SIDED) == ">":
            words = ", ".join(f"{word} {count}" for word, count in counter.most_common())
            lines.append(f"{name} {fmt(result[name])} >: {words}")
    for name, prefixes in SHOW_SENTENCE_METRICS.items():
        if mark(result[name], ranges.get(name)) == ">":
            lines.append(f"{name} {fmt(result[name])} >:")
            lines += [f"  {tag}  \"{first_words(sentence)}\"" for sentence, tags in result["_sentences"]
                      for tag in tags if tag.startswith(prefixes)]
    if any(mark(result[n], ranges.get(n), True) == ">" for n in CONTRAST_METRICS):
        lines.append(f"contrast family (notxy_per_k {fmt(result['notxy_per_k'])}) >:")
        lines += [f"  {tag}  \"{first_words(sentence)}\"" for tag, sentence in result["_contrast_hits"]]
    if len(lines) == 1:
        lines.append("no '>' mark on a flag-word group, a trailing ', -ing' clause, a triad or the contrast family")
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("files", nargs="+", type=pathlib.Path)
    parser.add_argument("--json", action="store_true", help="print JSON instead of tables")
    parser.add_argument("--full", action="store_true", help="also print every metric (one row per metric)")
    parser.add_argument("--ranges", type=pathlib.Path,
                        help="human_ranges.json (default with --genre: the file next to this script)")
    parser.add_argument("--genre", help="genre key in the ranges file (paper, paper_body, paper_body_500, readme)")
    parser.add_argument("--sentences", action="store_true", help="print every sentence with detector tags")
    parser.add_argument("--show", action="store_true",
                        help="with --genre: print the matched words or sentences behind each '>' mark")
    args = parser.parse_args()
    if args.show and not (args.genre or args.ranges):
        sys.exit("--show needs --genre: it explains the '>' marks against a human range")
    if args.genre and not args.ranges:
        args.ranges = pathlib.Path(__file__).resolve().with_name("human_ranges.json")
    if args.ranges and not args.genre:
        args.genre = "paper"
    results = [analyse_file(f) for f in args.files]
    ranges = None
    if args.ranges:
        data = json.loads(args.ranges.read_text())
        if args.genre not in data["genres"]:
            sys.exit(f"genre {args.genre!r} not in {args.ranges}; have {sorted(data['genres'])}")
        ranges = data["genres"][args.genre]["metrics"]
    unmarked = [bool(ranges) and args.genre.startswith("paper") and r["words"] < SHORT_TEXT_WORDS for r in results]
    notes = [f"note: {r['file']} has {r['words']} words; the {args.genre} bands do not apply to a text this short "
             f"(an abstract alone), so its counts are shown without marks" for r, skip in zip(results, unmarked) if skip]
    if args.json:
        out = []
        for r, skip in zip(results, unmarked):
            item = {k: v for k, v in r.items() if k not in ("_sentences", "_flag_matches", "_contrast_hits")}
            if ranges and skip:
                item["_note"] = f"under {SHORT_TEXT_WORDS} words: no range marks for genre {args.genre}"
            elif ranges:
                item["_range_marks"] = {n: mark(r[n], ranges.get(n), n in ONE_SIDED) for n in metric_names(r)}
            out.append(item)
        print(json.dumps(out, indent=1, ensure_ascii=False))
        return
    if args.sentences:
        for r in results:
            print(f"=== {r['file']}")
            for sentence, tags in r["_sentences"]:
                print(f"[{len(words_of(sentence)):>3}] {sentence}" + (f"   <<{', '.join(tags)}>>" if tags else ""))
        return
    print(headline_table(results))
    if args.full or ranges:
        print()
        print(full_table(results, ranges, unmarked))
    for note in notes:
        print(note)
    if args.show:
        for r, skip in zip(results, unmarked):
            print()
            print(f"--- {r['file']}: too short for marks, nothing to show" if skip else show_marks(r, ranges))


if __name__ == "__main__":
    main()
