---
description: "Show the CEO's inbox: pending approvals, alerts, shipped work, improvement reports"
allowed-tools: Bash, Read
---
Run `bza --inbox` in the project root and present it. For each pending proposal give its id, kind, title, why,
and the metric it expects to move. If the user says approve or reject, run `bza --approve <id>` or `bza --reject <id>`.
$ARGUMENTS
