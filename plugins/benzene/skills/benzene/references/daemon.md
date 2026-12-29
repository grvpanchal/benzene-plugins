# The daemon host

`benzene serve` is the daemon's first form: one process that serves the live graph, the inbox and
the record over HTTP, cycles the Resonator on a timer, and opens a tunnel to a public URL or the
user's domain. It self-heals unattended: every cycle each founded office works toward its heal bars
and prepares its material; the outbox holds it until the CEO grants access.

Ask the user once which host runs it, then set it up with the snippet for that host. Credentials
(the model key, later each channel's token) live in the service's environment, never in the
repository.

## The host

The daemon's home is an always-on Linux host: the user's VPS or VM (the unit below), or a Linux or
macOS machine that stays on. On a personal Linux machine use a user service, no sudo: the unit below
at `~/.config/systemd/user/benzene.service` with `WantedBy=default.target` and no `User=` line, then
`systemctl --user daemon-reload && systemctl --user enable --now benzene` and `loginctl enable-linger
$USER` so it keeps running when the user logs out; on macOS the launchd agent below. A Windows
workstation runs the coding CLI and the operating commands, never the daemon: no scheduled task and
no background `benzene serve` there. The repository reaches the host as a git clone; the record
(`.benzene/`) is the host's own.

Whatever the host, the check is the same: `benzene doctor` in the project, on the host. It says
whether a daemon is cycling this record (a running serve notes itself in `.benzene/serve.json`),
whether every office is founded, whether every check of the standard and the genomes has its tool
on this host (the `tools` row), and the fix for anything that is not; it exits 1 until all of it
passes. The daemon cycles at once when the record has no cycle or the last one is older than
`--cycle-every`, so a fresh install is founded and working within the minute, not an hour later.

## The instruments on the host (before the daemon starts)

Every verifier type is an instrument for one kind of work, and a check is only as good as the tool
behind it, so the preliminary system check runs here, on the daemon's host, before the standard
binds anything and again before the service starts:

```bash
benzene instruments .                                 # ✓ ready (with what) · ~ ready for some kinds · ↓ installable · ✗ cannot run here · – needs a key or the network
benzene instruments . --for benzene-standards.yaml    # only the instruments the standard's and the genomes' checks use; exit 1 while one lacks its tool
benzene instruments . --install                       # the commands that complete it: pip and npm ones need no sudo; apt, dnf, apk, brew ones are the host's
```

Run the printed commands the user agrees to, then the `--for` check again until it says every check
has its instrument. `pip install "benzene-agent[instruments]"` (in the daemon's `.venv`) brings the
Python-side tools in one go (ruff, yamllint, codespell, sqlglot, jsonschema, pillow, pypdf, openpyxl,
langdetect, pip-audit, bandit, detect-secrets, nbconvert); a Chromium build for the `ui`
audit and the vision judge's svg rendering is `python -m playwright install --with-deps chromium`
(as the service's user: the browser lives in that user's cache). What cannot be installed on the host
is not a check: drop it from the bar and let a human judge, as the skill says.

## Linux VM or VPS (systemd)

```ini
# /etc/systemd/system/benzene.service
[Unit]
Description=Benzene daemon for <project>
After=network-online.target

[Service]
User=<user>
WorkingDirectory=/home/<user>/<project>
EnvironmentFile=/home/<user>/.config/benzene/<project>.env    # OPENROUTER_API_KEY=... and/or OPENCODE_API_KEY=... (OpenCode Go), later GITHUB_TOKEN=... (a host that pushes), NPM_TOKEN=..., BLUESKY_APP_PASSWORD=...
ExecStart=/home/<user>/.venv/bin/benzene serve . --cycle-every 3600 --port 3110 --tunnel cloudflared
Restart=on-failure
RestartSec=30

[Install]
WantedBy=multi-user.target
```

```bash
install -m 600 /dev/null ~/.config/benzene/<project>.env        # then write KEY=value lines into it
sudo systemctl daemon-reload && sudo systemctl enable --now benzene
benzene links /path/to/project                                  # the graph links with their tokens, any time, no log to search
```

The default public URL needs nothing: `--tunnel benzene` (in place of `--tunnel cloudflared` above) hosts
the graph on `https://benzene-agent.org/g/<id>/` and prints a view link to share and an owner link that
can approve, reject and cycle. The link is kept in the project's `.env` (`BENZENE_RELAY_*`), so the URLs
are the same on every restart; each project on the host gets its own. `benzene links <project>` prints them
again at any time (public, owner, inbox, rooms), without the daemon's log. Give the user both, and tell them
to keep the owner link private.

With a domain: create a named cloudflared tunnel routed to `graph.<domain>` once, then
`--tunnel cloudflared --domain graph.<domain> --tunnel-name benzene`. ngrok works the same with a
reserved domain (`--tunnel ngrok --domain ...`).

## The office rooms on the host

The rooms (`site/offices/`, rebuilt every cycle) are drafts for the CEO, not public knowledge: host them
under the project's own domain at `/offices/` and let the host keep them private. With nginx, basic auth
on that one location, no index, no link from any public page; the password file lives on the host only:

```nginx
# inside the server block of <domain>
location /offices/ {
    alias /home/<user>/<project>/site/offices/;
    auth_basic "Benzene office rooms";
    auth_basic_user_file /etc/nginx/<project>-rooms.htpasswd;   # printf 'ceo:%s\n' "$(openssl passwd -apr1)" > the file, chmod 640, group www-data
    add_header X-Robots-Tag "noindex, nofollow" always;
    add_header Cache-Control "private, no-store" always;
}
```

`robots.txt` disallows `/offices/` as well. Any other host-level gate does the same job (a VPN, an
identity-aware proxy, an allow-list of addresses): the harness renders static files and never decides who
may read them.

## macOS (launchd)

`~/Library/LaunchAgents/com.benzene.<project>.plist` with `ProgramArguments` = the same `benzene
serve` command, `WorkingDirectory` = the project, `EnvironmentVariables` = the keys, `KeepAlive`
true; then `launchctl load -w` it.

## Cron (one cycle per hour, no live graph)

```
0 * * * * cd /home/<user>/<project> && set -a && . /home/<user>/.config/benzene/<project>.env && set +a && /home/<user>/.venv/bin/bza --resonate >> .benzene/cron.log 2>&1
```

The key comes from the same env file as the unit's `EnvironmentFile` (chmod 600), never from the crontab line,
which `ps` and the cron log can show.

`bza --resonate` takes the `resonator.lock`: an overlapping run exits with "cycle in progress".
Crash recovery is automatic on start: an execution left `running` is finalised from its snapshot.

## Adding a channel's credential later (step 7)

Append the variable to the env file (`BLUESKY_APP_PASSWORD=...`), restart the service, and the
outbox sees it on the next cycle: `bza --outbox` shows the channel with access and the items queued.
A channel whose command needs no credential (a git push over an SSH remote with a key already on the
host: git never consults credential helpers for SSH) is granted with `bza --grant <channel>`. Over an
https remote the template's github channel answers git with `GITHUB_TOKEN` and nothing else, so a
grant without the token fails the push with 401: set the variable in the env file instead.
