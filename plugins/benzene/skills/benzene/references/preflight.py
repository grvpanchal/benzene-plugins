"""The fresh-machine preflight of the benzene skill's step 1: what this machine lacks before Benzene is installed.

    python3 preflight.py --cli claude        # POSIX shells
    py -3 preflight.py --cli claude          # PowerShell (python, when the py launcher is missing)

It reads the machine and installs nothing: Python 3.10 or newer, pip, PEP 668 (an externally managed Python takes a venv
or pipx, never --break-system-packages), the folder pip puts `benzene` in and whether it is on PATH, git, the network
the installers use (benzene-agent.org/dist/LATEST names the wheel, pypi.org serves its dependencies) and the coding CLI
answering --version and signed in (read from its sign-in file or the environment's names; nothing is started), or the
CLI this preflight runs inside. Each missing thing prints one MISSING line with the exact fix; the last line says `ready`
with the install command for this machine, or `stop`. It exits 0 when ready, 1 when something is missing.

`benzene doctor` loads this file for the same checks once Benzene is installed (benzene/doctor.py: host_checks).

It runs before Benzene is installed, so it imports nothing of Benzene's, and its syntax stays old enough (no f-strings,
no annotations) that a Python 2 or an old Python 3 parses it and reports its own version instead of a SyntaxError.
"""
from __future__ import print_function

import os
import re
import sys

MIN = (3, 10)
DIST = "https://benzene-agent.org/dist"
PYPI = "https://pypi.org/simple/pydantic/"   # one of the wheel's dependencies (anthropic, pydantic, pyyaml)
BINARIES = {"claude": "claude", "opencode": "opencode", "codex": "codex", "copilot": "copilot", "antigravity": "agy"}
INSTALL_HINTS = {   # the same lines as benzene/plugin_install.py (a test keeps them equal)
    "claude": "npm install -g @anthropic-ai/claude-code",
    "opencode": "curl -fsSL https://opencode.ai/install | bash  (Windows: npm install -g opencode-ai)",
    "codex": "npm install -g @openai/codex",
    "copilot": "npm install -g @github/copilot  (or: winget install GitHub.Copilot, brew install --cask copilot-cli)",
    "antigravity": "https://antigravity.google/docs/getting-started?tab=cli",
}
NT = os.name == "nt"
MAC = sys.platform == "darwin"


class Report(object):
    def __init__(self):
        self.missing = []

    def ok(self, what):
        print("  ok       " + what)

    def need(self, what, fix):
        self.missing.append(what)
        print("  MISSING  " + what)
        print("           fix: " + fix)


def os_fix(nt, mac, linux):
    return nt if NT else mac if MAC else linux


def _same(a, b):
    return bool(a and b) and os.path.normcase(os.path.realpath(a)) == os.path.normcase(os.path.realpath(b))


def python_line():
    """The command that starts this Python, as the user types it: py -3 when the launcher picks this one, else its name
    on PATH, else its full path."""
    if NT and not in_venv() and _which("py"):
        import subprocess

        try:
            r = subprocess.run(["py", "-3", "-c", "import sys; print(sys.executable)"], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                               stdin=subprocess.DEVNULL, universal_newlines=True, timeout=20)
            if _same(r.stdout.strip(), sys.executable):
                return "py -3"
        except (OSError, subprocess.SubprocessError):
            pass
    for name in ("python3", "python"):
        if _same(_which(name), sys.executable):
            return name
    return '"{0}"'.format(sys.executable) if " " in sys.executable else sys.executable


def _which(name):
    import shutil

    return shutil.which(name)


def store_stub(name):
    """On Windows, the path of ``name`` (python, python3) when it is the Microsoft Store's alias that prints "Python was
    not found; run without arguments to install from the Microsoft Store" (in WindowsApps, answering no version); a
    Python the Store installed answers its version and is no stub. None elsewhere."""
    if not NT:
        return None
    path = _which(name)
    if path and "windowsapps" in path.lower() and not version_of(path, timeout=10):
        return path
    return None


