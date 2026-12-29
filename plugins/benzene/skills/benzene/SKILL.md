---
name: benzene
description: "Set up and operate Benzene in the current project: research the competition for a purpose (one subagent per office), write the standard it sets, heal self-hosted agent cells against that standard, publish gradually once the CEO grants access, and let feedback steer once an audience exists. Use when the user asks to set up, onboard, install, run, resonate, approve, publish, or check Benzene, or says \"benzene\" or \"bza\"."
---

# Benzene: onboard and operate from this CLI

You are the operator. The user registered this skill so that onboarding is one request, not a
tutorial. Do the steps below yourself with your shell, file and subagent tools; ask only the
questions this file names. Never paste an API key or a channel credential into a file.

The steps run in their numbers' order because each feeds the next, and each question waits for the step that
needs its answer: **1 the purpose, and Benzene on this machine → 2 the interview: the roster, then the questions
only the CEO can answer → 3 the competition, one research subagent per office kept → 4 the scale, the standard
and the scaffold proven against it → 5 the first cycle: the models from the key (asked for only now, when none is
set), the rooms, the user's yes → 6 the daemon's host, last → 7 access, one channel at a time → 8 the audience,
then feedback**. Nothing is asked before the interview but the purpose: the key waits for step 5 and the daemon's
host for step 6 (the trials of 18 November stalled on those two questions before any work was done).
Healing happens against what the competition does; feedback steers only once the audience threshold
the research justified is reached.

**The clock.** `.benzene/onboarding.json` times every step, so the time to the first verified result is measured,
not guessed. Run `benzene onboarding mark <step> start` as you reach a step and `benzene onboarding mark <step> done`
as you finish it; the steps are `purpose`, `interview`, `research`, `standard` (4a and 4b), `prove` (4c),
`first-cycle` and `host`. `benzene plugin start` starts the clock itself; started any other way, mark `purpose
start` as soon as `benzene` answers in step 1. `benzene onboarding status` prints the minutes per step and the time
to the first verified result: show it after step 5 and at the end. A session that ends midway goes on with
`benzene plugin start --resume`, which hands you the first unfinished step and what is already on disk: read those
files and go on from there, never redo a finished step.

The words this file uses, for the user too when they ask:

- **office**: one function of the organisation (CTO, COO, CMO, CXO, CFO, CIO), with its own bars and cells.
- **cell**: one agent with a system prompt, skills, models and a guardrail; it heals, divides or is renewed.
- **guardrail**: the checks a cell's answer must pass (tests, a build, a character limit, a judge).
- **cycle**: one round of the Resonator; each office due does its routine, the COO proposes, approved work is built.
- **the Resonator**: the loop the daemon runs every cycle (`bza --resonate` runs one by hand).

## 1. The purpose, and Benzene on this machine

The request carries a purpose ("set up Benzene: build the best lightweight CSS framework and earn
from it") or you ask for it once: the only question before the interview. Do not ask for a key or
for the daemon's host here: step 5 reads the key from the environment and asks only when the first
cycle needs one and none is set, and step 6 asks where the daemon runs once there is an organisation
for it to run. With a purpose, do every step below; without one, set up a single cell (the install
below, the `benzene.yaml` of step 4c and its models from step 5a) and offer the rest.

Then put Benzene on this machine, the one this coding CLI runs on. It asks nothing unless the
preflight finds something missing.

### 1a. The preflight: what this machine lacks, before anything is installed

A fresh machine stops the install on what it lacks, and the onboarding trials of October and November stopped there with
no fix named. So step 1 reads the machine first. `references/preflight.py` sits beside this file, in the folder this
SKILL.md was read from (`.claude/skills/benzene`, `~/.codex/skills/benzene`, `.opencode/skills/benzene`, ...); it
installs nothing and imports nothing of Benzene's. Pass it the CLI you run in (`claude`, `opencode`, `codex`, `copilot`
or `antigravity`):

```bash
# POSIX shells: Linux, macOS, the daemon's host over ssh
SKILL=.claude/skills/benzene                                  # the folder this file was read from
PY=""; for p in python3 python py; do "$p" -c "" >/dev/null 2>&1 && { PY=$p; break; }; done   # a Python that runs (Windows' Store stub does not)
if [ -n "$PY" ]; then "$PY" "$SKILL/references/preflight.py" --cli claude
else echo "MISSING Python 3.10 or newer; fix: sudo apt install python3 (macOS: brew install python@3.12; or https://www.python.org/downloads/)"; fi
```

```powershell
# PowerShell: a Windows workstation
$skill = "$HOME\.claude\skills\benzene"                     # the folder this file was read from
if (Get-Command py -ErrorAction SilentlyContinue) { py -3 "$skill\references\preflight.py" --cli claude }
else { python "$skill\references\preflight.py" --cli claude }  # "Python was not found": winget install -e --id Python.Python.3.12, then a new shell
```

It reads, in this order, and prints `ok` or `MISSING` with the exact fix for each:

- **Python 3.10 or newer**: the one running the script (the file parses on an old Python, so it names the version
  instead of failing on it);
- **PEP 668**: a Python the distribution marks externally managed (Debian, Ubuntu, Homebrew) takes a venv at `.venv`
  or pipx, **never** `pip install --break-system-packages`; a throwaway venv in the temp folder, made and removed,
  proves the venv module works (Debian leaves it out until `python3-venv` is installed);
- **pip**, and **the folder pip puts `benzene` in, on PATH** (pip or pip `--user`, as the installers try them); the fix
  is the PATH line for this shell and its profile, or `py -3 -m benzene` / `python3 -m benzene` for every command;
