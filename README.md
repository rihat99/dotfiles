<h1 align="center">dotfiles</h1>

<p align="center">
  One setup for every machine I work on.<br>
  <b>Claude Code</b> rules and skills &nbsp;·&nbsp; a one-line <b>prompt</b> &nbsp;·&nbsp; a clean <b>tmux</b>
</p>

<p align="center">
  <img alt="macOS" src="https://img.shields.io/badge/macOS-zsh-0a84ff">
  <img alt="Linux" src="https://img.shields.io/badge/Linux-bash-30d158">
  <img alt="no sudo" src="https://img.shields.io/badge/sudo-not%20needed-8e8e93">
  <img alt="no Nerd Font" src="https://img.shields.io/badge/Nerd%20Font-not%20needed-8e8e93">
</p>

<p align="center">
  <img alt="The prompt and the tmux status bar" src="docs/preview.png" width="720">
</p>

## Quick start

```bash
git clone https://github.com/rihat99/dotfiles.git ~/dotfiles
cd ~/dotfiles && bash install.sh --shell --tmux
```

`--shell` and `--tmux` are optional; leave them out to get only the Claude Code part. The installer needs no `sudo` and is safe to run again. On a new machine, run `claude` once and log in.

Servers without a GitHub login get a copy over SSH from the main machine (the hosts are listed at the top of `sync.sh`):

```bash
bash sync.sh --shell --tmux              # all servers
bash sync.sh --shell --tmux myserver     # one server
```

## Everyday use

| I want to | Command |
|---|---|
| apply an edit here | `bash install.sh --no-tools` |
| send it to the servers | `git commit -am "what changed" && git push && bash sync.sh --no-tools` |
| change the tmux colours | `bash install.sh --tmux-theme=pink` (`navy`, `vanilla`, `pink`) |
| switch a part off | `bash install.sh --no-shell` or `--no-tmux` |
| update the downloaded projects | pass `--shell --tmux` again |

A machine remembers its parts and its theme, so plain runs keep them. `sync.sh` skips a server whose copy has its own edits; `--force` overwrites.

## Claude Code

- **Rules.** [`claude/CLAUDE.md`](claude/CLAUDE.md): think before coding, keep changes small, ask before big decisions, write clear replies.
- **Skills.** Instructions Claude loads only when the task calls for them.
- **Fixed models.** One file, [`claude/models.json`](claude/models.json), pins the version of each model tier.
- **Few permission prompts.** Everyday commands run at once ([`claude/settings.json`](claude/settings.json)); secrets such as `.env` and SSH keys stay unreadable.
- **Trash, not `rm`.** Claude deletes with `trash`, so files can be brought back.

| Skill | Used for |
|---|---|
| `code` | any real code change or review |
| `debugging` | something is broken and the cause is unknown |
| `adversarial-review` | a second opinion from a fresh, read-only agent |
| `writing` | any text for a person: a paper, a README, a report |
| `figure` | a figure or schematic as SVG |
| `latex-report` | a PDF report or paper draft |
| `slides` | a slide deck (.pptx) |
| `explain-html` | a web page that explains something |
| `explain-paper` | explainer pages for research papers |
| `self-compact` | "compact yourself" |
| `autoresearch` | an autonomous research run |

The `autoresearch` skill is a modified copy of [MARS](https://github.com/ramazan793/autoresearch_skill).

## The prompt

[starship](https://starship.rs) on top of [oh-my-zsh](https://github.com/ohmyzsh/ohmyzsh) (macOS) or [oh-my-bash](https://github.com/ohmybash/oh-my-bash) (Linux).

| Piece | Meaning |
|---|---|
| `myserver` | host, shown only over SSH |
| `~/project/src` | folder |
| `myenv` | conda or virtualenv |
| `42s` | run time of a command that took over 5 seconds |
| `›` | green, red after a failed command |

One line, no git, no special font. Edit the look in [`shell/starship.toml`](shell/starship.toml).

On macOS the part also adds an iTerm profile named `dotfiles` with the Apple system colours for light and dark mode. Switch it on once: iTerm Settings → Profiles → `dotfiles` → Other Actions → Set as Default.

## tmux

[Oh my tmux](https://github.com/gpakosz/.tmux) with a trimmed status bar: session, windows, time, and the host on Linux.

| Keys | Action |
|---|---|
| `Alt-a` | the prefix (`Ctrl-b` also works) |
| `Alt-1` … `Alt-9`, `Alt-p`, `Alt-n` | switch windows, no prefix needed |
| prefix `c` / `C` | new window / new window in the current folder |
| prefix `-` / `_` | split below / split to the right |
| prefix `h` `j` `k` `l` | move between panes |
| prefix `+` | maximise a pane |
| prefix `x` / `&` | close the pane / the window |
| prefix `m` | mouse on or off |
| prefix `r` | reload the config |

Themes are small files in [`tmux/themes/`](tmux/themes): `navy` (default), `vanilla`, `pink`. A running tmux changes colour at once. To add one, copy a file and change its colours. Keys and bar content are in [`tmux/tmux.conf.local`](tmux/tmux.conf.local).
