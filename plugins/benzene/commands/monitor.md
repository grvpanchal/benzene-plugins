---
description: "Monitor the organisation every two hours: the report (runs, models, refusals, queue, pull requests), a failed beat fixed first, the organisation's pull requests reviewed, a short report"
allowed-tools: Bash, Read
---
Use the benzene-monitor skill. Run `benzene monitor . --hours 2` in the project root (or read
`.benzene/monitor/latest.md` when the timer wrote it), act on what needs a person in the skill's order (the daemon, a
failed beat first, the organisation's pull requests), and report in a few lines. To repeat it every two hours while this
session is open: `/loop 2h /benzene-monitor`; unattended: `benzene monitor . --schedule --every 2 --agent claude`. $ARGUMENTS