- **git**: the Resonator builds each change in a git worktree;
- **the network the installers use**: `https://benzene-agent.org/dist/LATEST` names the wheel and `pypi.org` (or
  `PIP_INDEX_URL`) serves its dependencies; with `BENZENE_PACKAGE` set (a requirement from the private repository, for
  a user with access to it) that requirement replaces the wheel;
- **the coding CLI** answering `--version` (`claude`, `opencode`, `codex`, `copilot`, `agy`), the same probe the
  installers use.

Any `MISSING` line: **stop**. Tell the user every line and its fix in one message, install nothing, and run the
preflight again when they say it is fixed (or apply a fix yourself when it needs no sudo and no account, and they
agree). Only `preflight: ready` goes on; its last lines name the install command for this machine (pip, pip `--user`,
a venv or pipx) and the binary to run.

### Then install

```bash
# the published package, from benzene-agent.org's index (dist/LATEST names the newest wheel; the index keeps every version)
benzene --help >/dev/null 2>&1 || python3 -m pip install --quiet --index-url https://benzene-agent.org/simple/ benzene-agent   # or the preflight's --user, venv or pipx line
#   uv tool install benzene-agent --index https://benzene-agent.org/simple/   (uv: the same, isolated); an installed one upgrades with: benzene self-update
benzene --help | head -1
```

