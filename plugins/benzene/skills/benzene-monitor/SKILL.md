---
name: benzene-monitor
description: Watch a Benzene organisation every two hours, from any coding CLI. Run `benzene monitor` (runs passed and failed, models, provider refusals, the queue, open pull requests, what needs a person), fix a failed beat first, review the organisation's pull requests (merge the good ones, label the rest `changes-requested` with the reasons so the office reworks them on the same branch), and report in a few lines. Activates the two-hourly schedule on request. Use when the user asks to monitor Benzene, check the organisation, start or stop bi-hourly (two-hourly) monitoring, or says "/benzene-monitor".
---

# Benzene monitor: every two hours, report and act

You watch the organisation in this repository (its record is `.benzene/`, its daemon is `benzene serve`). Each run:
read the report, act on what needs a person, then say what you found in a few lines.

## 1. Read the report

```bash
benzene monitor . --hours 2            # or read .benzene/monitor/latest.md when the timer wrote it
benzene monitor . --hours 2 --json     # the same, for numbers
```

It reads files only and never opens a Resonator, so it is safe beside the daemon. Never run `bza --inbox`,
`bza --resonate` or `bza --add-note` beside a running daemon to "look": a decision or a note goes through the daemon's
inbox page or its API (`/api/note`, `/api/approve`); `bza --submit` is the safe way to queue work.

## 2. Act, in this order

**Started by the timer** (the request says so, and no one is watching): never merge, close or push anything, and never
deploy. Review and write the review as a comment; label a request that needs changes `changes-requested`; leave merging
to the reviewer the user named. (2026-11-24: the first unattended run merged a defective change on a small local model;
it was reverted.) Everything below that merges, closes or deploys is for a run a person started.

1. **The daemon was stopped on purpose** (the report says so): leave it down and say so. A person stopped it and only a
   person starts it again. (2026-12-19: a run started the daemon the CEO had stopped for work on the GPUs.)
   **The daemon is not running** otherwise: run `benzene doctor .`, fix the cause it names, start the daemon the way this host
   runs it (a systemd user unit, a service, `benzene serve . --tunnel benzene`), and check `benzene monitor` again.
2. **A failed beat is fixed first**: when no run passed in the window, or tracebacks or provider refusals appear, find
   the cause before anything else (the failing runs' notes in `.benzene/resonator.jsonl`, the daemon's journal). A defect
   in the framework is a pull request with a test; an outage of a provider is said, not "fixed".
3. **The organisation's pull requests** (the report marks them; their branches start `benzene/`): read each diff whole.
   Read it with `gh pr diff <n>` and `gh pr view <n>`. Run the project's checks on the branch (its CI, or
   `python -m pytest -q`) in a worktree of its own (`git worktree add --detach <a temporary folder> origin/<branch>`,
   removed after), never by checking the branch out here: the daemon works in this checkout, and on 2026-12-05 a
   review's `gh pr checkout 797` left it building on that request's branch.
   - Good: `gh pr merge <n> --merge --delete-branch`.
   - Fixable: write the review as a comment (each defect, and what to change), then
     `gh pr edit <n> --add-label changes-requested`. The daemon reads the label, gives the office your comments, and the
     office reworks it **on the same branch**; the fix lands on the same request. (GitHub refuses a "request changes"
     review on a request your own account opened, so the label is the signal.)
   - Wrong at the root (the work should not exist): `gh pr close <n> --comment "<the reasons>"`.
   Never merge what you have not read, and never push to an organisation branch yourself.
   - Set aside by the user (they said to ignore it for now): `gh pr edit <n> --add-label on-hold`. The report still
     lists it, but it no longer counts as needing a person, so it never starts the agent on its own.
