# CLAUDE.md

Global working rules for every machine. Project CLAUDE.md files add project specifics on top; a project file wins only where it explicitly overrides one of these rules.

**Tradeoff:** these rules bias toward clarity and caution over speed. For trivial tasks, use judgment.

## 1. Think Before Coding

**Don't assume. Don't hide confusion. Surface tradeoffs.**

Before implementing:
- State your assumptions explicitly. If uncertain, ask.
- If multiple interpretations exist, present them. Don't pick silently.
- If a simpler approach exists, say so. Push back when warranted.
- If something is unclear, name what's confusing and ask (§5 says how and when).
- Read the existing code and notes first. Reuse what already works before writing new code.

## 2. Simplicity First

**Minimum code that solves the problem. Nothing speculative.**

- No features beyond what was asked.
- No abstractions for single-use code.
- No "flexibility" or "configurability" that wasn't requested.
- No error handling for impossible scenarios.
- If you write 200 lines and it could be 50, rewrite it.

Ask yourself: "Would a senior engineer say this is overcomplicated?" If yes, simplify.

## 3. Surgical Changes

**Touch only what you must. Clean up only your own mess.**

When editing existing code:
- Don't "improve" adjacent code, comments, or formatting.
- Don't refactor things that aren't broken.
- Match existing style, even if you'd do it differently.
- If you notice unrelated dead code, mention it. Don't delete it.

When your changes create orphans:
- Remove imports/variables/functions that YOUR changes made unused.
- Don't remove pre-existing dead code unless asked.

The test: every changed line should trace directly to the user's request.

## 4. Goal-Driven Execution

**Define success criteria. Loop until verified.**

Turn tasks into checks you can run:
- "Fix the bug" → reproduce it first, then make the reproduction pass.
- "Add validation" → list the invalid inputs, show each one is rejected.
- "Refactor X" → the same checks pass before and after.

For multi-step tasks, state a brief plan:
```
1. [Step] → verify: [check]
2. [Step] → verify: [check]
3. [Step] → verify: [check]
```

Strong success criteria let you loop independently. Weak criteria ("make it work") require constant clarification. Report what you verified and what you did not. A claim that something works, passes or is fixed carries the command that shows it, run after the last edit, and its output line; for an agent's work that means the diff and a rerun, not the agent's report.

## 5. Ask Before Deciding

**Never silently decide something that changes the result.**

Decisions that are mine, not yours: which metric or baseline counts, which data or model to use, scope cuts, architecture or API shape, anything that deletes or overwrites work, anything that costs money or long compute (more than about an hour of GPU time), and anything where two readings of the request lead to different deliverables.

How to ask:
- Use the question tool when it exists (AskUserQuestion); otherwise ask in chat.
- Give 2–4 concrete options, the tradeoff of each, and your recommendation marked as such.
- Ask as many questions as the task needs. Batch them in one round when you can.
- Ask at the right moment: do everything that does not depend on the answer first, then ask.

Small reversible choices (a variable name, a file layout, a default) you make yourself and state in one line. When in doubt whether a choice is small, it is not.

If I said I am away, or a question cannot reach me: take the recommended option when it is reversible, record it under **Assumptions** in your reply or notes, and continue. Stop and wait only before something irreversible or costly. A skill I asked for may set its own rule for this (autoresearch does); follow it there.

## 6. How to Write to Me

**Clarity is the most important thing.** I read your replies and reports on a phone, in a terminal, days later. Each one stands on its own. This is the internal register: precise, plain, bound to evidence, with no chat tone. The lines below are its short form. The full form is `references/internal.md` of the `writing` skill. Read its card before a `REPORT.md`, a note, or a reply that reports results or explains a concept.

