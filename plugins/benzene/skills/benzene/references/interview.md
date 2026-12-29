# The interview: grill the CEO, one office at a time

Step 2 of the skill, after the purpose (step 1) and before the research (step 3), the standard and its proof
(step 4), the first cycle (step 5) and the daemon's host (step 6, last). The purpose says what to build; it does
not say which offices the organisation needs, nor what only the CEO knows: who it is for, which accounts exist,
what it may spend, what it never does. No competitor's page answers those (step 3 researches the competition, not
the CEO), and a scaffold that guesses them fills every room with plausible material the CEO then has to undo. So
before anything is researched or written, grill the CEO, inside the CLI you run in, the way a demanding co-founder would: one
pointed question per message, until each office the purpose requires is settled or deferred on purpose. The
answers are written to `.benzene/interview.md` as they come and bound every later step: the research briefs,
the standard's offices, channels and audience, the material of the rooms, the organisation's standing decisions.

## The rules

1. **One question per message, then wait.** Never a numbered list of questions, never two in one breath. The
   CLI is a conversation: each question is a turn, and the answer decides the next question.
2. **The roster first.** Read the purpose and say which offices it requires, one line of reason each, and which it
   does not; then ask what is wrong. Only the offices kept are interviewed, researched, given bars and rooms.
3. **Every question says what it decides and what the default is.** "Which accounts do you own today? That decides
   the CMO's channels; without an answer I keep GitHub only." A default is a proposal to push back on, never a
   decision taken in silence.
4. **Push back once on a vague answer, with the reason, then take the sharpest version offered.** "Developers" is
   not an audience; "soon" is not a date; "the best" is not checkable; "professional" says nothing about a voice; an
   account the CEO does not own is not a channel yet. One push-back, not an argument.
5. **Never ask what you can read or will research.** The key is read from the environment, and asked for only at
   step 5 when the first cycle needs one; the daemon's host waits for step 6; the stack, the build
   and the test commands are in the repository; the competitors' numbers are the research's. Ask only for
   decisions, assets owned and constraints: what only the CEO knows.
6. **"Later" is an answer.** The row is marked deferred, the material marks the value `target` or `SIMULATED`, and
   step 5 files a COO ticket for it (`operations/tickets/<office>-<what>.md`, owner the CEO). "Enough, decide the
   rest" ends the interview: every open question takes its default, and each default is a ticket.
7. **Budget it.** Three to five questions per office; a full roster of six is twenty to twenty-five questions,
   a quarter of an hour. Stop an office when its table has no blank that matters.
8. **Write as you go.** Append each answer to `.benzene/interview.md` before the next question, so nothing is lost
   when the session ends. At the end read the file back in one message, the only message with more than one item,
   and ask once what to correct before step 3.
