#!/usr/bin/env python3
# Каждые 10 минут: только сегодняшние события Google Calendar и праздники РФ → табло CAR 3-750S.
# Запуск на Pi 3: панель в той же сети, Pi 5 не участвует.
# Обновлено: 2026-12-23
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
CALENDARS = (
    "primary",
    "ru.russian#holiday@group.v.calendar.google.com",
)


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


def event_sort_key(ev: dict) -> str:
    start = ev.get("start") or {}
    return start.get("dateTime") or start.get("date") or ""


def fetch_calendar(token: str, calendar_id: str, tmin: str, tmax: str) -> list[dict]:
    q = urllib.parse.urlencode(
        {
            "maxResults": 12,
            "singleEvents": "true",
            "orderBy": "startTime",
            "timeMin": tmin,
            "timeMax": tmax,
        }
    )
    cid = urllib.parse.quote(calendar_id, safe="")
    raw = curl(
        [
            "-H",
            "Authorization: Bearer " + token,
            "https://www.googleapis.com/calendar/v3/calendars/" + cid + "/events?" + q,
        ]
    )
    data = json.loads(raw)
    if "error" in data:
        raise RuntimeError(
            "calendar %s: %s" % (calendar_id, str(data["error"].get("message", "ошибка"))[:120])
        )
    return list(data.get("items") or [])


def fetch_events(token: str) -> list[dict]:
    now = datetime.now(MSK)
    day0 = now.replace(hour=0, minute=0, second=0, microsecond=0)
    tmin = day0.isoformat()
    tmax = (day0 + timedelta(days=1)).isoformat()
    seen = set()
    out = []
    for calendar_id in CALENDARS:
        for ev in fetch_calendar(token, calendar_id, tmin, tmax):
            key = (event_sort_key(ev), (ev.get("summary") or "").strip().lower())
            if key in seen:
                continue
            seen.add(key)
            out.append(ev)
    out.sort(key=event_sort_key)
    return out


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


def event_day(ev: dict) -> str:
    start = ev.get("start") or {}
    if start.get("dateTime"):
        dt = datetime.fromisoformat(start["dateTime"].replace("Z", "+00:00")).astimezone(MSK)
        return dt.strftime("%Y-%m-%d")
    return start.get("date") or ""


def event_covers_today(ev: dict, today: str) -> bool:
    start = ev.get("start") or {}
    end = ev.get("end") or {}
    if start.get("date"):
        start_day = start.get("date") or ""
        end_day = end.get("date") or start_day
        return start_day <= today < end_day
    return event_day(ev) == today


def build_line(events: list[dict]) -> str:
    today = datetime.now(MSK).strftime("%Y-%m-%d")
    today_events = [ev for ev in events if event_covers_today(ev, today)]
    if not today_events:
        return "СЕГОДНЯ ПЛАНОВ НЕТ"
    parts = [fmt_event(ev) for ev in today_events]
    return ("СЕГОДНЯ " + "  ".join(parts))[:160]


def push_direct(text: str) -> str:
    url = PANEL.rstrip("/") + "/remind?" + urllib.parse.urlencode({"t": text})
    r = subprocess.run(
        ["curl", "-sS", "-m", "8", url],
        capture_output=True,
        text=True,
    )
    if r.returncode != 0:
        raise RuntimeError((r.stderr or r.stdout or "curl fail").strip()[:200])
    return (r.stdout or "").strip()


def push_panel(text: str) -> str:
    # Pi 3 (hostname pi) сам в сети гаража и ходит на табло напрямую.
    if os.environ.get("MARQUEE_DIRECT") == "1" or os.uname().nodename == "pi":
        return push_direct(text)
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
