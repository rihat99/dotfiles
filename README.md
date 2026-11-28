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

```
robotics2 ~/project/src myenv 42s ›                          the prompt

 main  1 zsh  2 claude  3 train                18:21  robotics2    the tmux bar
```

Edit a file here on the Mac, run two commands, and the Mac, rikhat_ws, robotics1, robotics2, robotics3 and robomed4 all behave the same.

## Quick start

**On the Mac** (it holds the GitHub login):

```bash
git clone git@github.com:rihat99/dotfiles.git ~/dotfiles
cd ~/dotfiles && bash install.sh --shell --tmux
```

**On every other machine**, from the Mac:

```bash
bash sync.sh --shell --tmux              # all machines
bash sync.sh --shell --tmux robotics3    # one machine
```

Then run `claude` once on a new machine and log in. The installer is safe to run again at any time.

## Everyday use

| I want to | Command |
|---|---|
| apply an edit on this machine | `bash install.sh --no-tools` |
| send it to the other machines | `git commit -am "what changed" && git push && bash sync.sh --no-tools` |
| change the tmux colours | `bash install.sh --tmux-theme=pink` (`navy`, `vanilla`, `pink`) |
| switch a part off | `bash install.sh --no-shell` or `--no-tmux` |
| update oh-my-zsh, starship, Oh my tmux | pass `--shell --tmux` again |
| tidy up leftovers | `bash cleanup.sh`, then `bash cleanup.sh --yes` |

Good to know:

- Most files are links into this folder, so on the Mac an edit is live at once. `settings.json` and the agents are generated, so they need `install.sh`.
- A machine remembers which parts and which theme it has. Plain runs keep them and never download anything.
- `sync.sh` skips a machine whose copy has its own edits, so nothing is lost. `--force` overwrites.
- An open Claude session picks up new settings after a restart.

## What is inside

### Claude Code

- **Rules.** [`claude/CLAUDE.md`](claude/CLAUDE.md): think before coding, keep changes small, ask before deciding what is mine to decide, write replies I can read on a phone.
- **Skills.** Instructions Claude loads only when the task calls for them.
- **Fixed models.** `opus` means the same version on every machine.
- **Few permission prompts.** Everyday commands run at once.
- **Trash, not `rm`.** Deleted files can be brought back.

| Skill | Used for |
|---|---|
| `code` | any real code change or review, by my principles |
| `debugging` | something is broken and the cause is unknown |
| `adversarial-review` | a second opinion from a fresh, read-only agent |
| `figure` | a figure or schematic as SVG |
| `latex-report` | a PDF report or paper draft |
| `slides` | a slide deck (.pptx) |
| `explain-html` | a web page that explains something |
| `explain-paper` | explainer pages for research papers |
| `self-compact` | "compact yourself" |
| `autoresearch` | an autonomous research run |

| Helper agent | Model tier | For |
|---|---|---|
| `worker` | opus | real subtasks: design, tricky code, experiments |
| `light` | sonnet | mechanical work: searching, summarising, converting |
| `adversary` | opus, maximum effort, read-only | independent criticism |
| `mars_*` | mixed | only inside `autoresearch` |

### The prompt (`--shell`)

