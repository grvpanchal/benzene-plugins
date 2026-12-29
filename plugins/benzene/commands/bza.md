---
description: Hand part of a request to the organisation's COO as items with acceptance criteria and do the rest here (adopt, split, submit, report)
allowed-tools: Bash, Read, Write, Edit, Glob, Grep
---
Use the `bza` skill on this request: $ARGUMENTS
Check the harness first (`ls .benzene`, `bza --status`; `bza --adopt` when there is none and the user wants only the record),
split the request by your model's tier (an `agent` item for your own part, `run` items with acceptance for the COO's, nothing
for an office that is cooling), `bza --submit` each item, do your own part and `bza --close` its item, then report the ids and
where to watch (`bza --inbox`, `bza --rooms`).
