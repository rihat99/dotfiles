"""List word sequences that a text shares with reference texts (copied wording).

Usage (Python 3 standard library only):
    python3 overlap.py TEXT REFERENCE [REFERENCE ...] [--n 8]

Prints every run of n or more consecutive words (default 8) that occurs both in TEXT and in a
REFERENCE, longest first, with the reference file name. Two uses only:
- TEXT against an exemplar file: a verbatim excerpt is a model of form, and a long run of its words
  in new text is a copied model sentence.
- Public prose against its notes or fact sheet: a hit is a place to look. Rewrite it only when the
  sentence was lifted as prose (argument, description, framing). A plain statement of fact, a
  definition, a standard technical statement, a name or a number may match its source exactly.
Not for internal text, where exact reuse of metric definitions, log lines and identifiers is right.

Matching: lowercase, words = runs of [a-z0-9] (so punctuation and case do not matter and
"super-resolution" is two words). Before matching, both texts lose HTML comments, fenced and
indented code blocks, inline code spans and URLs: commands and links are facts, not prose.
Tokens that are numbers, timestamps, paths, command-line flags or code (see not_prose) must still
match but do not count toward the length of a run. Stock academic phrases (STOCK_PHRASES) are
exempt: a run is listed only if it still has n consecutive counted words outside every stock
phrase. Edit STOCK_PHRASES to add a phrase.
"""
import argparse
import pathlib
import re

# Phrases any paper may share with any other; a shared run made only of these is not copying.
STOCK_PHRASES = (
    "in this paper we show that",
    "in this paper we propose",
    "in this paper we present",
    "in this work we show that",
    "to the best of our knowledge",
    "the rest of the paper is organized as follows",
    "the rest of this paper is organized as follows",
    "is beyond the scope of this paper",
    "as shown in table",
    "as shown in figure",
    "on the other hand",
    "state of the art",
    "with respect to the",
    "we would like to thank",
)
DEFAULT_N = 8
FILE_SUFFIX = r"\.(?:py|md|json|ya?ml|txt|sh|pt|pth|ckpt|log|csv|cfg|toml|ini|cpp|cu|h|js|ts|html|npz|pkl)"


def clean(text: str) -> str:
    """Drop parts that are facts by nature (code, URLs, comments)."""
    text = re.sub(r"<!--.*?-->", " ", text, flags=re.S)
    text = re.sub(r"```.*?```", " ", text, flags=re.S)
    text = re.sub(r"(?m)^(?: {4}|\t).*$", " ", text)  # indented code blocks
    text = re.sub(r"`[^`\n]*`", " ", text)
    text = re.sub(r"https?://\S+|www\.\S+", " ", text)
    return text


def not_prose(raw: str) -> bool:
    """True for a whitespace token that is a number, timestamp, path, flag or code, not a prose word."""
    core = raw.strip("\"'“”‘’()[]{}<>,;!?*")
    core = re.sub(r"[.:]+$", "", core)
    if re.fullmatch(r"[+\-−±~≈]?\d[\d.,:/\-–×xe]*(?:%|°|²|[a-z]{1,3})?", core):
        return True  # 81.2, 1e-4, 08:08:05, 2026-11-18, 12%, 3x, 40k, 5ms
    if re.match(r"(?:/|~/|\./|\.\./|[A-Za-z]:\\)", core) or core.count("/") >= 2 or re.search(FILE_SUFFIX + "$", core):
        return True  # a path or a file name
    if re.fullmatch(r"--?[A-Za-z][\w\-]*(?:=\S*)?", core):
        return True  # a command-line flag
    return bool(re.search(r"_|\(\)|=|::|->", core) or re.fullmatch(r"[A-Za-z_]\w+(?:\.\w{2,})+", core))


def tokens(text: str) -> tuple[list[str], list[bool]]:
    """Lowercase word tokens of a cleaned text, and for each whether it counts toward a run."""
    words, counts = [], []
    for raw in clean(text).split():
        parts = re.findall(r"[a-z0-9]+", raw.lower())
        words += parts
        counts += [not not_prose(raw)] * len(parts)
    return words, counts


def stock_mask(words: list[str]) -> list[bool]:
    """True at every position covered by a stock phrase."""
    mask = [False] * len(words)
    for phrase in STOCK_PHRASES:
        parts = phrase.split()
        for i in range(len(words) - len(parts) + 1):
            if words[i:i + len(parts)] == parts:
                mask[i:i + len(parts)] = [True] * len(parts)
    return mask


def has_free_run(mask: list[bool], counts: list[bool], start: int, length: int, n: int) -> bool:
    """True if start..start+length holds n counted words in a row outside stock phrases.

    A token that does not count (a number, a path) is skipped; a stock phrase breaks the row.
    """
    run = 0
    for covered, counted in zip(mask[start:start + length], counts[start:start + length]):
        if covered:
            run = 0
        elif counted:
            run += 1
        if run >= n:
            return True
    return False


def shared_runs(text: list[str], reference: list[str], n: int) -> list[tuple[int, int]]:
    """Maximal shared runs as (start in text, length in tokens), each of length >= n."""
    index: dict[tuple[str, ...], list[int]] = {}
    for j in range(len(reference) - n + 1):
        index.setdefault(tuple(reference[j:j + n]), []).append(j)
    runs = []
    covered_until = 0
    for i in range(len(text) - n + 1):
        best = 0
        for j in index.get(tuple(text[i:i + n]), []):
            length = n
            while i + length < len(text) and j + length < len(reference) and text[i + length] == reference[j + length]:
                length += 1
            best = max(best, length)
        if best and i + best > covered_until:
            runs.append((i, best))
            covered_until = i + best
    return runs


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("text", type=pathlib.Path)
    parser.add_argument("references", nargs="+", type=pathlib.Path)
    parser.add_argument("--n", type=int, default=DEFAULT_N, help=f"shortest run to list, in counted words (default {DEFAULT_N})")
    args = parser.parse_args()
    print(f"overlap.py: runs of {args.n} or more words shared with a reference. For a draft against an exemplar "
          "(a copied model sentence) or public prose against its notes (a place to look: rewrite only prose "
          "that was lifted, not a plain fact). Not for internal text.")
    words, counts = tokens(args.text.read_text(encoding="utf-8", errors="replace"))
    mask = stock_mask(words)
    found = []
    for reference in args.references:
        ref_words, _ = tokens(reference.read_text(encoding="utf-8", errors="replace"))
        for start, length in shared_runs(words, ref_words, args.n):
            if has_free_run(mask, counts, start, length, args.n):
                counted = sum(counts[start:start + length])
                found.append((counted, reference.name, " ".join(words[start:start + length])))
    found.sort(key=lambda item: (-item[0], item[1], item[2]))
    for length, name, run in found:
        print(f"{length:3d} words  {name}  \"{run}\"")
    print(f"{len(found)} shared runs of {args.n} or more words")


if __name__ == "__main__":
    main()
