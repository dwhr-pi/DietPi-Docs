"""Build and serve the German and English editions on a single local port."""

import argparse
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=18436)
    args = parser.parse_args()
    project = Path(__file__).resolve().parents[1]

    with TemporaryDirectory(prefix="dietpi-docs-") as directory:
        root = Path(directory)
        handler = partial(SimpleHTTPRequestHandler, directory=root)
        with ThreadingHTTPServer(("127.0.0.1", args.port), handler) as server:
            for config, output in (("mkdocs.yml", root / "docs"), ("mkdocs(en).yml", root / "docs" / "en")):
                subprocess.run(
                    [sys.executable, "-m", "mkdocs", "build", "-f", config, "-d", str(output)],
                    cwd=project,
                    check=True,
                )
            print(f"DietPi Docs: http://127.0.0.1:{server.server_port}/docs/index-de/", flush=True)
            try:
                server.serve_forever()
            except KeyboardInterrupt:
                pass


if __name__ == "__main__":
    main()