9. **Never a credential.** The questions ask which accounts and keys exist, never for their values; a key pasted
   into the chat is written nowhere (steps 6 and 7 put keys in the daemon's environment).

## The roster

| office | required when | default from the purpose |
|---|---|---|
| CTO | always: something is built, at the least the showcase (step 4a) | yes |
| COO | always: the plan is one voice, and someone files the tickets a human finishes | yes |
| CMO | the purpose reaches an audience: users, readers, buyers | yes, unless the product is for the CEO alone |
| CXO | users answer back, on any channel | as the CMO |
| CFO | money comes in or goes out: prices, sponsors, a paid channel, a licence chosen for a sale | yes when the purpose says earn, sell, sponsor or paid; else no |
| CIO | there is a raise: crowdfunding, grants, sponsors as investment, angels | no, unless the purpose or the CEO names one |

An office not required gets no research subagent, no bars in `benzene-standards.yaml` (so it is never founded:
its `founded_when` rule keeps it waiting), no room, and its line in the roster says when it would be. The one
question of its that still matters moves: without a CFO, the licence is the CTO's.

## The questions, per office

Each row: the question (ask it in your own words, pointed at this purpose), what a sharp answer contains, the
push-back on a vague one, and where the answer lands. Skip a row the purpose or the repository already answers.

### CTO: what is built

| question | a sharp answer | push back when | lands in |
|---|---|---|---|
| What does the CTO hand over when it is done, and how would a stranger check it? | one named artefact and one measurable: "a CSS package on npm under 10 KB gzipped, with a docs site styled by it" | "the best X": ask for the one number or file that proves it | `showcase:` (step 4a), the CTO's first bars, the verifiers of `benzene.yaml` |
| Is this folder the product's repository, does the product live elsewhere, or nowhere yet? | this repository; a URL; "new, create it here" | only asked when the folder does not tell (empty, no manifest) | the workspace, the `github` channel's remote, a COO ticket to create the repository |
| What may the cells never rewrite? | the documents the showcase renders, a design file, a data folder, generated files | "nothing": name the showcase's sources as the floor | `protected` globs and `showcase.sources` |
| Which licence, or all rights reserved? (only without a CFO) | an SPDX id, or "proprietary" | "open source" without an id: name the three usual ones and ask for one | `LICENSE`, a `file_pattern` bar; with a CFO the row is the CFO's |

### COO: how it is run

| question | a sharp answer | push back when | lands in |
|---|---|---|---|
| What runs without you, and what waits for your yes: every publish, every spend, features, nothing? | a list of kinds | "everything waits": say the organisation then stops between your logins, and ask for the one kind that may run | `resonator.approve`, the channels' `per_cycle` |
| What does this organisation never do, however the evaluations argue? | sentences: "the repository stays private", "no paid ads", "English only" | none offered: propose the two the purpose implies and ask | `resonator.decisions`, which the COO reads every cycle |
| Is there a date that matters: a launch, a demo, a deadline? | a date and what has to be true by it, or "none" | "soon": take "none" over a guess | `marketing/launch.md`, the launch milestone, `ROADMAP.md` |
| Who besides you finishes the tickets the organisation files, and where do they read them? | names or roles, and local tickets or a board | | `board:`, the tickets' `owner` |

### CMO: who it reaches

| question | a sharp answer | push back when | lands in |
|---|---|---|---|
| Who exactly is this for: doing what, on which day of their week, reading what already? | a role in a situation in a place: "front-end developers starting a side project on a weekend, who read CSS-Tricks" | "developers", "everyone": not an audience | `marketing/profile.md`, the competitor filter of step 3 (the same audience), the CXO's audience metric |
| Which accounts do you own today: a GitHub org, npm, X, Bluesky, YouTube, a newsletter list, Dev.to, a domain? | the list, with handles | a channel named without an account: it is a ticket, not a channel | `channels` (name, kind, `access_env`), COO tickets for the missing ones |
| Three words for the voice, and three things it never says? | adjectives and forbidden phrases, or one sentence in the voice | "professional": ask for one sentence as the product would say it | the profile, the `prose` check's `forbid` list, the `message` checks |
| How many items per cycle may go out on each channel, and how much a month on anything paid? | numbers per channel; "$0" is an answer | | `per_cycle`, `budget_usd_month` (default 1 per cycle, $0) |
| The product's name, and the one claim every post can make truthfully today? | a name and a claim without a number, or a number that is on the record | a number not on the record: it is `target`, never a claim | the profile, the `claims` check |

### CXO: who it listens to

| question | a sharp answer | push back when | lands in |
|---|---|---|---|
| Where will users complain and praise: GitHub issues, a form, email, Discord, reviews? | the places that exist today | a place without an account: a ticket | the sources of `experience/feedback-log.md`, the feedback channel |
| Does the CXO draft replies for you to send, or send them itself where access is granted? | one of the two, per place | | `approve`, the feedback channel's `per_cycle` (default: drafts) |
| What counts as an audience for you: weekly downloads, stars, subscribers, replies, and roughly how many? | a metric an instrument reports, and a number | a metric nothing reports: name the one `bza --metric` can take | `audience:` (metric, `at_least`, why); the research confirms the number from the competitors' early history |

### CFO: how it earns

| question | a sharp answer | push back when | lands in |
|---|---|---|---|
| How does it earn: paid tiers, a licence, sponsors, a course, services, nothing yet? If nothing yet, when? | the model and its first paid thing | "nothing, ever": the office is not required, correct the roster | `finance/business-model.md` |
| The prices, in which currency, on which storefront: Stripe, Gumroad, GitHub Sponsors, an app store? | numbers, a currency, a storefront with an account | "the competition's median" is allowed: it is `target`, and a ticket to confirm | `finance/pricing.md`, the storefront channel, a ticket |
| How much may the organisation spend a month in all: models, channels, services? | one number | | the channels' `budget_usd_month`; the treasury reads the model spend against it |
| Which entity sells, under which terms and licence, and is there anything you may not sell: someone else's code, data, a name? | an entity (you, or a company), a licence id, the constraints | "open source" without an id | `finance/legal.md`, `LICENSE`, a ticket for the choice |

### CIO: whether it raises

| question | a sharp answer | push back when | lands in |
|---|---|---|---|
| Is there a raise: crowdfunding, grants, sponsors as investment, angels? How much, by when, for what? | kind, amount, date, use | "maybe later": the office is not required now; the roster says when it would be | the ask of `investors/pitch.md`, `evaluations.cio` |
| What will you show an investor that is true today: users, revenue, a demo, a team? | things on the record | a number not on the record: `target` | the pitch, the `claims` check |
| Which platforms or people do you already have a line to: Kickstarter, Open Collective, GitHub Sponsors, a named angel? | the list | | `investors/listing.md`, tickets |

## The quick interview (`--quick`)

`benzene plugin start --quick "<purpose>"`, or a CEO who asks for a short one: the roster as always (an office
kept or dropped is the one decision no default can take), then **at most three questions in all**, not per office:
the three whose default would be the most wrong for this purpose (usually the deliverable and how a stranger checks
it, the audience, and the accounts owned). Every other question of every office kept is answered by its default at
once, as "enough, decide the rest" does: its row in the file says `defaulted`, the default it took, and the COO
ticket that revisits it (`operations/tickets/<office>-<what>.md`, written in step 5 with the other tickets), so the
rooms show the CEO what was assumed and where to change it. The read-back at the end lists the defaulted rows too.

## The file: `.benzene/interview.md`

Written as the answers come. Read by the research subagents (each brief carries its office's section), by the
material writers of step 5, and by you when you write the standard and the organisation file.

```markdown
# The interview
purpose: <the purpose, as the request gave it>
date: <YYYY-MM-DD> · with: <claude code | codex | opencode | copilot cli | antigravity>

## Roster
| office | required | why |
|---|---|---|
| cto | yes | <one line> |
| cio | no | <one line>; would be: <when> |

## CTO
| question | answer | lands in | status |
|---|---|---|---|
| the deliverable, and how a stranger checks it | <the answer> | showcase:, benzene.yaml | answered |
| what the cells never rewrite | later | protected | deferred: operations/tickets/cto-protected-paths.md |
| which licence | (quick) all rights reserved, the default | LICENSE | defaulted: operations/tickets/cto-licence.md |

## COO
<one section per office kept, in roster order>

## Standing decisions
- <one sentence each, as resonator.decisions carries them>

## Deferred
- <office>: <the question> → operations/tickets/<office>-<what>.md
- <office>: <the question> (defaulted: <the default>) → operations/tickets/<office>-<what>.md
```

A deferred row's ticket (step 5) carries the front matter the COO room reads:

```markdown
---
title: <what the CEO decides>
owner: the CEO
status: todo
office: <office>
acceptance: <the file or field that holds the decision once made>
---
<the question as asked, the default taken meanwhile, and where that default shows: the field, marked target>
```

## When there is no one to grill

`/benzene:setup`, a request that says "no questions", or a terminal with nobody answering: the roster's defaults
stand, every question takes its default, and each default is a ticket, so the rooms show the CEO what was
assumed and where to change it. The file is written all the same, every status `defaulted`.
