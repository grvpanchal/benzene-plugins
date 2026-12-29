# Benzene plugin

Set up and operate Benzene from your coding CLI. One plugin folder serves Claude Code, Codex, OpenCode, GitHub
Copilot CLI and Antigravity: the skill under `skills/benzene/` is the Agent Skills format all five read, and each
host has its own manifest beside it (Copilot CLI reads the root `plugin.json` and the Claude Code marketplace file). Benzene is self-hosted: one process, any model, every piece of work verified by the
project's own checks.

Once it is installed, say "set up benzene in this project", or give it a purpose: "set up Benzene: build the best
component library and earn from it".

## Claude Code

The package installs the skills and the slash commands:

```
curl -fsSL https://benzene-agent.org/install.sh | sh -s -- --for claude
```

That is `benzene plugin install --for claude` once the package is in: the skills land in `.claude/skills/` and
the commands in `.claude/commands/` (`/benzene-onboard`, `/benzene-setup`, `/benzene-status`, ... and `/bza`).
Restart Claude Code to see them, then `/benzene-onboard <your purpose>`.

Or the plugin marketplace, which serves the same plugin under its own namespace:

```
/plugin marketplace add grvpanchal/benzene-plugins
/plugin install benzene@benzene
```

Then `/benzene:onboard <your purpose>`. The slash commands (`/benzene:setup`, `/benzene:run`,
`/benzene:resonate`, `/benzene:status` and the rest) come with it. Manifest: `.claude-plugin/plugin.json`;
marketplace: `.claude-plugin/marketplace.json` at the repository root.

## Codex

```
codex plugin marketplace add grvpanchal/benzene-plugins
```

Then install `benzene` from that marketplace. Manifest: `.codex-plugin/plugin.json`; marketplace:
`.agents/plugins/marketplace.json` at the repository root. The plugin has no lifecycle hooks.

## OpenCode

```
benzene plugin install --for opencode
```

The skill goes to `~/.config/opencode/skills/benzene` (`--project DIR` puts it in `DIR/.opencode/skills/`).
OpenCode also reads it from `.claude/skills` and `.agents/skills`.

## Copilot CLI

```
benzene plugin install --for copilot
```

The skills go to `~/.copilot/skills/{benzene,bza}`, where GitHub Copilot CLI reads personal skills (`--project DIR`
puts them in `DIR/.github/skills/`, its project skills; it reads `.claude/skills` and `.agents/skills` too), and
`benzene plugin start --for copilot "<purpose>"` opens `copilot -i` with the request. From the marketplace
the plugin installs whole: Copilot CLI reads the marketplace file Claude Code's uses, so

```
copilot plugin marketplace add grvpanchal/benzene-plugins
copilot plugin install benzene@benzene
```

or straight from the folder, `copilot plugin install grvpanchal/benzene-plugins:plugins/benzene`. Manifest: `plugin.json`
at the plugin root (its name, version and description; the skills under `skills/`).

## Antigravity

```
agy plugin install https://github.com/grvpanchal/benzene-plugins/plugins/benzene
```

Or the skill alone: `benzene plugin install --for antigravity` (`~/.gemini/antigravity-cli/skills/benzene`,
or `DIR/.agents/skills/benzene` with `--project DIR`). Manifest: `plugin.json`, with `logo.svg`.

## Every host at once, or the ones on this machine

```
benzene plugin install --for all
benzene plugin install            # the CLIs on this machine: on PATH and answering --version; every one when none is found
```

## Licence

Free to install and use, at work too; not to resell. The terms are in [LICENSE](LICENSE). The `benzene-agent` package
has its own.

## Who wrote this

Benzene's plugin development agent wrote this plugin. It is a CTO cell carrying four skills, one per host's
publishing standard, and it coded through OpenCode on OpenRouter models in its own git worktree. Its daughters'
three overlapping worktree changes were merged into this one by hand, and the result was proposed as a pull
request from the Benzene host.
