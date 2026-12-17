"""Stand in for a model API in CI, to see what Claude Code, Codex, and pi send to the model.

python3 scripts/fake_model.py serve PORT LOG [COMMAND]   records each request body in LOG. With COMMAND, the model
    asks once to run COMMAND in the shell, then ends the turn. Without it, every request gets a 400.
python3 scripts/fake_model.py check LOG RULE   fails unless every line of RULE's body reached the model
python3 scripts/fake_model.py sent LOG TEXT    fails unless TEXT reached the model
"""

import json
import re
import sys
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

SHELL_TOOLS = ("Bash", "bash")


def sse(events):
    return "".join(f"event: {event['type']}\ndata: {json.dumps(event)}\n\n" for event in events)


def claude_turn(command, tool="Bash"):
    message = {"id": "msg_1", "type": "message", "role": "assistant", "model": "fake", "content": [], "stop_reason": None, "stop_sequence": None, "usage": {"input_tokens": 1, "output_tokens": 1}}
    if command:
        block, delta, stop = {"type": "tool_use", "id": "toolu_1", "name": tool, "input": {}}, {"type": "input_json_delta", "partial_json": json.dumps({"command": command})}, "tool_use"
    else:
        block, delta, stop = {"type": "text", "text": ""}, {"type": "text_delta", "text": "Done."}, "end_turn"
    return sse([
        {"type": "message_start", "message": message},
        {"type": "content_block_start", "index": 0, "content_block": block},
        {"type": "content_block_delta", "index": 0, "delta": delta},
        {"type": "content_block_stop", "index": 0},
        {"type": "message_delta", "delta": {"stop_reason": stop, "stop_sequence": None}, "usage": {"output_tokens": 1}},
        {"type": "message_stop"},
    ])


def codex_turn(command):
    if command:
        item = {"type": "function_call", "call_id": "call_1", "name": "exec_command", "arguments": json.dumps({"cmd": command})}
    else:
        item = {"type": "message", "role": "assistant", "id": "msg_1", "content": [{"type": "output_text", "text": "Done."}]}
    usage = {"input_tokens": 0, "input_tokens_details": None, "output_tokens": 0, "output_tokens_details": None, "total_tokens": 0}
    return sse([
        {"type": "response.created", "response": {"id": "resp_1"}},
        {"type": "response.output_item.done", "item": item},
        {"type": "response.completed", "response": {"id": "resp_1", "usage": usage}},
    ])


def blocks(items):
    for item in items if isinstance(items, list) else []:
        if isinstance(item, dict):
            yield item
            yield from blocks(item.get("content"))


def turn_for(method, path, body, command):
    if not command or method != "POST":
        return None
    try:
        request = json.loads(body)
    except ValueError:
        return None
    if path.startswith("/v1/responses"):
        answered = any(item.get("type") == "function_call_output" for item in blocks(request.get("input")))
        return codex_turn(None if answered else command)
    shell = next((tool["name"] for tool in request.get("tools") or [] if isinstance(tool, dict) and tool.get("name") in SHELL_TOOLS), None)
    if path.startswith("/v1/messages") and shell:
        answered = any(item.get("type") == "tool_result" for item in blocks(request.get("messages")))
        return claude_turn(None if answered else command, shell)
    return None


def serve(port, log, command=None):
    class Handler(BaseHTTPRequestHandler):
        def answer(self):
            body = self.rfile.read(int(self.headers.get("Content-Length") or 0)).decode(errors="replace")
            with open(log, "a") as out:
                out.write(json.dumps({"method": self.command, "path": self.path, "body": body}) + "\n")
            turn = turn_for(self.command, self.path, body, command)
            if turn is None:
                reply, status, kind = json.dumps({"type": "error", "error": {"type": "invalid_request_error", "message": "fake model"}}).encode(), 400, "application/json"
            else:
                reply, status, kind = turn.encode(), 200, "text/event-stream"
            self.send_response(status)
            self.send_header("Content-Type", kind)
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


def sent_text(log):
    lines = Path(log).read_text().splitlines()
    print(f"{len(lines)} request(s) recorded")
    return "\n".join(text for line in lines for text in strings(json.loads(line)["body"]))


def check(log, rule):
    sent = sent_text(log)
    body = re.sub(r"^---\n.*?\n---\n", "", Path(rule).read_text(), count=1, flags=re.S)
    missing = [line for line in map(str.strip, body.splitlines()) if line and line not in sent]
    for line in missing:
        print(f"not sent to the model: {line}")
    sys.exit(1 if missing else 0)


def sent(log, text):
    found = text in sent_text(log)
    print(f"{'sent' if found else 'not sent'} to the model: {text}")
    sys.exit(0 if found else 1)


if __name__ == "__main__":
    {"serve": serve, "check": check, "sent": sent}[sys.argv[1]](*sys.argv[2:])