4. **The screening** (the report's "Screening: what denied the work"): every run the checks, evals, judges or
   reviewers turned down in the window, sorted three ways.
   - **The work's** (a judge's missed criterion, a verify check the change does not pass, a reviewer's words): nothing
     to do. The report writes them to `.benzene/monitor/corrections.json` and the daemon gives each office its lines in
     every run of the next round, until the next report replaces them (they lapse on their own after three windows).
   - **The host's** (a provider that never answered): the model server or the host's network is fixed, never the
     offices; the empty answer's other failures (`min_length`, `json_schema`) are not counted against the work.
   - **The gate's** (a ceiling that stopped work every check passed, or one check denying several unrelated tasks the
     same way): the guardrail is the defect, not the agents. With a person: a framework pull request with a test that
     makes it judge the work (a failure unrelated to the work is advisory; a ceiling fits the host's models). Started by
     the timer: name it in your report and leave it.
5. **The guardrail proof** (the report's "Guardrail proof"): every named check (`verify:*`, from the standard's bars
   and the genomes) is proven on this host at each timer run, by its samples or by the tests of the script it runs,
   into `.benzene/guardrail-proof.json`; the daemon reads it, and a check that is not proven only advises: its finding
   reaches the agent, it denies no work. Run `benzene prove-guardrails .` to see the table.
   - **Without a proof** (`unsampled`): write `.benzene/guardrails/<name>.yaml` (the check's name without `verify:`):
     `check: verify:<name>`, `why:` one line, `pass:` a workspace the check must pass and `fail:` one it must fail, each a
     map of file paths to their text (`base:` too when the check reads git: committed first, the other written over
     it). Keep each small and real: the good one is work a careful office would write, the bad one the defect the
     check exists for. Then `benzene prove-guardrails .` until it says `proven`. The files a check reads are the ones
     its command or its `files:` names (a marketplace manifest, the installer): read the check before writing a
     sample, never guess a file it does not open. A sample that is not `proven` when you stop is deleted, not left:
     an unproven sample makes the check read as misjudged, and an untracked file blocks the next deploy's merge
     (2026-11-27: five invented `plugin.yaml` samples did both).
   - A check that cannot have a sample here (a vision judge, a binary file, a toolchain the host lacks) is named in
     your report and left: `tests/test_guardrail_proof.py` lists those in `UNPROVEN`.
   - **Misjudged** (it fails its good sample, or passes its bad one, or its script's tests fail here): the check is the
     defect, or the host lacks what it runs. Fix the check in the standard or the genome (with a person: a pull request),
     never the sample to fit it.
   - Started by the timer: write the samples and prove them, never commit or push; name what you wrote in your report.
6. **Deploys**: a merged framework change reaches the daemon only when it is reinstalled and restarted. Restarting
   cuts the runs in flight, so batch merged changes and deploy with the daemon stopped for the whole upgrade.

## 3. Report

A few lines for the user: the pass rate (last two hours, and since the daemon started), refusals and tracebacks, the
screening's gate denials (each guardrail that turned down sound work) and how many corrections the offices were given,
the guardrail proof (how many named checks are proven, the samples you wrote),
the pull requests merged, labelled or closed and why, anything fixed, anything left for them. No keys, tokens or
links with a token in them, ever.

## Turning the two-hourly watch on and off

Pick what fits the host the user is in:

| Host | Two-hourly, while you are open | On the machine's own timer (unattended) |
|---|---|---|
| Claude Code | `/loop 2h /benzene-monitor` | `benzene monitor . --schedule --every 2 --agent claude` |
| Codex CLI | (no built-in timer) | `benzene monitor . --schedule --every 2 --agent codex` |
| OpenCode | (no built-in timer) | `benzene monitor . --schedule --every 2 --agent opencode` |
| Copilot CLI | (no built-in timer) | `benzene monitor . --schedule --every 2 --agent copilot` |
| Antigravity | (no built-in timer) | `benzene monitor . --schedule --every 2 --agent antigravity` |

`--schedule` installs a systemd user timer (else a crontab line) on Linux, a launchd agent on macOS, a Task Scheduler
task on Windows. Each run writes `.benzene/monitor/latest.md` with no model call, so a quiet run costs no tokens; the
chosen CLI is started headless on this skill **only when the report names something that needs a person**, its output
in `.benzene/monitor/agent.log`. Without `--agent` the timer only writes the report.

Monitoring must not cost more than it saves: every agent run is measured (its tokens where the CLI reports them:
Claude Code, Codex and OpenCode; its time always) and `benzene monitor . --usage` shows the last week's checks, the
runs that started an agent, the tokens and the cost. When a run of yours is started by the timer, keep it short: act on
the report's "Needs you" lines only, read no more than they need, and stop. Stop it with
`benzene monitor . --unschedule`. A timer does not run in the user's shell: when the CLI needs variables (its
model endpoint, its key), add `--env-file <the file that already holds them>` (repeat it for several, a later one overriding) and each run loads
them first; the files are read where they are, never copied. The timer keeps the PATH of the shell that scheduled it,
so schedule from a shell where `benzene` and the CLI are on PATH. Ask the user before installing a timer: it runs on their machine with their
CLI's credentials.
