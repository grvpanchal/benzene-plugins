---
description: The standard the competition sets and this project's distance to it (bars per office, proof of the checks)
allowed-tools: Bash, Read
---
Run `bza --standards $ARGUMENTS` in the project root (`--prove` for the scout's proof). Present per office: the
bars that pass, the bars that fail (the work the cells have), the bars a human judges, and the phase line.
When a check is `~` (passes clean but is not provable) say which and propose a tighter check or a human judge.
