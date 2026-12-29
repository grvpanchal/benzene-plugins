---
description: "Answer a cluster request: build the skill and its guardrail for a bar no cell owns, then found the cells"
allowed-tools: Bash, Read, Write, Edit, WebFetch
---
A cluster request (`<root>/cluster-requests.md`, a `cluster` message in the inbox) names a bar of the standard that no
living cell has a skill for. The sequence does not let a cell improvise one; you build it:

1. Read the request: the bar, its target (1.0), its stretch (1.1), the competitors' values, the sources, the check.
2. Study how the competition does it: fetch the competitors' pages the request cites and measure the standard, the way
   the research briefs do (DOM, order, sizes), and add the evidence to `.benzene/standards/<office>.md`.
3. Write the skill into the office genome (`benzene.yaml` or the file the organisation names for the office), or as
   `skills/<skill>/SKILL.md` beside the organisation file (`--cluster` reads it from there when the genome lacks it):
   instructions that say how the competition does it and what the gate measures, a `guardrail` whose `verifiers` carry the
   bar's check (and the `ui` audit when the bar is a surface), a `judge_rubric` that compares with the competitor by name.
4. Name the owner on the bar in `benzene-standards.yaml` (`skill: <name>`) and prove the check: `benzene standards
   benzene-standards.yaml --prove` must show it passes clean and fails spoiled (a `ui` check is judged on the rendered pages).
5. Found the cluster: `bza <org.yaml> <workspace> --root <root> --cluster <office>:<skill> --cells <n>` ($ARGUMENTS).
   The cells carry only that skill, with the standard's bars and the showcase on their guardrail. Then `bza --sequence`
   shows the bar as `heal` with its owner, and the next cycle dispatches it.