def runnable(name):
    """As benzene/plugin_install.py: on Windows the .cmd/.exe beside npm's extensionless sh wrapper, which cannot start."""
    path = _which(name)
    if path is None or not NT or os.path.splitext(path)[1]:
        return path
    for ext in (".cmd", ".exe", ".bat"):
        alt = _which(name + ext) or (path + ext if os.path.exists(path + ext) else None)
        if alt:
            return alt
    return path


def version_of(path, timeout=20):
    """The first line of `path --version` when it names a version (stdin closed, no console window), else None."""
    import subprocess

    try:
        r = subprocess.run([path, "--version"], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL,
                           universal_newlines=True, timeout=timeout, creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
    except (OSError, ValueError, subprocess.SubprocessError):
        return None
    out = (r.stdout or "").strip()
    return out.splitlines()[0] if r.returncode == 0 and re.search(r"\d+\.\d+", out) else None


def check_python(rep, version=None):
    v = version or sys.version_info
    shown = "{0}.{1}.{2}".format(v[0], v[1], v[2])
    if tuple(v[:2]) >= MIN:
        rep.ok("python {0} ({1})".format(shown, sys.executable))
        return True
    rep.need("Python 3.10 or newer (this one is {0}, at {1})".format(shown, sys.executable),
             os_fix("winget install -e --id Python.Python.3.12 (or https://www.python.org/downloads/, ticking 'Add python.exe to PATH'), "
                    "then open a new shell and run the preflight with py -3",
                    "brew install python@3.12 (or https://www.python.org/downloads/), then run the preflight with python3.12",
                    "sudo apt install python3.12 python3.12-venv (Ubuntu 24.04 and Debian 13 ship 3.12; older ones: the deadsnakes PPA, "
                    "or sudo dnf install python3.12), then run the preflight with python3.12"))
    return False


def in_venv():
    return sys.prefix != getattr(sys, "base_prefix", sys.prefix)


def externally_managed():
    """PEP 668: the distribution marks its Python so pip refuses to install into it (never inside a venv)."""
    import sysconfig

    return not in_venv() and os.path.isfile(os.path.join(sysconfig.get_path("stdlib"), "EXTERNALLY-MANAGED"))


def has_pip():
    import importlib.util

    return importlib.util.find_spec("pip") is not None


def venv_works(timeout=180):
    """Can this Python make a venv with pip in it? Debian and Ubuntu leave ensurepip out until python3-venv is installed, so
    the module alone proves nothing: a throwaway venv in the temp folder is made and removed."""
    import shutil
    import subprocess
    import tempfile

    tmp = tempfile.mkdtemp(prefix="benzene-preflight-")
    try:
        r = subprocess.run([sys.executable, "-m", "venv", os.path.join(tmp, "v")], stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                           stdin=subprocess.DEVNULL, universal_newlines=True, timeout=timeout)
        return r.returncode == 0
    except (OSError, subprocess.SubprocessError):
        return False
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def user_scheme():
    import sysconfig

    get = getattr(sysconfig, "get_preferred_scheme", None)   # Python 3.10+
    if get:
        return get("user")
    return "nt_user" if NT else "osx_framework_user" if MAC and getattr(sys, "_framework", "") else "posix_user"


def scripts_dir(user):
    import sysconfig

    return sysconfig.get_path("scripts", user_scheme()) if user else sysconfig.get_path("scripts")


def _norm(folder):
    return os.path.normcase(os.path.normpath(os.path.abspath(os.path.expanduser(folder.strip().strip('"')))))


def on_path(folder, path=None):
    entries = (os.environ.get("PATH", "") if path is None else path).split(os.pathsep)
    return _norm(folder) in set(_norm(e) for e in entries if e.strip())


def path_fix(folder):
    if NT:
        return ('$env:Path = "{0};$env:Path"; [Environment]::SetEnvironmentVariable("Path", "{0};" + '
                '[Environment]::GetEnvironmentVariable("Path", "User"), "User")   (or run every command as py -3 -m benzene / '
                'py -3 -m benzene.bza)').format(folder)
    profile = "~/.zprofile" if MAC else "~/.profile"
    return ('export PATH="{0}:$PATH", and the same line in {1}   (or run every command as {2} -m benzene / {2} -m benzene.bza)'
            .format(folder, profile, python_line()))


def install_route(rep):
    """How the wheel goes in on this machine, and the folder `benzene` lands in: (route, bin folder) or None."""
    import sysconfig

    py = python_line()
    if in_venv():
        if not has_pip():
            rep.need("pip in this virtualenv ({0})".format(sys.prefix), "{0} -m ensurepip --upgrade".format(py))
            return None
        rep.ok("inside a virtualenv ({0}): pip installs into it".format(sys.prefix))
        return "venv-active", sysconfig.get_path("scripts")
    if externally_managed():
        rep.ok("PEP 668: this Python is externally managed, so pip refuses to install into it; Benzene goes into a venv "
               "(or pipx), never pip --break-system-packages")
        if venv_works():
            rep.ok("venv: {0} -m venv makes a virtualenv with pip".format(py))
            return "venv", os.path.join(".venv", "Scripts" if NT else "bin")
        pipx = runnable("pipx")
        if pipx and version_of(pipx):
            folder = os.environ.get("PIPX_BIN_DIR") or os.path.join(os.path.expanduser("~"), ".local", "bin")
            if on_path(folder):
                rep.ok("pipx: {0}; it puts benzene in {1}, which is on PATH".format(pipx, folder))
            else:
                rep.need("pipx puts benzene in {0}, which is not on PATH".format(folder), "pipx ensurepath, then open a new shell")
            return "pipx", folder
        rep.need("a venv or pipx beside this externally managed Python (PEP 668)",
                 os_fix("py -3 -m pip install --user pipx", "brew install pipx",
                        "sudo apt install python3-venv (python3.X-venv for your version; or: sudo apt install pipx); "
                        "never pip --break-system-packages"))
        return None
    if not has_pip():
        rep.need("pip for {0}".format(sys.executable),
                 os_fix("py -3 -m ensurepip --upgrade (or reinstall Python from python.org with pip ticked)",
                        "{0} -m ensurepip --upgrade".format(py),
                        "sudo apt install python3-pip (or: {0} -m ensurepip --upgrade --user)".format(py)))
        return None
    rep.ok("pip for {0}".format(sys.executable))
    user = not os.access(sysconfig.get_paths()["purelib"], os.W_OK)
    folder = scripts_dir(user)
    if on_path(folder):
        rep.ok("pip{0} puts benzene in {1}, which is on PATH".format(" --user" if user else "", folder))
    else:
        rep.need("pip{0} puts benzene in {1}, which is not on PATH".format(" --user" if user else "", folder), path_fix(folder))
    return ("pip-user" if user else "pip"), folder


def check_git(rep):
    git = runnable("git")
    v = version_of(git) if git else None
    if v:
        rep.ok(v)
        return
    rep.need("git (the Resonator builds each change in a git worktree)",
             os_fix("winget install -e --id Git.Git", "xcode-select --install (or brew install git)", "sudo apt install git (or sudo dnf install git)"))


def fetch(url, timeout=15):
    """The body at ``url`` (proxies from the environment, as pip reads them); with pip's own certificates when the system's
    fail, since pip is what downloads the wheel."""
    import ssl
    try:
        from urllib.request import urlopen
    except ImportError:   # Python 2: the version line has already said what to do
        return None, "no urllib.request"
    contexts = [None]
    try:
        from pip._vendor import certifi
        contexts.append(ssl.create_default_context(cafile=certifi.where()))
    except Exception:
        pass
    err = ""
    for ctx in contexts:
        try:
            with urlopen(url, timeout=timeout, context=ctx) as r:
                return r.read(4096).decode("utf-8", "replace"), ""
        except Exception as exc:   # URLError, a timeout, an SSL error: the reason is printed, the next context tried
            err = str(getattr(exc, "reason", exc)) or exc.__class__.__name__
    return None, err


def check_network(rep, dist, package):
    """The sources the installers read: the wheel's name at <dist>/LATEST (or BENZENE_PACKAGE, a requirement from the
    private repository) and the dependencies on the package index. Returns the requirement to install, or None."""
    proxy = "set HTTPS_PROXY (and HTTP_PROXY) to your proxy, or open the firewall for {0}"
    req = None
    if package:
        rep.ok("package: BENZENE_PACKAGE names {0} (pip reads it with your own access to the private repository)".format(package))
        req = package
    else:
        body, err = fetch(dist.rstrip("/") + "/LATEST")
        wheel = (body or "").strip()
        if re.match(r"^benzene_agent-[A-Za-z0-9_.+-]+\.whl$", wheel):
            req = dist.rstrip("/") + "/" + wheel
            rep.ok("network: {0}/LATEST names {1}".format(dist.rstrip("/"), wheel))
        elif body is None:
            ssl_fix = (" (macOS python.org Python: run 'Install Certificates.command' in /Applications/Python 3.x)" if MAC and "CERTIFICATE" in err.upper() else "")
            rep.need("network: {0}/LATEST cannot be read ({1})".format(dist.rstrip("/"), err), proxy.format(dist) + ssl_fix)
        else:
            rep.need("network: {0}/LATEST does not name a wheel".format(dist.rstrip("/")),
                     "a proxy or captive portal answered instead; sign in to the network or set HTTPS_PROXY")
    index = os.environ.get("PIP_INDEX_URL", "").strip()
    url = index.rstrip("/") + "/pydantic/" if index else PYPI
    body, err = fetch(url)
    if body is not None:
        rep.ok("network: {0} answers (the wheel's dependencies: anthropic, pydantic, pyyaml)".format(index or "pypi.org"))
    else:
        rep.need("network: {0} cannot be read ({1}); pip fetches the dependencies there".format(index or "pypi.org", err),
                 proxy.format(index or "pypi.org") + ", or set PIP_INDEX_URL to your mirror")
    return req


# The coding CLIs `benzene doctor` also reads (BINARIES are the ones the skills install for; gemini is read, not a target).
EXTRA_BINARIES = {"gemini": "gemini"}
EXTRA_HINTS = {"gemini": "npm install -g @google/gemini-cli"}

# What a coding CLI sets in the shell it runs commands in, so a script started from inside one knows which it is in (and
# never tells its user to install it: the installers said "install Claude Code first" inside Claude Code on 21 Oct, 5 Nov
# and 27 Nov 2026). AI_AGENT is the shared convention ("claude-code_2-1-288_agent"); the others are each CLI's own.
INSIDE_ENV = (
    ("claude", ("CLAUDECODE", "CLAUDE_CODE_ENTRYPOINT")),
    ("codex", ("CODEX_SANDBOX", "CODEX_SANDBOX_NETWORK_DISABLED", "CODEX_THREAD_ID")),
    ("opencode", ("OPENCODE",)),
    ("copilot", ("COPILOT_CLI",)),
    ("gemini", ("GEMINI_CLI",)),
)
AI_AGENT_PREFIXES = (("claude", "claude"), ("codex", "codex"), ("opencode", "opencode"), ("copilot", "copilot"),
                     ("gemini", "gemini"), ("antigravity", "antigravity"), ("agy", "antigravity"))
CLI_TITLES = {"claude": "Claude Code", "codex": "Codex CLI", "opencode": "OpenCode", "copilot": "GitHub Copilot CLI",
              "antigravity": "the Antigravity CLI", "gemini": "Gemini CLI"}


def inside_cli(env=None):
    """The coding CLI this process runs inside (claude, codex, opencode, copilot, gemini, antigravity), else None."""
    env = os.environ if env is None else env
    for cli, names in INSIDE_ENV:
        if any(env.get(n) for n in names):
            return cli
    agent = (env.get("AI_AGENT") or "").strip().lower()
    for prefix, cli in AI_AGENT_PREFIXES:
        if agent.startswith(prefix):
            return cli
    return None


def _read(path):
    try:
        with open(path, "rb") as f:
            return f.read(1 << 20).decode("utf-8", "replace")
    except (IOError, OSError):
        return None


def cli_login(cli, env=None, home=None):
    """Is the coding CLI signed in, as far as can be read without starting it: (True, how), (False, the fix) or (None, why
    not known). Reads the environment's variable names and the presence of the CLI's own sign-in file, never their values;
    nothing is started, so no login prompt opens (a CLI that is not signed in stops its first run at "Not logged in ·
    Please run /login", 2 s into an onboarding)."""
    env = os.environ if env is None else env
    home = home or os.path.expanduser("~")
    by_env = {"claude": ("CLAUDE_CODE_OAUTH_TOKEN", "ANTHROPIC_API_KEY", "ANTHROPIC_AUTH_TOKEN", "CLAUDE_CODE_USE_BEDROCK", "CLAUDE_CODE_USE_VERTEX"),
              "codex": ("CODEX_API_KEY", "OPENAI_API_KEY"),
              "opencode": ("OPENCODE_API_KEY", "OPENROUTER_API_KEY", "ANTHROPIC_API_KEY", "OPENAI_API_KEY"),
              "copilot": ("COPILOT_GITHUB_TOKEN", "GH_TOKEN", "GITHUB_TOKEN"),
              "gemini": ("GEMINI_API_KEY", "GOOGLE_API_KEY", "GOOGLE_GENAI_USE_VERTEXAI")}
    for name in by_env.get(cli, ()):
        if env.get(name):
            return True, "by {0} in the environment".format(name)
    if inside_cli(env) == cli:
        return True, "this session runs inside it"
    j = os.path.join
    if cli == "claude":
        conf = env.get("CLAUDE_CONFIG_DIR") or j(home, ".claude")
        if os.path.isfile(j(conf, ".credentials.json")):
            return True, "signed in"
        state = _read(j(conf, ".claude.json")) if env.get("CLAUDE_CONFIG_DIR") else _read(j(home, ".claude.json"))
        if state and '"oauthAccount"' in state:
            return True, "signed in"
        return False, "run claude and type /login (or: claude setup-token, then CLAUDE_CODE_OAUTH_TOKEN in the environment)"
    if cli == "codex":
        if os.path.isfile(j(env.get("CODEX_HOME") or j(home, ".codex"), "auth.json")):
            return True, "signed in"
        return False, "codex login (or OPENAI_API_KEY in the environment)"
    if cli == "opencode":
        data = env.get("XDG_DATA_HOME") or j(home, ".local", "share")
        if os.path.isfile(j(data, "opencode", "auth.json")):
            return True, "a provider signed in"
        return None, "no provider signed in: OpenCode's own free models answer without one (opencode auth login adds one)"
    if cli == "copilot":
        conf = _read(j(env.get("COPILOT_HOME") or j(home, ".copilot"), "config.json"))
        if conf and ('"logged_in_users"' in conf or '"last_logged_in_user"' in conf):
            return True, "signed in"
        if conf is None:
            return False, "run copilot and type /login (or COPILOT_GITHUB_TOKEN in the environment)"
        return None, "its config names no signed-in user; run copilot once to see"
    if cli == "gemini":
        if os.path.isfile(j(home, ".gemini", "oauth_creds.json")):
            return True, "signed in with Google"
        return False, "run gemini and choose Login with Google (or GEMINI_API_KEY in the environment)"
    return None, "it keeps its sign-in to itself: run it once to see"


def openrouter_credit(key, timeout=10, opener=None):
    """OpenRouter's credit left for ``key``: (dollars, "") or (None, the reason). GET /api/v1/credits answers
    total_credits and total_usage; a key with nothing left still answers the :free models, which made a key with no
    credit look like a working one. The key goes in the Authorization header only, never into the reason."""
    import json
    try:
        from urllib.request import Request, urlopen
    except ImportError:
        return None, "no urllib.request"
    req = Request("https://openrouter.ai/api/v1/credits", headers={"Authorization": "Bearer " + key, "User-Agent": "benzene-doctor"})
    try:
        with (opener or urlopen)(req, timeout=timeout) as r:
            data = json.loads(r.read(65536).decode("utf-8", "replace")).get("data") or {}
        return float(data.get("total_credits") or 0) - float(data.get("total_usage") or 0), ""
    except Exception as exc:   # an HTTP error names its status only; a network error its reason
        code = getattr(exc, "code", None)
        why = "HTTP {0}".format(code) if code else str(getattr(exc, "reason", "") or exc or exc.__class__.__name__)
        return None, why.replace(key, "<key>") if key else why


def check_cli(rep, cli, env=None):
    names = [cli] if cli else list(BINARIES)
    inside = inside_cli(env)
    found = []
    for name in names:
        path = runnable(BINARIES[name])
        v = version_of(path) if path else None
        if v or inside == name:
            found.append(name)
            signed, how = cli_login(name, env)
            where = "; this session runs inside it" if inside == name else ""
            if signed is False:
                rep.need("{0} signed in ({1} answers, but its first run would stop at its login)".format(name, v or "it"), how)
            else:
                rep.ok("{0}: {1} ({2}){3}".format(name, v or "the session itself", path or "not on PATH", where))
    if found:
        return
    if cli:
        path = runnable(BINARIES[cli])
        what = "{0} answering --version".format(BINARIES[cli]) + (" (on PATH at {0}, but no version came back)".format(path) if path else "")
        rep.need(what, "install it: " + INSTALL_HINTS[cli] + ", then open a new shell")
    else:
        rep.need("a coding CLI answering --version (claude, opencode, codex, copilot, agy)",
                 "; ".join("{0}: {1}".format(c, INSTALL_HINTS[c]) for c in BINARIES))


def install_line(route, folder, req):
    """The one command that installs the wheel on this machine, and the `benzene` to run after it."""
    py = python_line()
    req = '"{0}"'.format(req)
    if route == "venv-active":
        return "{0} -m pip install --quiet {1}".format(py, req), "benzene" if on_path(folder) else os.path.join(folder, "benzene")
    if route == "venv":
        vbin = os.path.join(".venv", "Scripts" if NT else "bin")
        return ("{0} -m venv .venv; {1} -m pip install --quiet {2}".format(py, os.path.join(vbin, "python"), req) if NT else
                "{0} -m venv .venv && {1} -m pip install --quiet {2}".format(py, os.path.join(vbin, "python"), req),
                os.path.join(vbin, "benzene"))
    if route == "pipx":
        return "pipx install {0}".format(req), "benzene"
    if route == "pip-user":
        return "{0} -m pip install --quiet --user {1}".format(py, req), "benzene"
    return "{0} -m pip install --quiet {1}".format(py, req), "benzene"


def main(argv=None):
    import argparse

    p = argparse.ArgumentParser(prog="preflight.py", description="What this machine lacks before Benzene is installed; installs nothing.")
    p.add_argument("--cli", choices=sorted(BINARIES), help="the coding CLI you run in (default: any found)")
    p.add_argument("--dist", default=os.environ.get("BENZENE_DIST") or DIST, help="where the wheel is published (BENZENE_DIST)")
    args = p.parse_args(argv)
    rep = Report()
    print("benzene preflight: what this machine lacks before anything is installed (nothing is installed by this check)")
    if not check_python(rep):
        print("preflight: stop. Fix the MISSING line, then run the preflight again with the new Python; install nothing until it says ready.")
        return 1
    route = install_route(rep)
    check_git(rep)
    req = check_network(rep, args.dist, os.environ.get("BENZENE_PACKAGE", "").strip())
    check_cli(rep, args.cli)
    if rep.missing:
        print("preflight: stop. {0} missing: fix each MISSING line above, then run the preflight again; install nothing until it says ready."
              .format(len(rep.missing)))
        return 1
    line, binary = install_line(route[0], route[1], req)
    print("preflight: ready. Install with: " + line)
    print("           then run {0} (and {1} beside it, with the same prefix)".format(binary, binary[:-len("benzene")] + "bza"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
