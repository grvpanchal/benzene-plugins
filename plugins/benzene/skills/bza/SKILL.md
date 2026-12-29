---
name: bza
description: The edge of a Benzene organisation from this coding CLI. Check the project's harness (.benzene/), split a request between what this agent does now and what the organisation's COO queues as items with acceptance criteria, submit the items with `bza --submit`, do your own part, report the ids and where to watch. Use when the user asks to hand work to Benzene, queue it for the COO, split a request between you and the organisation, or says "/bza" or "bza submit".
---

# /bza: adopt, split, submit, report

You are the agent at the edge of the organisation: the one with the user, in this repository, now. The
organisation's COO is the only scheduler; its planner takes what you submit in the cycle it arrives and the
room runs a prompt ahead of its events and routines. Your part is to read the harness, split the request by
what your own model can do well here, hand the rest to the COO as items, do your part, and report.

Everything you run is a `bza` entry point. You never schedule, start an office, run a cycle, hold a key or a
channel credential, touch a worktree the organisation holds, or write anything under `.benzene/` except
through `bza --submit` and `bza --close`.

## 1. Adopt: check the harness

```bash
ls .benzene 2>/dev/null && bza --status       # the record, the host's capacity, the queue
```

- **No `.benzene/`**: the project has no harness. When the user wants the organisation (offices, a standard,
  the Resonator), hand over to the `benzene` skill's onboarding (purpose, research, standard, genomes, first
  run). When they only want the record so that work can be queued, run `bza --adopt`: it writes `.benzene/`, a
  `benzene.yaml` for the project's own cell from the keys present (the provider and the model, never a key)
  and `.benzene/capabilities.yaml`; it rewrites nothing that exists.
- **`.benzene/` present**: read, in this order, and work as part of the organisation, not beside it:
  1. `benzene-org.yaml` (the offices, their routers, `resonator:`) and `benzene-standards.yaml` (the bars each
     office is held to; the CEO's and the research's, never yours to edit);
  2. `bza --status`: the capacity the COO wrote at its last cycle (`.benzene/capacity.json`: which offices
     are `ready`, `cooling` until when, `busy`, `no_tools`; how wide the cycle runs) and the queue (what runs,
     what waits and why); an office that is cooling gets nothing today;
  3. `.benzene/queue.jsonl`'s open items, `bza --inbox` (proposals pending, approvals, alerts, questions
     climbing from a room) and `bza --rooms` (each room's state and what runs there): do not edit a file an
     open item names in `files` or a change holds in a worktree, do not build what a pending proposal will
     build, and do not redo what a hibernated item will resume.

## 2. Split the request by your model's tier

Know the tool you run in and the model you run on; every item you submit says so in `by`:
`claude:<model id>`, `opencode:<provider/model>`, `codex:<model id>`, `copilot:<model id>`. Then read the tier from the card below,
or from `.benzene/capabilities.yaml` when the project has one (its patterns match the model id; the first
tier that matches wins, `default` when none does). Unknown is `small`: take less, queue more.

| tier | your model, for example | your own part, done here now |
|---|---|---|
| large | `claude-opus-*`, `gpt-5`, `qwen3.7-plus` | a change across up to eight files with its tests, one check run (`python3 -m pytest -q <the test>`) |
| medium | `claude-sonnet-*`, `gpt-5-mini`, `qwen3-coder`, `kimi-k2*`, `qwen3.7-flash` | one module and its test, up to three files, one check run |
| small | any `:free` or `-free` model, local models up to 32b | one file and one check: the size of a card in `evals/opencode/cards` |

The split sorts the request into:

- **Your own part**: what fits the tier and needs nothing of the host. Register it first as an item of kind
  `agent` naming the files you will touch, so the planner reserves them and no office builds the same thing;
  then do it in the repository, run the check, and `bza --close <item id>` when it is done (the files are
  released; a prompt that named one of them waits until then).
- **The COO's items**: office-sized tasks with acceptance criteria (kind `run`, one per office: `cto` builds and
  fixes, `cmo` writes the material, `cxo`, `cfo`, `cio` as the request needs; no office named: the COO plans
  it), sized by the capacity: nothing for an office that is cooling or short of a tool; anything
  long-running, cross-office, held to the standard's bars, or needing the host's tools and credentials.
- **Events to raise**: kind `event` with the chain's id, when the request is a crisis the organisation has a
  chain for (`bza --events` lists them once events are on).

An item is a JSON object:

```json
{"kind": "run", "office": "cto", "instruction": "add a version subcommand with a test",
 "acceptance": ["python3 -m pytest -q tests/test_version.py"], "files": ["src/version.py", "tests/test_version.py"],
 "by": "claude:claude-sonnet-5"}
```

Kinds you may submit: `run` (an office task; a prompt once it reaches a room, run ahead of the routines),
`agent` (your own part: the reservation, `files` required), `event`, `resume` and `abandon` (a chain or a
hibernated item by its id), `approve` and `reject` (the CEO's, only on the CEO's word). `preempt: cancel` on a
`run` asks the room to drop, not hibernate, the work it interrupts; without it everything interrupted
resumes. `cell` pins a living cell of the office; `acceptance` is a list of commands the work must pass.

## 3. Submit, then report

```bash
bza --submit item.json                    # one per item; `-` reads the item from stdin
bza --close item_7f3a2b1c                 # your own part is done: its files are released
```

`--submit` appends the item to `.benzene/queue.jsonl` and prints `queued <id> [kind/office] by <you>` and who
runs it: the daemon that serves the record (`.benzene/serve.json`) takes it in its next cycle, now when
`BENZENE_TOKEN` carries its token (the skill wakes it through `/api/wake`); without a daemon, `bza --resonate`
runs the cycle that takes it. Nothing runs in your terminal. An item the organisation cannot take is refused
with the reason (no such office founded, nothing to do, prompts off) and you tell the user.

Then do your own part, close its item, and report: the item ids and their offices, what you did yourself and
the checks you ran, and where to watch (`bza --status` for the queue and the capacity, `bza --inbox` for the
results and anything that waits on the CEO, `bza --rooms` for the rooms, the inbox page of the daemon). Costs
come from the ledger, never estimates.
