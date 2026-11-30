#!/usr/bin/env python3
"""Local page for a batched review of merged pull requests not yet labelled `reviewed`.

Reads everything from GitHub at request time, and media through an optional --media-script.
Every button press is appended to the events file, which the session watches.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import threading
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote

HERE = Path(__file__).resolve().parent
REPO = Path.cwd()
REVIEWED_LABEL = "reviewed"
RISK_ORDER = {"high": 0, "medium": 1, "unrated": 2, "low": 3}
RISK_LINE = re.compile(r"(?im)^[\s>*_-]*risk(?:\s+level)?[\s*_]*:[\s*_]*(low|medium|high)\b")
TICKET_REF = re.compile(r"#(\d+)")
MEDIA_SUFFIXES = {".png", ".jpg", ".jpeg", ".webp", ".gif", ".mp4", ".mov", ".webm"}
# Filled from --diff NAME=PREFIX: diffs shown in full, such as API descriptions and migrations.
SCRIPTED_DIFFS: list[tuple[str, tuple[str, ...]]] = []
MEDIA_SCRIPT: Path | None = None
ACTIONS = {"approve", "flag", "simulate", "preview", "preview-exact"}


def gh(*args: str) -> str:
    result = subprocess.run(("gh", *args), cwd=REPO, capture_output=True, text=True)
    if result.returncode != 0:
        raise RuntimeError(f"gh {' '.join(args[:2])}: {result.stderr.strip()}")
    return result.stdout


def risk_of(body: str) -> str:
    match = RISK_LINE.search(body or "")
    return match.group(1).lower() if match else "unrated"


def queue(since: str) -> list[dict]:
    raw = gh(
        "pr", "list", "--state", "merged", "--limit", "500",
        "--search", f"merged:>={since} -label:{REVIEWED_LABEL}",
        "--json", "number,title,body,mergedAt,url,author",
    )  # fmt: skip
    items = [
        {
            "number": pr["number"],
            "title": pr["title"],
            "url": pr["url"],
            "mergedAt": pr["mergedAt"],
            "author": (pr.get("author") or {}).get("login", ""),
            "risk": risk_of(pr["body"]),
        }
        for pr in json.loads(raw)
    ]
    items.sort(key=lambda i: (RISK_ORDER[i["risk"]], i["mergedAt"]))
    return items


def split_diff(diff: str) -> dict[str, str]:
    files: dict[str, str] = {}
    current = None
    for line in diff.splitlines(keepends=True):
        header = re.match(r"diff --git a/(\S+) b/(\S+)", line)
        if header:
            current = header.group(2)
            files[current] = ""
        if current is not None:
            files[current] += line
    return files


def tickets_of(number: int, title: str, body: str, closing: list[dict]) -> list[int]:
    found = [ref["number"] for ref in closing]
    for text in (title, body):
        for ref in TICKET_REF.findall(text or ""):
            value = int(ref)
            if value != number and value not in found:
                found.append(value)
    return found[:8]


def item(number: int, cache: Path) -> dict:
    pr = json.loads(
        gh(
            "pr",
            "view",
            str(number),
            "--json",
            "number,title,body,url,mergedAt,files,closingIssuesReferences,labels",
        )  # fmt: skip
    )
    files = [f["path"] for f in pr["files"]]
    diffs: dict[str, str] = {}
    if any(p.startswith(prefixes) for _, prefixes in SCRIPTED_DIFFS for p in files):
        by_file = split_diff(gh("pr", "diff", str(number)))
        for name, prefixes in SCRIPTED_DIFFS:
            text = "".join(d for path, d in by_file.items() if path.startswith(prefixes))
            if text:
                diffs[name] = text
    tickets = []
    for ticket in tickets_of(number, pr["title"], pr["body"], pr["closingIssuesReferences"]):
        try:
            issue = json.loads(
                gh("issue", "view", str(ticket), "--json", "number,title,url,state,body")
            )
        except RuntimeError:
            continue
        if "/issues/" in issue["url"]:
            tickets.append(issue)
    return {
        "number": number,
        "title": pr["title"],
        "url": pr["url"],
        "mergedAt": pr["mergedAt"],
        "body": pr["body"],
        "risk": risk_of(pr["body"]),
        "files": files,
        "tickets": tickets,
        "diffs": diffs,
        "media": media(number, cache),
        "reviewed": any(label["name"] == REVIEWED_LABEL for label in pr["labels"]),
    }


def media(number: int, cache: Path) -> dict:
    folder = cache / str(number)
    if MEDIA_SCRIPT is None:
        return {"files": [], "error": None}
    if not folder.exists():
        result = subprocess.run(
            (sys.executable, str(MEDIA_SCRIPT), "fetch",
             "--pr", str(number), "--dest", str(folder)),
            cwd=REPO, capture_output=True, text=True,
        )  # fmt: skip
        if result.returncode != 0:
            return {"files": [], "error": (result.stderr or result.stdout).strip()[-300:]}
    files = sorted(
        p.relative_to(folder).as_posix()
        for p in folder.rglob("*")
        if p.is_file() and p.suffix.lower() in MEDIA_SUFFIXES
    )
    return {"files": [f"/media/{number}/{name}" for name in files], "error": None}


def approve(number: int) -> dict:
    gh("pr", "edit", str(number), "--add-label", REVIEWED_LABEL)
    if MEDIA_SCRIPT is None:
        return {"labelled": True, "media": ""}
    result = subprocess.run(
        (sys.executable, str(MEDIA_SCRIPT), "retire", "--pr", str(number)),
        cwd=REPO, capture_output=True, text=True,
    )  # fmt: skip
    return {"labelled": True, "media": (result.stdout or result.stderr).strip()}


def ensure_label() -> None:
    names = json.loads(gh("label", "list", "--search", REVIEWED_LABEL, "--json", "name"))
    if not any(n["name"] == REVIEWED_LABEL for n in names):
        gh("label", "create", REVIEWED_LABEL, "--color", "0E8A16",
           "--description", "Reviewed after merge in the review queue")  # fmt: skip


class Handler(BaseHTTPRequestHandler):
    server_version = "ReviewQueue/1"
    since = ""
    cache = Path(".")
    events = Path(".")
    lock = threading.Lock()

    def log_message(self, format, *args):  # noqa: A002
        return

    def _send(self, status: int, body: bytes, content_type: str) -> None:
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def _json(self, status: int, payload) -> None:
        self._send(status, json.dumps(payload).encode(), "application/json")

    def do_GET(self) -> None:  # noqa: N802
        try:
            if self.path in ("/", "/index.html"):
                self._send(200, (HERE / "page.html").read_bytes(), "text/html; charset=utf-8")
            elif self.path == "/api/queue":
                self._json(200, queue(self.since))
            elif match := re.fullmatch(r"/api/item/(\d+)", self.path):
                self._json(200, item(int(match.group(1)), self.cache))
            elif match := re.fullmatch(r"/media/(\d+)/(.+)", self.path):
                root = (self.cache / match.group(1)).resolve()
                target = (root / unquote(match.group(2))).resolve()
                if not target.is_relative_to(root) or not target.is_file():
                    self._json(404, {"error": "not found"})
                    return
                kind = {".mp4": "video/mp4", ".mov": "video/quicktime", ".webm": "video/webm"}.get(
                    target.suffix.lower(), f"image/{target.suffix.lower().lstrip('.')}"
                )
                self._send(200, target.read_bytes(), kind)
            else:
                self._json(404, {"error": "not found"})
        except Exception as exc:  # noqa: BLE001
            self._json(500, {"error": str(exc)})

    def do_POST(self) -> None:  # noqa: N802
        if self.path != "/api/action":
            self._json(404, {"error": "not found"})
            return
        try:
            payload = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))))
            action, number = payload["action"], int(payload["pr"])
            if action not in ACTIONS:
                raise ValueError(f"unknown action {action}")
            outcome = approve(number) if action == "approve" else {}
            event = {
                "at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                "action": action,
                "pr": number,
                "note": str(payload.get("note", ""))[:4000],
                **outcome,
            }
            with self.lock, self.events.open("a") as handle:
                handle.write(json.dumps(event) + "\n")
            self._json(200, event)
        except Exception as exc:  # noqa: BLE001
            self._json(500, {"error": str(exc)})


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--port", type=int, default=8765)
    parser.add_argument("--since", required=True, help="first merge date in the queue, YYYY-MM-DD")
    parser.add_argument("--state", type=Path, default=REPO / ".review-queue")
    parser.add_argument("--diff", action="append", default=[], metavar="NAME=PREFIX[,PREFIX]",
                        help="show changes under these path prefixes in full, under NAME")
    parser.add_argument("--media-script", type=Path,
                        help="script with `fetch --pr N --dest DIR` and `retire --pr N` commands")
    args = parser.parse_args()
    global MEDIA_SCRIPT
    MEDIA_SCRIPT = args.media_script.resolve() if args.media_script else None
    for spec in args.diff:
        name, _, prefixes = spec.partition("=")
        SCRIPTED_DIFFS.append((name, tuple(p for p in prefixes.split(",") if p)))
    args.state.mkdir(parents=True, exist_ok=True)
    Handler.since = args.since
    Handler.cache = args.state / "media"
    Handler.events = args.state / "events.jsonl"
    Handler.events.touch()
    ensure_label()
    server = ThreadingHTTPServer(("127.0.0.1", args.port), Handler)
    print(f"review queue: http://127.0.0.1:{args.port}  events: {Handler.events}", flush=True)
    server.serve_forever()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
