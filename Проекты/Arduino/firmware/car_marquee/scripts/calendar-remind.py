#!/usr/bin/env python3
# Каждый час: ближайшие события Google Calendar → бегущая строка на CAR 3-750S.
# Обновлено: 2026-12-22
from __future__ import annotations

import json
import os
import shlex
import subprocess
import sys
import time
import urllib.parse
from datetime import datetime, timedelta, timezone

MSK = timezone(timedelta(hours=3))
TOKEN_PATH = os.path.expanduser("~/.local/share/google-mcp/tokens.json")
CRED_PATH = os.path.expanduser("~/.config/google-mcp/credentials.json")
PROXY = os.environ.get("GOOGLE_MCP_PROXY", "socks5h://127.0.0.1:10808")
PANEL = os.environ.get("MARQUEE_URL", "http://10.0.20.80")
PI3 = os.environ.get("PI3_SSH", "pi3")
LOG = os.path.expanduser("~/logs/car-marquee-calendar.log")


def log(msg: str) -> None:
    os.makedirs(os.path.dirname(LOG), exist_ok=True)
    line = datetime.now(MSK).strftime("%Y-%m-%d %H:%M:%S") + " " + msg
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)


def curl(args: list[str], timeout: int = 25) -> str:
    cmd = ["curl", "-sS", "-m", str(timeout), "--proxy", PROXY] + args
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError((r.stderr or r.stdout or "curl fail").strip()[:200])
    return r.stdout


def load_json(path: str) -> dict:
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def save_token(data: dict) -> None:
    tmp = TOKEN_PATH + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(data, f)
    os.chmod(tmp, 0o600)
    os.replace(tmp, TOKEN_PATH)


def access_token() -> str:
    tok = load_json(TOKEN_PATH)
    exp = int(tok.get("expiry_date") or 0)
    if tok.get("access_token") and exp > int(time.time() * 1000) + 60000:
        return tok["access_token"]
    cred = load_json(CRED_PATH)
    inst = cred.get("installed") or cred.get("web") or {}
    body = urllib.parse.urlencode(
        {
            "client_id": inst["client_id"],
            "client_secret": inst["client_secret"],
            "refresh_token": tok["refresh_token"],
            "grant_type": "refresh_token",
        }
    )
    raw = curl(
        [
            "-X",
            "POST",
            "https://oauth2.googleapis.com/token",
            "-H",
            "Content-Type: application/x-www-form-urlencoded",
            "--data",
            body,
        ]
    )
    fresh = json.loads(raw)
    if "access_token" not in fresh:
        raise RuntimeError("не удалось обновить токен Google")
    tok["access_token"] = fresh["access_token"]
    tok["expiry_date"] = int(time.time() * 1000) + int(fresh.get("expires_in", 3600)) * 1000
    if fresh.get("refresh_token"):
        tok["refresh_token"] = fresh["refresh_token"]
    save_token(tok)
    return tok["access_token"]


def fetch_events(token: str) -> list[dict]:
    now = datetime.now(MSK)
    tmin = now.isoformat()
    tmax = (now + timedelta(days=7)).isoformat()
    q = urllib.parse.urlencode(
        {
            "maxResults": 8,
            "singleEvents": "true",
            "orderBy": "startTime",
            "timeMin": tmin,
            "timeMax": tmax,
        }
    )
    raw = curl(
        [
            "-H",
            "Authorization: Bearer " + token,
            "https://www.googleapis.com/calendar/v3/calendars/primary/events?" + q,
        ]
    )
    data = json.loads(raw)
    if "error" in data:
        raise RuntimeError("calendar: " + str(data["error"].get("message", "ошибка"))[:160])
    return list(data.get("items") or [])


def fmt_event(ev: dict) -> str:
    title = (ev.get("summary") or "СОБЫТИЕ").strip()
    start = ev.get("start") or {}
    if start.get("dateTime"):
        dt = datetime.fromisoformat(start["dateTime"].replace("Z", "+00:00")).astimezone(MSK)
        when = dt.strftime("%d.%m %H:%M")
    else:
        day = start.get("date") or ""
        try:
            dt = datetime.strptime(day, "%Y-%m-%d")
            when = dt.strftime("%d.%m")
        except ValueError:
            when = day
    text = (when + " " + title).upper()
    return " ".join(text.split())


def build_line(events: list[dict]) -> str:
    if not events:
        return "КАЛЕНДАРЬ СВОБОДЕН"
    parts = [fmt_event(ev) for ev in events[:3]]
    line = "КАЛЕНДАРЬ  " + "   ".join(parts)
    return line[:160]


def push_panel(text: str) -> str:
    remote = "curl -sS -m 8 -G --data-urlencode {} {}".format(
        shlex.quote("t=" + text),
        shlex.quote(PANEL.rstrip("/") + "/remind"),
    )
    r = subprocess.run(
        ["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=8", PI3, remote],
        capture_output=True,
        text=True,
    )
    if r.returncode != 0:
        raise RuntimeError((r.stderr or r.stdout or "ssh/curl fail").strip()[:200])
    return (r.stdout or "").strip()


def main() -> int:
    try:
        token = access_token()
        events = fetch_events(token)
        line = build_line(events)
        ans = push_panel(line)
        log("ok events=%d text=%s panel=%s" % (len(events), line, ans))
        return 0
    except Exception as e:
        log("err " + str(e)[:200])
        return 1


if __name__ == "__main__":
    sys.exit(main())
