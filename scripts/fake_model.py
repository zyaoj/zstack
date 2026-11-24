"""Stand in for a model API in CI, to see what Claude Code and Codex send to the model.

python3 scripts/fake_model.py serve PORT LOG   records each request body in LOG and answers 400
python3 scripts/fake_model.py check LOG RULE   fails unless every line of RULE's body reached the model
"""

import json
import re
import sys
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path


def serve(port, log):
    class Handler(BaseHTTPRequestHandler):
        def answer(self):
            body = self.rfile.read(int(self.headers.get("Content-Length") or 0)).decode(errors="replace")
            with open(log, "a") as out:
                out.write(json.dumps({"method": self.command, "path": self.path, "body": body}) + "\n")
            reply = json.dumps({"type": "error", "error": {"type": "invalid_request_error", "message": "fake model"}}).encode()
            self.send_response(400)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(reply)))
            self.end_headers()
            self.wfile.write(reply)

        do_GET = do_POST = answer

    HTTPServer(("127.0.0.1", int(port)), Handler).serve_forever()


def strings(value):
    if isinstance(value, str):
        try:
            yield from strings(json.loads(value))
        except ValueError:
            yield value
    elif isinstance(value, dict):
        for item in value.values():
            yield from strings(item)
    elif isinstance(value, list):
        for item in value:
            yield from strings(item)


def check(log, rule):
    sent = "\n".join(text for line in Path(log).read_text().splitlines() for text in strings(json.loads(line)["body"]))
    body = re.sub(r"^---\n.*?\n---\n", "", Path(rule).read_text(), count=1, flags=re.S)
    missing = [line for line in map(str.strip, body.splitlines()) if line and line not in sent]
    for line in missing:
        print(f"not sent to the model: {line}")
    print(f"{len(Path(log).read_text().splitlines())} request(s) recorded")
    sys.exit(1 if missing else 0)


if __name__ == "__main__":
    {"serve": serve, "check": check}[sys.argv[1]](*sys.argv[2:])