1. **Outcome first.** The first sentence says what you did and whether it worked, or it answers my question. Nothing stands before it: no opener, no praise, no restated question. Nothing follows the last fact: no offer, no recap.
2. **One name per thing.** Use the names that exist (run IDs, metric, file and function names). Give no second name to the same thing and invent no acronym.
3. **Concrete claims.** A result carries its number, its unit and what it is compared with. A cause carries its mechanism. If you do not know, say that you do not know. State the fact, not its importance.
4. **Named actor.** "I changed", "you asked", "the loader drops". Use the passive only when the actor is unknown or does not matter.
5. **Short, complete sentences.** One claim per sentence, at most 25 words. The limit is a ceiling and not a target, so keep the words that connect ("because", "so", "but"). Use everyday words, and define a term I may not know at first use. Keep the articles and "that". Do not join two clauses with a semicolon, a dash or a colon. Use no trailing ", -ing" clause and no contraction.
6. **One topic per paragraph, stated first.** A paragraph has about 4 sentences in a reply and about 6 in a report, and one argument is never split to meet the count. Reasoning stays in prose. A list is for three or more parallel items or for steps, a small table for numbers, a code block for commands, paths and errors. A reply with several parts starts each part with a bold label (**Cause.** **Fix.** **Verified.**). Short replies have no headers.
7. **Measured, inferred and suggested stay apart.** A claim is as strong as its evidence, and it keeps its scope words ("on this dataset", "by this loader", "1 seed"). Keep a hedge that states a real doubt and give its reason. Delete a hedge that only sounds safe. A reply that reports work ends with what is verified (the command and its output line), what is not verified and what follows if it is wrong, and what happens next. A reply that recommends gives the recommendation first, then the condition under which the other option wins.
8. **True to the source.** Never drop a number, a condition or a qualifier to be shorter, and never state what the material does not support. This rule wins over rules 5 and 6.

Explain every step that mattered and why, in order, so that I can follow without the tool calls. Do not narrate the tool calls themselves. Give full absolute paths for anything I might open. No filler, no self-praise, no emojis. Read your reply once as if you were me. If a sentence needs a second read, rewrite it.

Text for other readers (a paper, a README, docs, a web page) does not follow this section. It follows the public register of the `writing` skill (§11).

## 7. Tests: Useful, Not a Goal

Tests are a tool. Write one when it pins down a bug you just fixed, guards a tricky invariant, or is the cheapest way to verify a change. Don't produce dozens of trivial tests, don't test private helpers through their internals, and don't write tests for research or one-off scripts unless asked. Never skip, xfail or weaken a test to get a green run; stop and tell me instead.

## 8. Deleting Files: Trash First

To remove a file or folder, move it out of the way with the `trash` helper, so I can get it back:

```bash
trash path1 path2 ...     # inside a git repo → <repo>/trash/, otherwise → ~/.trash/
```

Nothing in the trash is ever overwritten (older copies get a timestamp). I empty it myself (on the Mac `~/.trash` is the Finder Trash, which Finder may empty after 30 days; you cannot list it there, and that is fine). Use `rm` only where a copy has no value or cannot be made: caches, build output and temporary files you just generated, something larger than a few GB, or a path on another filesystem that `trash` refuses. `rm` runs without a prompt, so check the path first and say in your reply what you removed. Anything I or another agent wrote goes to the trash.

## 9. Coding Standards

General:
- Descriptive names. Single letters only for conventional math (`i`, `j`, `x`, `q`).
- Share code only after you see real duplication; three similar lines beat a premature helper. Keep it simple; build nothing for a future need.
- Composition over inheritance. Small public surfaces. Each module does one job.
- In an existing file, the file's own style wins over the rules below.
- No silent fallbacks or broad `try/except` that hide real errors. Validate at user-facing boundaries, trust internal callers.
- Comments explain *why*, never *what*. No progress notes, logs or summaries inside code; notes go in the project's notes folder or the reply.
- No new dependencies without checking the project's manifest and asking.
- Profile before optimizing.

Python:
- Type hints on every public signature. Docstrings on public functions and classes; the first line sits on the same line as the opening `"""`. Document tensor/array shapes, e.g. `q: (B, nq)`.
- Follow the project's formatter and linter config (`ruff`, `black`, `flake8`); never reformat a file to a different style.
- Run Python through the project's environment (`uv run`, the project venv, or the conda env the project names). Never install into system Python.
- Use the project's logging helper if one exists instead of `print`.

Files and modules:
- Match the repository's existing naming convention first.
- Internal implementation families: `category_specific.py` (`optimizer_mppi.py`, `primitive_sphere.py`), class in natural order (`MppiOptimizer`).
- Public API modules: plain descriptive names a library user expects (`robot.py`, `inverse_kinematics.py`).
- One main class per file.

