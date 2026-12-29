---
description: "The setup's health check, with the fix for each cause: this machine (python, PEP 668, PATH, git, network, each coding CLI and its sign-in, the keys' names, OpenRouter's credit), then the organisation (manifest, key, standard, record, offices, resonator, daemon, rooms, tools: every check's instrument on this host); apply the fixes until it says everything is running"
allowed-tools: Bash, Read, Write, Edit
---
Run `benzene doctor` in the project root (`benzene doctor --fix` applies the safe fixes itself and says what it did). For every ✗ do what its `fix:` line says: start the daemon with
`benzene serve . --cycle-every 3600 --tunnel benzene` (in the background, as a service: references/daemon.md), run
the first cycle with `bza --resonate`, build the rooms with `benzene rooms`, put the key in the daemon's
environment and never in a file of the repository, install a check's missing tool with what `benzene instruments
. --install` prints. Run it again until it says "everything is running". Report each row to the user. Never
paste a key. $ARGUMENTS
