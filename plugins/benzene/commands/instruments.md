---
description: "The preliminary system check on the host where the daemon starts: which verifier types (instruments) it can run now, which it can install, which cannot run there; with a standard or manifest, whether every check has its instrument"
allowed-tools: Bash, Read, Write, Edit
---
Run `benzene instruments .` in the project root on the host where the daemon runs (over ssh when that is another
machine) and read the table to the user: ✓ ready, ~ ready for some kinds of file, ↓ installable, ✗ cannot run here,
– needs a key or the network. Then `benzene instruments . --for benzene-standards.yaml` (or `--for benzene-org.yaml`):
every check of the standard and the genomes must have its instrument there; while one lacks it, print
`benzene instruments . --install`, run the commands the user agrees to (pip and npm ones need no sudo; apt, dnf, brew,
winget ones are the host's package manager), and run the check again. A check whose tool cannot be installed on that
host keeps no `check` in the standard: a human judges that bar, and the report says so. Never paste a key. $ARGUMENTS
