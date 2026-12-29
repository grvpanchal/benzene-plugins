# Benzene plugins

The [Benzene](https://benzene-agent.org) plugin for your coding CLI: set up an organisation of agents whose work must
pass your project's own checks, then run it, from Claude Code, Codex, GitHub Copilot CLI, OpenCode or Antigravity.

## Install

Claude Code:

```
/plugin marketplace add grvpanchal/benzene-plugins
/plugin install benzene@benzene
```

Codex:

```
codex plugin marketplace add grvpanchal/benzene-plugins
```

GitHub Copilot CLI:

```
copilot plugin marketplace add grvpanchal/benzene-plugins
copilot plugin install benzene@benzene
```

Then say "set up benzene in this project". The plugin installs the `benzene-agent` package for you when it is missing.
The other CLIs, and every command: [plugins/benzene/README.md](plugins/benzene/README.md). The guide:
[benzene-agent.org/guide](https://benzene-agent.org/guide/).

If it is useful to you, star this repository: it is how other people find it.

## This repository

It is generated from Benzene's own repository, so a pull request here would be overwritten; open an issue instead.

The plugin is free to install and use, at work too; it may not be resold. The terms are in [LICENSE](LICENSE). The
`benzene-agent` package has its own.
