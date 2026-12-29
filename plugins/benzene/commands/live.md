---
description: Put the live graph on benzene-agent.org (a view link to share, an owner link to approve from)
allowed-tools: Bash, Read
---
In the project root, start `benzene serve . --tunnel benzene $ARGUMENTS` in the background (add `--cycle-every 3600`
if the user wants the Resonator to run too) and read its first lines. Give the user the two links it prints:
the `public:` view link, which shows the graph, the inbox and the status and is safe to share, and the `owner:`
link, which also approves, rejects and cycles from its inbox page and must stay private. Each project keeps its
own link in its `.env` (`BENZENE_RELAY_*`), so the URLs stay the same on every run, and `benzene links .`
prints them again at any time without starting anything. If it prints `tunnel benzene:` with
an error, say what it says; the local URL still works.
