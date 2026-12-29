---
description: "Onboard Benzene for a purpose, in the skill's order: the purpose, the interview (which offices, and what only you know), competitor research with one subagent per office, the standard and its proof, the first cycle, and the daemon's host last"
allowed-tools: Bash, Read, Write, Edit, Glob, Grep, Agent, WebSearch, WebFetch
---
Use the `benzene` skill on the current project with this purpose: $ARGUMENTS
Do every step in the skill's order, and run `benzene onboarding mark <step> start` and `... done` as you reach and
finish each (purpose, interview, research, standard, prove, first-cycle, host):
1. the purpose (ask once if none was given), then the preflight, the install and `benzene instruments .` on this
   machine (keep the table); ask nothing else here;
2. the interview: grill the user about the offices (the roster first, then one question per message for each office
   the purpose requires, written to .benzene/interview.md; references/interview.md has the questions; with "quick"
   in the purpose, at most 3 questions in all, every other one defaulted and a ticket);
3. the research: six to ten competitors with a team behind them, one subagent per office kept, in parallel (the briefs
   in references/research-briefs.md);
4. the scale and the cadence per office, benzene-standards.yaml with a check per bar only where this machine has or can
   install the instrument, until `benzene standards` says it is sound; then benzene.yaml and benzene-org.yaml, the
   scaffold the bars name, and `benzene standards --prove` until every checkable bar is ✓ or ✗;
5. the first cycle: the models from the key in the environment (ask for one only now, if none is set), the rooms, the
   user's yes, `bza` once, then `benzene onboarding status`;
6. last, ask once where the daemon runs; on that host `benzene instruments . --for benzene-standards.yaml` (install
   what `--install` prints) and start the daemon.
Ask only the questions the skill names. Finish with the bars table, the phase and `benzene onboarding status`.
