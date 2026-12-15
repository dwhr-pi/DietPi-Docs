"""Start the local documentation previews from sibling Windows checkouts."""
import argparse
import os
from pathlib import Path
import socket
import subprocess
import sys
import time
from urllib.error import URLError
from urllib.request import urlopen
import webbrowser

REPOS = Path(__file__).resolve().parents[2]
STATE = Path(os.environ["LOCALAPPDATA"]) / "Docs-Start"
PROJECTS = {
    "dietpi": ("DietPi-Docs", 18436, ("/docs/index-de/", "/docs/en/index-en/"), "DietPi Docs"),
    "raspberry": ("Raspberry-Pi-Documentation", 18437, ("/", "/en/"), "Raspberry PI Docs"),
    "debian": ("Debian-Referenz", 18435, ("/de/", "/en/"), "Debian-Referenz"),
    "god": ("GOD-Docs", 8766, ("/",), "GOD Docs"),
    "zentrader": ("ZenTrade_AI", 18440, ("/",), "ZenTrader AI Docs"),
}


def run_server(project):
    repo, port, _, _ = PROJECTS[project]
    directory = REPOS / repo
    if project in ("dietpi", "raspberry"):
        environment = "dietpi-docs-preview" if project == "dietpi" else "pi-docs-preview"
        command = f'''set -eu
venv=~/.cache/{environment}
if ! "$venv/bin/python" -c "import mkdocs, material" >/dev/null 2>&1; then
    python3 -m venv "$venv"
    "$venv/bin/python" -m pip install -r requirements.txt
fi
exec "$venv/bin/python" scripts/serve.py
'''
        subprocess.run(["wsl.exe", "-d", "Ubuntu", "--", "bash", "-s"], cwd=directory, input=command.encode("utf-8"), check=True)
    elif project == "debian":
        subprocess.run(["powershell.exe", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", "serve.ps1"], cwd=directory, check=True)
    elif project == "god":
        subprocess.run([sys.executable, "build.py"], cwd=directory, check=True)
        subprocess.run([sys.executable, "-m", "http.server", str(port), "--bind", "127.0.0.1",
                        "--directory", "dist"], cwd=directory, check=True)
    else:
        python = REPOS / "Debian-Referenz" / ".venv/Scripts/python.exe"
        if not python.is_file():
            environment = STATE / "zentrader-venv"
            python = environment / "Scripts/python.exe"
            if not python.is_file():
                subprocess.run([sys.executable, "-m", "venv", str(environment)], check=True)
            if subprocess.run([str(python), "-c", "import mkdocs, material"]).returncode:
                subprocess.run([str(python), "-m", "pip", "install", "mkdocs==1.6.1", "mkdocs-material==9.7.6"], check=True)
        subprocess.run([str(python), "-m", "mkdocs", "serve"], cwd=directory, check=True)


def ready(port, paths, title):
    for path in paths:
        try:
            with urlopen(f"http://127.0.0.1:{port}{path}", timeout=2) as response:
                if title.lower() not in response.read(64 * 1024).decode("utf-8").lower():
                    return False
        except (URLError, OSError, UnicodeError):
            return False
    return True


def launch(projects, open_browser):
    STATE.mkdir(parents=True, exist_ok=True)
    pending = {}
    failed = []
    for project in projects:
        repo, port, paths, title = PROJECTS[project]
        if ready(port, paths, title):
            pending[project] = None
            continue
        with socket.socket() as connection:
            if connection.connect_ex(("127.0.0.1", port)) == 0:
                print(f"{title}: Port {port} ist bereits belegt.", flush=True)
                failed.append(project)
                continue
        log = STATE / f"{project}.log"
        with log.open("wb") as stream:
            pending[project] = subprocess.Popen(
                [sys.executable, __file__, "--serve", project],
                cwd=REPOS / repo, stdin=subprocess.DEVNULL, stdout=stream, stderr=subprocess.STDOUT,
                creationflags=subprocess.CREATE_NO_WINDOW | subprocess.CREATE_NEW_PROCESS_GROUP,
            )
        print(f"{title}: Start läuft. Protokoll: {log}", flush=True)

    deadline = time.monotonic() + 420
    while pending and time.monotonic() < deadline:
        for project, process in list(pending.items()):
            _, port, paths, title = PROJECTS[project]
            if ready(port, paths, title):
                urls = [f"http://127.0.0.1:{port}{path}" for path in paths]
                print(f"{title}: {' | '.join(urls)}", flush=True)
                if open_browser:
                    webbrowser.open_new_tab(urls[0])
            elif process is not None and process.poll() is not None:
                print(f"{title}: Start fehlgeschlagen. Protokoll: {STATE / (project + '.log')}", flush=True)
                failed.append(project)
            else:
                continue
            del pending[project]
        if pending:
            time.sleep(2)
    for project in pending:
        print(f"{PROJECTS[project][3]}: Antwort ausstehend. Protokoll: {STATE / (project + '.log')}")
    return int(bool(failed or pending))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", choices=PROJECTS, action="append")
    parser.add_argument("--open", action="store_true", help="Open the homepages once the servers are ready.")
    parser.add_argument("--serve", choices=PROJECTS, help=argparse.SUPPRESS)
    options = parser.parse_args()
    if options.serve:
        run_server(options.serve)
    else:
        sys.exit(launch(options.project or PROJECTS, options.open))