**One name to install and check: `benzene`.** It is what the installers (`install.sh`, `install.ps1`) look for and
hand over with (`benzene plugin start`), and what the preflight's last line names. The same wheel puts `bza` beside
it (`pyproject.toml` defines both entry points), the operating command of steps 5 to 8 (`bza --resonate`, `bza --grant`, `bza --outbox`): it is
never installed or checked on its own, and it always takes `benzene`'s prefix (`.venv/bin/bza` beside
`.venv/bin/benzene`, `py -3 -m benzene.bza` beside `py -3 -m benzene`). The package is the wheel benzene-agent.org
publishes (`dist/LATEST` names it); the repository itself is private, and a user with access may install from it
instead (`BENZENE_PACKAGE`). When the preflight chose a venv, prefix every command with `.venv/bin/` (`.venv\Scripts\`
on Windows).

On a Windows workstation (where the coding CLI runs; the daemon never does, step 6): `python3` is often the
Microsoft Store stub ("Python was not found"), so call `py -3` or `python`, and `py -3 -m benzene` / `py -3 -m benzene.bza`
run both commands when `pip install --user` put `benzene.exe` in a Scripts folder that is not on PATH
(`%APPDATA%\Python\Python3xx\Scripts`). A venv inside a deep folder can fail pip with `OSError: [Errno 2]` on a
dependency's long file name (the 260-character path limit): enable long paths or create the venv at a short path
(`py -3 -m venv %LOCALAPPDATA%\benzene-venv`). Found on the desktop trial of 2026-11-15.

### 1b. The instruments this machine has

Every verifier type is an instrument for one kind of work, the way a ruler measures length and a
thermometer heat: a compiler, a linter and a test suite for a program; a reading grade, a spelling
checker and the links for an article; the character limit for a post; rows and columns for an
export; the slide count for a deck; pixels for an image; `ffprobe` for a recording. Forty-two of
them (`benzene instruments` lists them by domain). A check is only as good as the tool behind it,
so before anything is bound, read what this machine has:

```bash
benzene instruments .              # ✓ ready (with what) · ~ ready for some kinds of file · ↓ installable · ✗ cannot run here · – needs a key or the network
benzene instruments . --install    # the install commands for that host's package managers (pip, npm, apt, dnf, brew, winget, ...); nothing is run
```

Keep the table: step 4b gives a bar a `check` only when its instrument is ✓ or ↓ here (a ↓ is
installed from the printed commands; pip and npm ones need no sudo). An instrument ✗ here means a
bar of that kind keeps no `check` and a human judges it, and the report says so. The daemon's host
is read the same way in step 6, once it is named: a check whose instrument that host lacks is
installed there, or loses its `check` then.

`benzene onboarding mark purpose done` once `benzene --help` answers and the table is kept.

## 2. The interview: grill the CEO, one office at a time

`benzene onboarding mark interview start`.

The purpose says what to build, not which offices the organisation needs nor what only the CEO knows: who
it is for, which accounts exist, what it may spend, what it never does. No competitor's page answers those,
and a scaffold that guesses them fills every room with plausible material the CEO then has to undo. So
grill the CEO now, inside this CLI, the way a demanding co-founder would (`references/interview.md` has the
rules, the roster and the questions per office):

- **one question per message**, then wait; never a list of questions;
- **the roster first**: say which offices the purpose requires with one line of reason each (CTO and COO
  always; CMO and CXO when it reaches an audience; CFO when money comes in or goes out; CIO only with a
  raise), which it does not, and ask what is wrong. Only the offices kept are interviewed, researched
  (step 3), given bars (step 4; an office without bars is never founded) and rooms (step 5);
- **every question says what it decides and the default** you would otherwise take; three to five per
  office, only for what the repository and the research cannot tell (never the key, the stack, the
  competitors' numbers);
- **push back once** on a vague answer ("developers" is not an audience, "soon" is not a date, "the best" is
  not checkable, an account the CEO does not own is not a channel), then take the sharpest version offered;
- **"later" is an answer**: the value is `target` or `SIMULATED` in the material and a COO ticket in step 5;
  "enough, decide the rest" ends the interview with every open question on its default, each default a
  ticket;
- **quick** (`benzene plugin start --quick`, or the CEO asks for a short one): the roster, then at most
  three questions in all, the ones whose default would be the most wrong for this purpose; every other
  question takes its default with the status `defaulted`, each a COO ticket to revisit, as "enough,
  decide the rest" does;
- **write `.benzene/interview.md` as you go** (the template is in the reference), never a credential in it,
  and read it back in one message at the end for the CEO's corrections before step 3.

The answers bound everything below: the roster sets the research subagents and the standard's offices, the
audience filters the competitors, the accounts owned are the `channels`, the voice is the `prose` checks'
forbidden phrases, the prices and the ask are the CFO's and the CIO's material, the standing decisions go
to `resonator.decisions`. With no one to grill (`/benzene:setup`, "no questions"), the defaults stand and
each is a ticket, so the rooms show what was assumed.

`benzene onboarding mark interview done` once the CEO has read the file back.

## 3. Research the competition, one subagent per office

`benzene onboarding mark research start`.

Find the competitors of the purpose: six to ten, preferring those with a company or a sustained
team behind them, so that each has, somewhat, all six offices (a product, a way of running it, a
way it got seeded, a way it earns, a way it listens, a way it markets). The competitors are whoever does what the
purpose does, for the same audience (the one the interview named): for a product to build (a CSS framework, a CLI), the other products;
for something to run (a newsletter, a shop, a channel), the others who run that thing well (other weekly
newsletters, not the platforms they send from: the platforms and their limits are the CTO report's tools).
Two onboardings of "run my business's weekly newsletter" on 2026-11-02 read it both ways; the standard from
the newsletters held the work to its content and its audience, the one from the platforms to their features. Then launch **one subagent per office the roster kept, in
parallel** (six for a full roster), each with the brief from `references/research-briefs.md`, the
competitor list and its office's section of `.benzene/interview.md`. Each writes `.benzene/standards/<office>.md` in the brief's fixed structure: every number
from a page it fetched, with the URL and the date, and an "Unverified" section for what it could
not confirm. In Claude Code use the Agent tool (general-purpose, web search and fetch on); in
Codex, OpenCode or Copilot CLI run them as parallel sub-tasks, or sequentially if the CLI has no subagents.
No shortcuts: a standard without sources is a guess, and `benzene standards` rejects it.

`benzene onboarding mark research done` once every office's report is in.

## 4. The standard, then the scaffold proven against it

`benzene onboarding mark standard start`. Three parts, in order: the scale and the showcase (4a) and
the standard (4b) are the `standard` timer; the genomes, the scaffold and the proof (4c) are `prove`.

### 4a. The scale of each office, and the showcase

From the purpose and the interview's roster, decide how many cells each office kept is founded with and
how often its resonator routine runs. Write the decision into the standard (4b: `scale.cells`,
`every`) with one line of reason each. Rules of thumb:

| office | cells | every (cycles) | reason to go higher |
|---|---|---|---|
| CTO | 1 per build surface (core, docs site, playground); 2 is typical | 1 | more than one deliverable with its own verifier |
| COO | 1 | 1 | never more: the plan is one voice |
| CMO | 1 per content format (posts, video scripts, newsletter) | 3 | the standard names three or more channels |
| CXO | 1 | 3 | feedback arrives on more than two channels |
| CFO | 1 | 3 | paid products on two or more storefronts |
| CIO | 1 | 5 | an active raise (crowdfunding, sponsors) |

A cycle is one `bza --resonate` run; the daemon (step 6) cycles hourly by default, so `every: 3` is
three hours. Every office the standard gives bars to is founded at once, at the first cycle: its bars are
its blueprint, so it works toward them from day one instead of waiting for a founding rule
(`found_from_blueprint`, on by default; `founded_when` only applies to an office without bars).

Decide the **showcase** here too: every purpose needs a way to show its capabilities in the product's own
terms, built from the repository by the CTO and handed to the CMO as the asset it advertises. A CSS
framework's showcase is a docs site styled by the framework itself; a CLI's is a recorded run and the
projects it scaffolds; a robot's is its pictures and video on a site; a course's is a free lesson. Write
it as `showcase:` in the standard (kind, what, the build command, the index file, the patterns that
prove it uses the product, the `sources` it is rendered from, the channel that puts it online). The CTO's
guardrail gets `verify:showcase` from it and the sources become `protected`: a build task cannot pass by
rewriting the documents it renders (the write tool refuses them; a written one fails the task), while the
skill whose work is those documents declares `guardrail: {protected: []}`. The showcase's readiness is a
milestone with a handoff event: the CMO advertises it once it verifies, and prepares the material before.

### 4b. Write the standard

When the reports are in, write `benzene-standards.yaml` from `references/standard.yaml` (only the offices the
roster kept: an office without bars is never founded):

- `competitors`: name, who is behind it, URL, since.
- per office, `bars`: four to eight things the competition does, each with a one-sentence
  `statement`, a `target` (a number or yes/no), the `competitors` values observed, the `sources`,
  and a `check` wherever an instrument can measure it on the repository, chosen by what the bar
  measures: for code `lint`, `format`, `build`, `tests`, `coverage`, `audit`, `secrets`, `diff`,
  `tsc`, `node`, `command` for the project's own scripts, `measure` for a number a benchmark prints;
  for documents `sections`, `prose` (words, reading grade, forbidden phrases), `spelling`, `links`,
  `language`, `message` (a post within its channel's limit), `citations`, `document` (a deck's
  slides, a report's pages), `provenance` (every file a document cites exists, no word corrupted),
  `claims` for numbers that must be on the record, `file_pattern` for one fact a file must state,
  `size` for weight budgets; for data `parse`, `schema`, `data` (an export's
  rows and columns), `json_path`, `arithmetic` (totals add up), `identifiers`; for the web `ui`,
  `html`, `http`, `image` (pixels, aspect, bytes), `media` (a recording's duration); `hygiene` and
  `layout` for the deliverable; `image_judge` for images a vision model scores as a reader sees them
  against a design rubric (one focal visual, one headline, safe margins, `min_score: 0.7`, a Qwen
  vision model on OpenRouter). Use only an instrument this machine has or can install (the table
  of step 1b; step 6 holds the daemon's host to the same checks). A bar no instrument can measure keeps `check` empty: a human judges it, and
  the report says so. `when: heal` bars must pass before the office publishes anything; `when:
  publish` bars are checked on the material; `when: audience` bars apply once feedback steers.
- per office, `channels`: where it publishes (GitHub, npm, Bluesky, X, YouTube, a newsletter,
  Dev.to; only the accounts the interview found owned, a missing one is a COO ticket, not a channel),
  the `material` globs the office prepares (`marketing/posts/*.md`), the `access_env` the
  credential lives in, the `publish` command for one item (`{path}` substituted), `per_cycle`
  (how many go out per cycle: the audience is built gradually) and `budget_usd_month` for anything
  paid. A channel with no `publish` command lists its items for the CEO to post by hand.
- per office, `scale` and `every` from 4a, and `report: .benzene/standards/<office>.md`.
- `showcase`: from 4a, with what the CTO and CMO reports say about how the competitors show their
  product (docs sites, playgrounds, galleries, demo videos).
- `audience`: the metric and threshold at which user feedback starts to steer, justified from the
  competitors' early history in the CXO report (weekly downloads, stars, survey responses) and
  confirmed against what the CEO called an audience in the interview.

Then validate until it is sound:

```bash
benzene standards benzene-standards.yaml          # "the standard is sound" or the list of problems to fix
```

`benzene onboarding mark standard done` once it says the standard is sound.

### 4c. The genomes and the scaffold, then prove the guardrails on the small model

`benzene onboarding mark prove start`.

Write `benzene.yaml` (the CTO's genome) from the template below with the project's own checks, and
`benzene-org.yaml` from `references/org.yaml` with the purpose, `standards: benzene-standards.yaml`, the
interview's standing decisions under `resonator.decisions` and what waits for the CEO's yes under
`resonator.approve`. The standard's checkable heal bars join every office's guardrail by themselves; do not copy them.
Leave both `models:` blocks for step 5a: they follow the key, and nothing in this step calls a model.
Where the workspace holds a `harness.md` (the user's own account of the daemon's host: its coding CLIs, how each is
paid, the names of its keys), run `benzene onboarding harness` first and write the `coder:` block it prints instead of
the guess below; fix what it calls a problem with the user, and never copy a key's value from it.
Where that file has a `## Review` section, write the `resonator.worktree.pull_review` block the command prints into
`benzene-org.yaml`: the open pull requests are then reviewed at that interval against `REVIEW.md`, and one with nothing
Important open is merged only where the user wrote `merge: yes`. Run `benzene onboarding review` too: it holds
`REVIEW.md` to the limits Claude Code reads it by, and `--template` prints one in that shape where the project has none
(what Important means here, a cap on the Nits, what not to report, what to always check).
Set `coder:` there too: the organisation's own top coder, the coding CLI the Resonator runs on the daemon's
host for a bar no cell has a skill for; name the CLI you run in for now, and step 6 sets the one that host has
(`{cli: claude}` where Claude Code is installed on that host, `{cli: copilot}`
where Copilot CLI is logged in there (its GitHub token, `COPILOT_GITHUB_TOKEN` or `GH_TOKEN`, no model key),
`{cli: opencode, model: openrouter/qwen/qwen3-coder}` otherwise, or `{cli: opencode, model: opencode/glm-5.3-flash-free}`
where `OPENCODE_API_KEY` is set: OpenCode's free models serve its own CLI; `max_per_cycle: 1`). This onboarding is the
one time you build the scaffolding and the offices by hand; from then on the organisation founds its own
clusters from the skill files the coder writes under `skills/` beside `benzene-org.yaml`, and a weak
one-skill cell bifurcates its skill into narrower ones (by deliverable, by channel) and divides by itself.

Create the scaffold the bars name so that every check has a file to look at: the build output the
`size` bar measures, `docs/` with the sections the docs bar requires, `CHANGELOG.md`, `CONTRIBUTING.md`,
`ROADMAP.md`, `marketing/posts/`, `investors/pitch.md`, `finance/pricing.md`, `experience/feedback-log.md`,
each with the headings the standard requires and honest placeholder text (never a number that is
not on the record). Skip whatever already exists: an existing file is the project's, not a draft to
replace. Then prove which checks can hold a small model:

```bash
benzene standards benzene-standards.yaml --check          # the distance to every bar on this workspace
benzene standards benzene-standards.yaml --prove          # ✓ passes clean and fails spoiled  ~ not provable  ✗ fails  ? a human judges
```

Every bar that keeps a `check` ships with its proof: `.benzene/guardrails/<bar>.yaml` holds a small workspace the check
must pass and one it must fail (`check: verify:<bar>`, `pass:` and `fail:` as maps of paths to their text; `base:` when
the check reads git), unless the check runs a script of the repository that its tests exercise. A check with no proof
only advises: it never denies the offices' work. `benzene prove-guardrails .` proves them all on this host, and the
monitor proves them again every two hours:

```bash
benzene prove-guardrails .                                 # proven, misjudged or unsampled, per named check
```

A `✗` is work for the cells (the bar is not met yet); a `~` is a check that cannot tell good from
spoiled, so rewrite it (a tighter pattern, a required section) or drop its `check` and let a human
judge. Repeat until every checkable bar is `✓` or `✗`.

`benzene onboarding mark prove done` once every checkable bar is `✓` or `✗`.

## 5. The first cycle: the models from the key, the rooms, the user's yes

`benzene onboarding mark first-cycle start`.

### 5a. Pick the models from the keys that exist

The first cycle is the first step that calls a model, so this is where the key is needed, and not before.
Check the environment, in this order, and use the first that is set. Do not ask for a key if one exists.
A `harness.md` that names the host's keys answers this for the daemon's host (`benzene onboarding harness` prints the
provider and the model): write that key's row, and check the environment only for the first cycle run here.

<!-- catalog:skill-keys -->
| key present | models block to write |
|---|---|
| `OPENROUTER_API_KEY` | OpenRouter: primary, judge and scout `qwen/qwen3.7-flash` (provider `openrouter`, `price_per_mtok: [0.03, 0.13]`, as of 2026-10-12: the work, the cheapest Qwen on OpenRouter); decider `typesafe/jev-router` (as of 2026-10-04: routes each instruction to the office and cell as a typed choice); evolver `anthropic/claude-sonnet-5` (as of 2026-10-12: repairs a skill after a failed check, through the same key); for a cluster whose work is a program, primary `qwen/qwen3.7-plus` instead (`price_per_mtok: [0.32, 1.28]`, as of 2026-10-12) |
| `OPENCODE_API_KEY` | OpenCode Go: primary, judge, scout and evolver `kimi-k3` (provider `openai_compatible`, `base_url: https://opencode.ai/inference/go/openai/v1`, `headers: {x-opencode-session: "{session}"}`, `temperature: 1`, `price_per_mtok: [0, 0]`, as of 2026-12-03: every role, on the subscription); the subscription's gateway for coding agents, which takes no temperature but 1; no decider unless `OPENROUTER_API_KEY` is set as well (Jev is OpenRouter's) |
| `ANTHROPIC_API_KEY` | Anthropic: primary `claude-sonnet-5` (provider `anthropic`, `price_per_mtok: [2, 10]`, as of 2026-09-13: the work); judge `claude-haiku-4-5-20251001` (`price_per_mtok: [1, 5]`, as of 2026-09-21: scoring the work); evolver `claude-opus-5` (`price_per_mtok: [5, 25]`, as of 2026-09-13: repairs a skill after a failed check) |
| `OPENAI_API_KEY` | OpenAI: primary and judge `gpt-5-mini` (provider `openai`, as of 2026-09-21: the work and its score); evolver `gpt-5` (as of 2026-09-21: repairs a skill after a failed check) |
| none, but `ollama` on PATH | provider ollama, primary and judge the largest local model `ollama list` shows (`bza --adopt` writes `qwen3`), `price_per_mtok: [0, 0]` |
| none | ask once: "Which key should Benzene use: OpenRouter (`qwen/qwen3.7-flash`, $0.03 / $0.13 per Mtok), OpenCode Go (`kimi-k3`, the subscription, nothing per token), Anthropic (`claude-sonnet-5`, $2 / $10 per Mtok), OpenAI (`gpt-5-mini`), or a local server?" |
<!-- /catalog:skill-keys -->

With both `OPENROUTER_API_KEY` and `OPENCODE_API_KEY` set, write OpenRouter's models and give every role Go's Kimi
as `fallback_models` (one anchored spec, aliased on each role, as `benzene-org.yaml` in the Benzene repository
does): OpenRouter's free tier is a thousand requests a day for the whole account, and the 429 that names
that cap rests the free ids until the reset while the roles run on Kimi. OpenCode's free models
(`*-free`) answer only the OpenCode client, never a plain API call: they fit the `coder:` below (the
`opencode` CLI runs them), and a role runs on them through `provider: opencode_cli` (every call goes through
`opencode run` on the host; `cell_coder: {cli: opencode, model: opencode/glm-5.3-flash-free}` in `benzene-org.yaml`
puts every office's cells on the same CLI), which is how an organisation runs on nothing but the free tier.

The cells run on the cheap model. Everything below is designed so a small model can be held to
the standard by deterministic checks, which is why the research and the proof come first. Cheap is
not free: on Benzene's own organisation the free Nemotron spent its whole budget on reasoning and
returned no content, so the CTO closed none of its tasks in five cycles, while `qwen/qwen3.7-flash`
did them at the price in the table. Give a cluster whose work is a program the stronger Qwen of the
table (`bza ... --provider openrouter --model qwen/qwen3.7-plus`) and keep flash for the rest.

Write the `models:` block into `benzene.yaml` and `benzene-org.yaml` (copied, as the template there says).

### 5b. Build the office rooms

**Build the office rooms: part of the onboarding, for every office, before the first cycle.** Do not leave
an office's material for the Resonator to start: you have the research now, so write each room's material
yourself (the coding CLI you run in is the initial scaffolding; the harness then works toward the bars from it). Every
office prepares material that does not go out until the CEO grants access, so the human needs to see it as
it will look. `benzene rooms` renders each office's files into a
room under `site/offices/<office>/`, hosted with the site: every item as its channel shows it, whether it
is held, ready or for a person to post, and which of the office's bars pass. The cells write only the
source files; the rooms are rendered by code, never by a model.

| office | the room shows | the files it reads |
|---|---|---|
| COO | the tickets a human has to finish: access to grant, bars only a person can judge, tickets the COO filed | `operations/tickets/*.md`, `ROADMAP.md` |
| CMO | the profile, a replica of every post as its channel shows it (with the channel's character limit), the email templates, articles, comparison pages, the launch plan | `marketing/profile.md`, `marketing/posts/*.md`, `marketing/email/*.md`, `marketing/articles/*.md`, `marketing/compare/*.md`, `marketing/launch.md` |
| CXO | the UX model, the ecosystem, the simulated beta-test reports, the feedback log | `experience/ux-model.md`, `experience/ecosystem.md`, `experience/beta/*.md`, `experience/feedback-log.md` |
| CFO | the business model, pricing, the financial projection, the legal basis | `finance/business-model.md`, `finance/pricing.md`, `finance/projection.md`, `finance/legal.md` |
| CIO | the investor listing, the leverage scores, the pitch | `investors/listing.md`, `investors/scores.md`, `investors/pitch.md` |

Write every office's material now, from its `.benzene/standards/<office>.md` report and its section of
`.benzene/interview.md` (the CEO's answers are the facts, the competitors' values their context), with sources; label a number
that is not on the record `SIMULATED` or `target`; file a COO ticket (`operations/tickets/<office>-<what>.md`)
for every decision only a human can make (a licence, prices, an account) and for every question the
interview deferred. Run one subagent per office in
parallel, as in step 3. The scaffold then fills only the gaps (it creates what is missing and never
overwrites), and no room may be left "not prepared yet" when the onboarding ends:

```bash
benzene rooms benzene-standards.yaml --scaffold      # missing material files, with the headings the rooms read
benzene rooms benzene-standards.yaml                 # site/offices/: one room per office and an index
```

Put `rooms: site/offices` under `resonator:` in `benzene-org.yaml` so every cycle rebuilds them from what
the cells wrote, and host them with the site under the project's own domain at `/offices/`, behind the
host's own access control (the basic-auth snippet in `references/daemon.md`), `noindex`, never linked from
a public page: the rooms are drafts for the CEO, not public knowledge. Show the user the room
index and the COO room's tickets first: they are what the human must finish.

### 5c. The user's yes, then the first cycle

Stop here once and ask. Name the files written so far, what the first cycle will do per office, and what
it will cost (the model calls of one routine per office; nothing on free or local models). Run it only on
the user's yes: it founds every office with a blueprint and gives each its first routine, and the CTO heals
against the bars:

```bash
bza benzene-org.yaml . --resonate   # the first cycle: every office founded, each does its routine
bza --max-tasks 3            # the verifiers discover the work; the small model fixes what fails
bza --standards              # phase: healing · N/M bars pass
```

Show the user the report (office, skill, guardrail score, verified or not, cost) and the bars table.
If a verifier errors because a tool is missing, fix the manifest, not the project. If the provider
returns 429 or 503, say so and stop; do not retry in a loop.

`benzene onboarding mark first-cycle done` once the report shows a verified result (a task its guardrail
passed); if nothing verified, the step stays open: fix what the report names and run `bza --max-tasks 3` again.
Then run `benzene onboarding status` and show it: the minutes per step and the time to this first verified result.

## 6. The daemon's host, last: start the daemon there

`benzene onboarding mark host start`. An organisation lives only while a daemon cycles it, so never
end the onboarding with one that is not running. Ask now, once, which host runs the daemon: a VPS or
VM the user gives you (its ssh address), or this machine only when it is Linux or macOS and stays on.
A Windows workstation runs the coding CLI and the operating commands, never the daemon. On that host,
run the preflight and install Benzene as in step 1 (over ssh when it is another machine; the same
wheel, in a `.venv` if the preflight chose one), then hold the standard and the genomes to its
instruments, and install what the check names:

```bash
benzene instruments . --for benzene-standards.yaml   # every check of the standard and the genomes has its tool here; exit 1 while one lacks it
benzene instruments . --install                      # the commands that complete it, for this host's package managers; run them, then the check again
```

A check whose instrument cannot run there (✗ after the install) loses its `check` in the standard (a
human judges that bar) and `benzene standards benzene-standards.yaml --prove` runs again. Set `coder:`
in `benzene-org.yaml` to the coding CLI that host has (step 4c names the choices).

Then size the worker pool for that host. The daemon's offices are consumers of one queue, and
`resonator.workers` is the most items that run at once: the prompts, the routines and the builds, any
office's. A number picked without the host (sixty, on 2026-11-02) left most workers idle while bursts of
takes overloaded the machine. The takes are spaced now and an office bounds its own prompts (`max_runs`
of one office in flight), so a wide pool no longer bursts; what it still does not know is the model
servers' slots. Run on the host:

```bash
benzene workers . --probe            # the host's CPUs and memory, where each model runs, the ceilings and the pool
benzene workers . --probe --write    # the same, then workers: ${BENZENE_WORKERS:-N} under resonator: in benzene-org.yaml
```

The pool is the least of four ceilings, and the command prints each with its reason:

| ceiling | from | why |
|---|---|---|
| cpu | CPUs / 0.4 (half the CPUs when the primary or judge model runs on this host) | a run adds about 0.4 to the load: its checks, git and the coder CLI |
| memory | (available MB − 1024, or − 1536 when the swap is nearly full) / 170 | a run holds about 170 MB |
| models | 1.5 × the parallel slots of the LAN or local servers of the primary, judge and reviewer (`--probe` asks LM Studio) | runs beyond the slots wait in the model server's queue and time out there; a hosted API sets none |
| demand | 2 × the founded offices | a COO build runs its plan's steps while the routines go on |

The per-run numbers come from one day of a 4-CPU, 11.9 GB host whose models run on the LAN
(`docs/design/worker-sizing.md`). Write the result as `${BENZENE_WORKERS:-N}`, so the host's
environment file can change it without an edit to the repository, and tell the user which ceiling set
it: the memory one means the host is the limit, the models one means more slots on the model servers
would buy throughput, the demand one means the pool is as wide as the work. The daemon also holds a
worker back at runtime (`workers_adapt`, on by default): no new item is taken while the one-minute load
is over 1.25 per CPU or less than 1024 MB is available, nor within 15 s of the last take, unless nothing
runs. Re-run `benzene workers` when the host, its memory or the model servers change.

A wider pool does not help work that lines up at one cell: a cell runs one task at a time, so a series of
like tasks routed to the one cell that carries the skill (a hundred posts, one file each) runs one by one
while the next model of that cell's chain idles. `spores:` is for that line, and it is off until the
organisation file sets it, on the organisation or on one office:

```yaml
offices:
  - office: cmo
    spores: {max: 2, skills: ["*article*"]}   # only the cells carrying a skill of this pattern
```

A task that finds its cell busy then runs at once on a copy of the cell (its skills, its guardrail, its
judge) led by the first of the `fallback_models` of the cell's working model, and the copy is dropped when
the task ends. The cell reports the task and carries its cost and earnings; the copy learns nothing, so the
cell's efficacy stays the measure of its own work. Set it only for tasks that do not touch each other's
files, set `max` to the free parallel slots of the model the spores lead with (beyond them the wait only
moves to that server's queue), and know that a spore buds only when its task works in another tree than
the cell's own task, which takes worktree runs (`resonator.worktree`): two tasks of one cell never write
into one tree (`docs/architecture/spores.md`).

Then set the daemon up there from `references/daemon.md` (a systemd unit on Linux, launchd on
macOS), with the model key in the service's environment and never in a file of the repository.

The unit, its environment file and an apt or dnf install need sudo, and a command run from inside the
coding CLI (Claude Code's `!`) has no terminal to ask for the password. Write every root step into one
script (`benzene-daemon-setup.sh` in the project, shown to the user first) and ask the user to run one line
in a terminal of their own: `sudo sh ./benzene-daemon-setup.sh`. Keep every line you ask a user to paste
under 80 characters: a longer one wraps on paste and breaks.

Before you start it, say what the tunnel publishes and start it only on the user's yes: a view link anyone
holding it can open (the live graph: the offices, the cells, the task titles and their scores) and an
owner link that can approve changes, both served through benzene-agent.org. Without `--tunnel` the graph
stays on the host (`http://127.0.0.1:3110`).

```bash
benzene serve . --cycle-every 3600 --tunnel benzene     # the live graph on benzene-agent.org, no account
```

The daemon cycles at once when the record has no cycle yet, or when the last cycle is older than its
period: that first cycle founds every office with a blueprint and gives each its first routine, whatever
its cadence, so nothing stays dormant. It prints a view link to share and an owner link to keep: give the
user both, with their tokens, and say that `benzene links .` prints them again any time (they do not change
on restart).

Then run `benzene doctor` on that host and read it to the user. Every required row must be ✓ (this
machine first: python, path, git, network, a coding CLI signed in; then manifest, key, standard, record,
offices, resonator, daemon, rooms, tools: every check of the standard and the genomes has its instrument on
this host); a ✗ names its fix, so apply it and run it again until it says "everything is running". The rooms index shows the same verdict. From here the
organisation heals unattended: every cycle each founded office works toward its heal bars and prepares
its material (the code, the posts, the pitch, the pricing page, the feedback plan). Nothing is
published yet: the outbox holds it, and `bza --outbox` shows what waits and why.

`benzene onboarding mark host done` once `benzene doctor` says everything is running, then show
`benzene onboarding status` one last time.

## 6b. Ask whether to monitor it, and what that costs

Once the daemon runs, ask the user, in one message: "Do you want me to watch the organisation every two hours?"
Say what it does and what it costs before they answer:

- every two hours `benzene monitor` reads the record (runs passed and failed, refusals, the queue, the organisation's
  pull requests) and writes `.benzene/monitor/latest.md`: **no model is called for that, so it costs no tokens**;
- only when the report finds something that needs a person (the daemon down, no run passing, refusals, tracebacks, a
  pull request to review) is this CLI started, headless, on the `benzene-monitor` skill; a quiet run starts nothing;
- every run the agent makes is measured (its tokens where this CLI reports them, its time always):
  `benzene monitor . --usage` shows what monitoring spent over the last week, so it never costs more than it saves.

On yes: `benzene monitor . --schedule --every 2 --agent <this CLI: claude, codex, opencode, copilot or antigravity>`
(the machine's own timer: systemd or cron, launchd, Task Scheduler). On "only the report": the same without `--agent`.
On no: nothing; say they can start it later with the `benzene-monitor` skill (`/benzene-monitor` in Claude Code).

## 7. Ask for access, one channel at a time, when the inbox asks

When an office is healed (its heal bars pass) the inbox carries "access needed for `<channel>`: N
item(s) ready to publish" with the environment variable the channel needs. Only then ask the user
for that credential (a GitHub token, an npm token, a Bluesky app password, a YouTube OAuth, a
newsletter API key) and put it in the daemon's environment, never in a file of the repository.
A channel whose command needs no credential is granted with `bza --grant <channel>`. Items go out
`per_cycle` at a time under the channel's monthly budget; the cycle report and `bza --outbox` show
each one as published, failed or manual.

## 8. Build the audience, then let feedback steer

Posting is gradual by design (`per_cycle`, the budget). Until `audience.at_least` is reached the
CXO sits its cycles out and metrics are recorded but held; `bza --status` shows the phase: `healing`
→ `prepared` (material waits for access) → `publishing` → `evolving` (feedback steers). Report the
metric with a real instrument when one exists (`bza --metric weekly_downloads=1200`); the CXO's
user panel takes over from there, and the COO proposes features from what
users say instead of only from what the competition does.

## The sequence: what every bar goes through

Benzene weighs every piece of work in one order, and so do you when you operate it: (1) is there a bar in the
standard for this office and purpose; (2) does the competition have it, with a measured value and a source;
(3) is the target 1.0 (the competition's value) or 1.1 (better, as a `stretch` with its own check); (4) how big
is the work: a cell with a skill that owns the bar heals against it and self-divides when weak (a one-skill
cell first bifurcates the skill into narrower ones along its own tasks, then divides), and a bar no cell has
a skill for is a **cluster request**: the organisation's own coder answers it when `coder:` is set on the
manifest, else it waits for you (`cluster-requests.md`, the inbox): you build the skill, its guardrail and
the cells (`/benzene-cluster` in Claude Code). `bza --sequence` shows the verdicts.

Name the owner on the bar (`skill: docs-site`) and on the showcase (`showcase.skill`): a skill-owned bar joins
only the guardrail of the cells that carry the skill, so the core cells are not failed on work they have no
skill for. Write every `command` check so that its tool's output reaches the cell (never `>/dev/null`): a cell
that cannot see the error cannot fix it. An office with two or more cells briefs before it routes: one bare
step per cell, with its files and its check, the human's words carried as the intent (`brief:` on the
organisation manifest; a brief naming a cell, file or check the office lacks is discarded and the instruction
is routed whole).

## The `benzene.yaml` template (step 4c)

```yaml
name: <project-name>
description: "<one line from the README>"   # quoted: a colon inside an unquoted value breaks the file ("mapping values are not allowed here")
system: |
  You are a Benzene cell that works on <project-name>: <what it is, one sentence>.
  Every file you write is checked by the project's own tools before anyone reads it.
  Be exact: never invent files, links, numbers or APIs. Follow the active skill's procedure.
skills:
  - name: <main-work>               # e.g. build, write-docs, add-feature
    description: <what a task of this kind is>
    triggers: [<three or four words a task of this kind contains>]
    instructions: |
      1. list_workspace_files, then read_workspace_file what the task names.
      2. Make the change: edit_workspace_file for a passage of an existing file (old copied exactly, new the
         change), write_workspace_file only for a new file; never write an existing file whole, and keep every
         other file unchanged.
      3. Answer with the files you wrote and what the checks should now say.
tools: [ask_operator]
models:
  - {role: primary, provider: <provider>, id: <model>, api_key_env: <KEY_ENV>, price_per_mtok: [<in>, <out>]}
  - {role: judge,   provider: <provider>, id: <model>, api_key_env: <KEY_ENV>, price_per_mtok: [<in>, <out>]}
  - {role: evolver, provider: <provider>, id: <stronger model>, api_key_env: <KEY_ENV>, price_per_mtok: [<in>, <out>]}
  # - {role: decider, provider: openrouter, id: typesafe/jev-router, api_key_env: OPENROUTER_API_KEY}
guardrail:
  verifiers:                        # the project's own checks; the standard's heal bars are added by the organisation
    - {type: tests, name: "verify:test", cwd: "."}                                   # the project's own suite: npm test, pytest, go test ...
    - {type: tsc, name: "verify:types", cwd: "."}                                   # only with a tsconfig.json
    - {type: node, name: "verify:imports"}                                          # only for JavaScript projects
  require_written_files: true
  review: {reviewers: 2, confirm: true, max_rounds: 3}   # the review tier (below); leave it out for a cell that writes prose only
  pass_threshold: 0.70
  max_cost_usd: 0.50
homeostasis:
  heal_max_attempts: 3
  divide_below: 0.66
  evolve_below: 0.80
```

The original you write stays as written. Benzene appends a `cluster:` block under it as the cell
heals, evolves and divides; never edit below that line, and never delete it.

The review tier (`guardrail.review`) treats every coding cell's attempt as a pull request: once the
verifiers pass, reviewers who see only the task and the diff hunt for real bugs, a separate vote
confirms each finding, only confirmed bugs of a blocking severity come back (as a class, with every
place it occurs), rounds are capped at `max_rounds` and after them what is left is for a person. The
depth follows the risk of the paths touched, never the author: docs get one reviewer, CI workflows,
installers, auth and billing always get the security reviewer. Write a `REVIEW.md` beside the genome
with the review comments that keep repeating on this project (the way `AGENTS.md` holds the setup and
the checks): every reviewer reads it, and so does the coding cell before it answers. A `reviewer`
model role takes the review calls; without one the judge's model does.

## Operating commands (after onboarding)

| the user says | run |
|---|---|
| run / fix / do X | `bza -i "X"` (queued as a prompt for the COO; the cycle that takes it runs it) |
| hand part of a request to the organisation, do the rest here | the `bza` skill (`/bza` in Claude Code): check `.benzene/`, split by your model's tier, `bza --submit`, report |
| status / phase | `bza --status` (offices, treasury, the phase against the standard) |
| is it running? / why not | `benzene doctor` (this machine: python, PEP 668, PATH, git, network, each coding CLI and its sign-in, the keys' names, OpenRouter's credit; then manifest, key, standard, record, offices, resonator, daemon, rooms, tools; every ✗ names its fix; exit 1 while a required row fails; `--fix` the safe fixes) |
| what can this host check? / a check's tool is missing | `benzene instruments .` on the daemon's host (`--for benzene-standards.yaml` for the standard's checks, `--install` for the commands) |
| bars / distance to the competition | `bza --standards` (`--prove` for the proof) |
| resonator | `bza --resonate` |
| inbox | `bza --inbox` |
| approve prop_… | `bza --approve prop_…` |
| outbox / what waits to be published | `bza --outbox` |
| grant access to a channel | `bza --grant <channel>` (after the credential is in the daemon's environment) |
| publish now | `bza --publish` |
| report a real number | `bza --metric <name>=<value>` |
| graph | `bza --graph` then open `.benzene/graph.html` |
| loops | `bza --loops` |
| guardrails of a cell | `benzene --root .benzene guardrails <cell_id> [--scout --ask]` |
| live graph / dashboard | `benzene serve . --cycle-every 3600 --tunnel benzene` (or `--tunnel cloudflared`, `--domain`); it cycles at once when a cycle is overdue; give the user the view URL, keep the owner URL |

Read `.benzene/inbox.md`, `.benzene/resonator.json` and `.benzene/outbox.json` for the record;
`benzene.yaml`'s `cluster:` block for how the cell evolved; `.benzene/standards/*.md` for what the competition
does. Report costs from the ledger, never estimates.
