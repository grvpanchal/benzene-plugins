---
description: "The outbox: what waits to be published, which channels need access, publish one step now"
allowed-tools: Bash, Read
---
Run `bza --outbox` in the project root. If the user grants a channel, run `bza --grant <channel>` only after
its credential is in the daemon's environment (never write a credential to a file). If asked to publish now,
run `bza --publish`. Present per channel: access or the variable it needs, queued, held, published, failed,
manual items (and where the file is, so the user can post it by hand), and the month's spend against the budget.
