---
trigger: always_on
---

# Antigravity CLI notes

Global rules are loaded from `~/.gemini/GEMINI.md` (symlinked to `~/dotfiles/claude/CLAUDE.md`). Apply these mappings when running in Antigravity CLI:

- **Questions (§5):** Use `ask_question` instead of `AskUserQuestion`.
- **Subagents (§10):** Ignore `~/dotfiles/claude/models.json` and `~/.claude/agents/`. Use Antigravity's built-in `research` (read-only) and `self` subagents via `invoke_subagent` when delegating.
- **Skills (§11):** Read the matching `SKILL.md` directly instead of calling a `Skill` tool. Skip `self-compact` and `autoresearch` (excluded in Antigravity); use `/compact` when compaction is needed.
- **Project `CLAUDE.md`:** If a repository has a root `CLAUDE.md` and no `GEMINI.md` or `AGENTS.md`, read that `CLAUDE.md` before starting work.