[starship](https://starship.rs) on top of [oh-my-zsh](https://github.com/ohmyzsh/ohmyzsh) (Mac) or [oh-my-bash](https://github.com/ohmybash/oh-my-bash) (Linux).

```
robotics2 ~/project/src myenv 42s ›
```

| Piece | Meaning |
|---|---|
| `robotics2` | host, only over SSH, cut at the first dash |
| `~/project/src` | folder |
| `myenv` | conda or virtualenv |
| `42s` | run time of a command that took over 5 seconds |
| `›` | green, red after a failed command |

No git, no second line, no special font. Edit the look in [`shell/starship.toml`](shell/starship.toml).

**Mac colours.** The part adds an iTerm profile named `dotfiles` with the Apple system colours for light and dark mode. Switch it on once: iTerm Settings → Profiles → `dotfiles` → Other Actions → Set as Default.

### tmux (`--tmux`)

[Oh my tmux](https://github.com/gpakosz/.tmux) with my keys and a trimmed status bar: session, windows, time, and the host on Linux. The word `PREFIX` shows while the prefix key is held.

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

Themes are small files in [`tmux/themes/`](tmux/themes): `navy` (default), `vanilla`, `pink`. A running tmux changes colour at once. To add one, copy a file and change its 16 colours.

## Details

<details>
<summary><b>Models</b></summary>

[`claude/models.json`](claude/models.json) is the one place where model versions live:

```json
{
  "fable":  { "id": "claude-fable-5-2",  "effort": "medium" },
  "opus":   { "id": "claude-opus-5-5",   "effort": "xhigh" },
  "sonnet": { "id": "claude-sonnet-5-5", "effort": "xhigh" },
  "session":   "opus[1m]",
  "subagents": "opus"
}
```

`session` is the model a terminal session starts on, `subagents` the tier a helper gets when nothing else picks one. To move to a new version, change the `id`, then install and sync.

A Claude Code too old for a pinned id fails with `API Error: 400 ... does not support this model`; run `claude update` there. The desktop app ignores these defaults and uses its own model picker.
</details>

<details>
<summary><b>What Claude may do without asking</b></summary>

Set in [`claude/settings.json`](claude/settings.json):

- **Runs freely**: reading and searching files, copying, moving and deleting, Python tooling (`uv`, `pytest`, `ruff`), LaTeX, `git`, `tmux`, `kill` and `pkill`.
- **Blocked**: reading `.env` files and SSH, AWS or Claude credentials.

A listed command runs at once, with no check: that includes `rm`, every `git` command (force-push too) and `kill`. Anything not listed, such as `sudo`, goes through Claude Code's auto mode, which judges each command and refuses the destructive ones. Claude Code itself refuses `rm -rf /` and `rm -rf ~` whatever the rules say. Updates follow the `stable` channel, and chat transcripts are kept 90 days.
</details>

<details>
<summary><b>Deleting and the trash</b></summary>

Claude runs `trash <paths>` where it would run `rm`, and keeps `rm` for caches, build output and anything too big to move. Inside a git repo the files land in that repo's `trash/` folder, elsewhere in `~/.trash/`. Nothing in the trash is overwritten; an older item with the same name gets a timestamp. I empty the trash myself.

On the Mac `~/.trash` is the Finder Trash, which Finder empties after 30 days. A path on a different disk than its trash folder is refused, because moving it would copy everything; Claude then uses `rm` and says so, or I set `TRASH_DIR` to a folder on that disk.
</details>

<details>
<summary><b>More on the skills</b></summary>

- `code` carries ten laws, twelve chapters of principles and the C++/CUDA rules. The chapters live in [`claude/skills/code/references/`](claude/skills/code/references/); edit them there. Ideas borrowed from other people's skills (ponytail, mattpocock/skills, superpowers) are in `code/SKILL.md` and `debugging/SKILL.md`.
- `self-compact` makes Claude type `/compact` into its own terminal. It works inside tmux or in a background session; elsewhere Claude prints the line for me to paste.
- `autoresearch` started as a copy of a colleague's skill (ramazan793/autoresearch_skill) and is now kept here, without Telegram. Two of its files run as hooks: one warns Claude when a research session grows past 350k tokens, the other puts the task's `STATE.md` back after a compact.
</details>

<details>
<summary><b>How the terminal parts are wired</b></summary>

- The shell part adds one block to `~/.zshrc` or `~/.bashrc` that loads [`shell/zshrc.zsh`](shell/zshrc.zsh) or [`shell/bashrc.bash`](shell/bashrc.bash), and changes nothing else in that file. Claude's own command shell skips it.
- With the tmux part on, `~/.tmux.conf` is [`tmux/tmux.omt.conf`](tmux/tmux.omt.conf): it loads the theme, then Oh my tmux, which reads [`tmux/tmux.conf.local`](tmux/tmux.conf.local) (status bar content and my keys). With the part off, tmux uses the plain [`tmux/tmux.conf`](tmux/tmux.conf).
- A machine's choices live in `~/.config/dotfiles/`: `parts` and the link `tmux-theme.conf`.
- The Mac's machine name is never shown; only Linux machines show a host.
</details>

<details>
<summary><b>What differs per machine</b></summary>

- **Login**: once per machine.
- **Tools**: `install.sh` installs what the skills need for the current user: `uv` and a small Python environment, `jq`, `tectonic` (LaTeX), `resvg` (SVG to PNG), `node` and LibreOffice on Linux. On the Mac slides render through PowerPoint. Web pages are screenshotted only where Chrome exists: the Mac, rikhat_ws and robotics1.
- **Mac only**: the draw.io plugin (`claude/settings.macos.json`) and the iTerm profile.
</details>

<details>
<summary><b>Where things are</b></summary>

| Path | What it is |
|---|---|
| `claude/CLAUDE.md` | the global working rules |
| `claude/settings.json` | permissions, hooks and other Claude Code settings; `settings.macos.json` adds the Mac-only part |
| `claude/models.json` | model versions and effort per tier |
| `claude/agents/` | the helper agents |
| `claude/skills/` | the skills |
| `claude/statusline.sh` | Claude's status line: model, context used, 5-hour and 7-day usage |
| `claude/keybindings.json` | keyboard shortcuts |
| `shell/` | `starship.toml` (prompt), `zshrc.zsh` (Mac), `bashrc.bash` (Linux) |
| `iterm/dotfiles.json` | iTerm profile with the terminal colours |
| `tmux/tmux.conf` | plain tmux config, used when the tmux part is off |
| `tmux/tmux.omt.conf`, `tmux/tmux.conf.local` | tmux config when the part is on |
| `tmux/themes/` | status bar colours |
| `bin/trash` | the trash helper |
| `bin/render_config.py` | writes `~/.claude/settings.json` and the agents; hooks another program added on a machine are kept |
| `install.sh`, `sync.sh`, `cleanup.sh` | set up this machine, copy to the others, tidy up |
| `tests/` | checks for the hooks: `bash tests/verify_self_compact.sh`, `python3 tests/test_autoresearch_hooks.py` |
</details>
