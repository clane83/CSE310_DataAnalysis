from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import os
import subprocess
import sys

BASE_DIR = Path(__file__).resolve().parent
HOST = "127.0.0.1"


class ReportHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(BASE_DIR), **kwargs)

    def do_GET(self):
        if self.path in ("/", "/index.html"):
            self.path = "/index.html"
            return super().do_GET()

        if self.path == "/run-report":
            return self.generate_report()

        return super().do_GET()

    def generate_report(self):
        env = os.environ.copy()
        env["MPLBACKEND"] = "Agg"
        env["MPLCONFIGDIR"] = str(BASE_DIR / ".matplotlib")

        try:
            subprocess.run(
                [sys.executable, "analysis.py"],
                cwd=BASE_DIR,
                env=env,
                check=True,
            )
        except subprocess.CalledProcessError:
            self.send_error(500, "The report could not be generated.")
            return

        self.path = "/report.html"
        return super().do_GET()


if __name__ == "__main__":
    server = ThreadingHTTPServer((HOST, 0), ReportHandler)
    port = server.server_address[1]
    print(f"Open http://{HOST}:{port} in your browser", flush=True)
    server.serve_forever()