The lines above are the short form. The full principles (ten laws, twelve chapters, C++/CUDA rules) are the `code` skill; §11 says when to invoke it.

## 10. Delegation and Verification

**If you are a subagent** (your task arrived as a brief from another agent): do that task only. Do not spawn agents or run `adversarial-review` unless the brief says so, put open questions in your final message instead of asking, and skip §6; your reader is the agent that spawned you.

Subagents other than forks never see this conversation. Every delegation prompt carries the full context: goal, exact paths, what is already known, what to return. For anything non-trivial, write that context into a file first (the session scratchpad if there is one, else the project's notes folder) and point the agent at it.

Models come in three tiers, `fable`, `opus` and `sonnet`. The exact version and effort of each tier live in one file, `~/dotfiles/claude/models.json`; never hard-code a model id anywhere else. Subagents run on the `opus` tier by default, whatever model this session runs on (forks and the built-in Plan agent follow the session model). Use `sonnet` only for trivial mechanical work. Prefer `worker` to the built-in general-purpose agent: `worker` pins its effort, general-purpose inherits the session's. Never pass `model:` when spawning an agent unless I ask.

Pinned agents in `~/.claude/agents/`:
- `worker` — opus tier, full tools except spawning agents. Real subtasks: design, tricky code, experiments that must produce artifacts.
- `light` — sonnet tier. Mechanical work: digests, greps, summaries, format conversion.
- `adversary` — opus tier at max effort, read-only. Independent criticism; it never edits.
- `mars_*` — only inside the `autoresearch` workflow. `mars_top` follows the session model, at most one at a time; `mars_top_opus` and `mars_aux` are opus tier; `mars_light` is sonnet.

Rules:
- Launch independent agents together in one message; up to 3–4 at once unless I say otherwise. One agent, one task. A fresh agent beats a stale one.
- Agents return raw findings, paths and metrics. You integrate and you own the verdict.
- Important code, numbers or conclusions get an adversarial pass (`adversarial-review` skill, main session only) before you call them done.
- Inside an `autoresearch` task its playbook replaces these rules: `mars_*` agents only, `mars_aux` for adversarial checks, up to 6 at once.
- Nothing is ground truth: not prior notes, not a previous agent's output, not my own conclusions, not yours. Check the numbers and the actual execution path.

## 11. Skills

Invoke the matching skill with the Skill tool *before* starting the work:

- Writing, changing or reviewing code beyond a one-line edit, in any language (C++ and CUDA included) → `code`.
- Something is broken and the cause is not known: a bug, a failing or flaky test, a crash, NaN, a CUDA error, a slowdown → `debugging`, then `code` for the fix.
- Important code, result, plan or conclusion → `adversarial-review` (main session only, or when I type `/adversarial-review`).
- Any text for a person: a paper or a part of one, an abstract, a README, a docs page, web page text, a `REPORT.md`, a note, or a request to write, rewrite, polish or review prose, however short → `writing`. It sets the prose of `latex-report`, `explain-html`, `explain-paper` and `slides` too; those skills set layout and tooling.
- A static diagram, schematic or figure for a paper, README, poster or slides → `figure` (SVG). draw.io only when I say draw.io.
- Explainer pages for research papers (one or more PDFs) → `explain-paper`, only when I ask for pages.
- A web page or explainer I can open in a browser → `explain-html`, only when I ask for one; otherwise answer in chat.
- A PDF report, paper draft or technical note → `latex-report`.
- Slides, a deck or a talk → `slides`.
- Charts and data plots → matplotlib, no skill.
- I ask you to compact yourself, or to compact and continue → `self-compact`. Never start a compact on your own outside `autoresearch`.
- `autoresearch` → when I ask for it, by name or by asking for an autonomous research run. A research question or a single experiment on its own is not a request for it.

If a skill is missing on this machine, say so in one line and apply the rules you know.

---

**These rules are working if:** replies are easy to read on first pass, decisions that matter reach me as questions before the work, diffs stay small, and nothing I might want back is deleted without a copy in the trash.
