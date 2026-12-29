---
description: "The state of the colony or organisation: offices, stages, cells, efficacy, treasury, the cluster"
allowed-tools: Bash, Read
---
Run `bza --status` in the project root (falls back to `benzene --root .benzene status` for a single cell) and read
the `cluster:` block of `benzene.yaml`. Present the offices and their stages, the living cells and their efficacy,
the treasury verdict, and how the original genome has evolved (divisions, repairs, scouted guardrails). $ARGUMENTS
