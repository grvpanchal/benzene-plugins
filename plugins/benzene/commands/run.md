---
description: Give the organisation's COO (or the Benzene cell) an instruction in this project
allowed-tools: Bash, Read
---
Run `bza -i "$ARGUMENTS"` in the project root. On an organisation the instruction is queued as a prompt for the COO
(`queued item_... [run/<office>]`) and nothing runs here: the daemon's next cycle takes it, or `bza --resonate` runs that
cycle now; tell the user the item id and who takes it, then `bza --inbox` after the cycle for the result (the Queue
section, the message about the run). On a single cell it runs at once: present the report (the guardrail score, whether
it was verified, the questions asked, the cost). A request to split between you and the organisation (part done here now,
part queued for the COO with acceptance criteria) is `/benzene:bza` instead.
