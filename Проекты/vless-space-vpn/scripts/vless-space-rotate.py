#!/usr/bin/env python3
"""Ротация локаций VLESS SPACE.

Обновлено: 2026-12-24

Ссылку подписки не меняет. Берёт узлы из сохранённого URL и переключает
рабочую локацию. Команды:
  probe          проверить уникальные узлы, ничего не переключать
  nightly        в 03:05 сменить локацию на следующую рабочую
  ensure         если текущий узел мёртв или пропал из подписки — взять другой
  office-nightly то же для офисного Keenetic
  office-ensure  если офисный SOCKS мёртв — взять рабочий узел
  status         текущий узел и последний результат
"""
from __future__ import annotations

import argparse
import base64
import fcntl
import json
import os
import shutil
import socket
import subprocess
import sys
import tempfile
import time
import urllib.request
from datetime import datetime
from pathlib import Path
from urllib.parse import parse_qs, unquote, urlparse

HOME = Path.home()
STATE_DIR = HOME / ".local/share/vless-space"
LOG_PATH = STATE_DIR / "rotate.log"
LOCK_PATH = STATE_DIR / "rotate.lock"
SUB_CANDIDATES = [
    HOME / ".config/vless-space/subscription.url",
    Path("/home/pi/Documents/Проекты/vless-space-vpn/credentials/subscription.env"),
]
PROBE_PORT = 18081
OFFICE_HOST = os.environ.get("KEENETIC_OFFICE_ENTWARE", "192.168.1.1")
OFFICE_PORT = os.environ.get("KEENETIC_ENTWARE_SSH", "222")
OFFICE_PASS = os.environ.get("KEENETIC_ENTWARE_PASS", "keenetic")

# Порядок обхода: сначала ближние европейские, затем остальные.
# Повторы Gemini/Russia/Asia с тем же IP отбрасываются при разборе.
NAME_ORDER = [
    "Netherlands",
    "Netherlands #2",
    "Latvia",
    "Germany",
    "Estonia",
    "Estonia #2",
    "Finland",
    "Sweden",
    "Poland",
    "Moldova",
    "Kazakhstan",
    "France",
    "Turkey",
    "USA",
    "Canada",
]


def now_iso() -> str:
    return datetime.now().astimezone().isoformat(timespec="seconds")


def log(msg: str) -> None:
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    line = f"{now_iso()} {msg}"
    print(line, flush=True)
    with LOG_PATH.open("a", encoding="utf-8") as fh:
        fh.write(line + "\n")
    try:
        if LOG_PATH.stat().st_size > 512_000:
            tail = LOG_PATH.read_text(encoding="utf-8", errors="replace").splitlines()[-200:]
            LOG_PATH.write_text("\n".join(tail) + "\n", encoding="utf-8")
    except OSError:
        pass


def detect_role() -> str:
    if (HOME / "vpn/xray-pi5/config.json").exists():
        return "pi5"
    if (HOME / "vpn/xray-pi3/config.json").exists():
        return "pi3"
    if (HOME / "vpn/xray-kali/config.json").exists():
        return "kali"
    raise SystemExit("не найден локальный конфиг xray")


def config_dir(role: str) -> Path:
    return {
        "pi5": HOME / "vpn/xray-pi5",
        "pi3": HOME / "vpn/xray-pi3",
        "kali": HOME / "vpn/xray-kali",
    }[role]


def mode_is_space() -> bool:
    path = HOME / ".config/vpn-active"
    if not path.exists():
        return False
    return path.read_text(encoding="utf-8").strip() in {"space", "spare"}


def subscription_url() -> str:
    env_url = os.environ.get("VLESS_SPACE_SUB_URL", "").strip()
    if env_url:
        return env_url
    path = SUB_CANDIDATES[0]
    if path.exists():
        return path.read_text(encoding="utf-8").strip()
    env_file = SUB_CANDIDATES[1]
    if env_file.exists():
        for line in env_file.read_text(encoding="utf-8").splitlines():
            if line.startswith("VLESS_SPACE_SUB_URL="):
                return line.split("=", 1)[1].strip().strip("'").strip('"')
    raise SystemExit("нет URL подписки VLESS SPACE")


def fetch_subscription() -> str:
    url = subscription_url()
    req = urllib.request.Request(url, headers={"User-Agent": "v2rayN/6.45"})
    errors = []
    for opener in (
        urllib.request.build_opener(),
        urllib.request.build_opener(
            urllib.request.ProxyHandler(
                {"http": "socks5h://127.0.0.1:10808", "https": "socks5h://127.0.0.1:10808"}
            )
        ),
    ):
        try:
            with opener.open(req, timeout=25) as resp:
                raw = resp.read()
            text = raw.decode("utf-8", "replace").strip()
            if "vless://" not in text:
                pad = "=" * ((4 - len(text) % 4) % 4)
                text = base64.b64decode(text + pad).decode("utf-8", "replace")
            if "vless://" not in text:
                raise RuntimeError("подписка без vless://")
            cache = STATE_DIR / "subscription.cache"
            STATE_DIR.mkdir(parents=True, exist_ok=True)
            cache.write_text(text, encoding="utf-8")
            os.chmod(cache, 0o600)
            return text
        except Exception as exc:  # noqa: BLE001 — нужен запасной путь через SOCKS
            errors.append(str(exc))
    cache = STATE_DIR / "subscription.cache"
    if cache.exists():
        log("WARN: подписка не скачалась, беру кэш")
        return cache.read_text(encoding="utf-8")
    raise SystemExit("не удалось скачать подписку: " + " | ".join(errors))


def parse_nodes(payload: str) -> list[dict]:
    nodes = []
    seen = set()
    for raw in payload.splitlines():
        line = raw.strip()
        if not line.startswith("vless://"):
            continue
        parsed = urlparse(line)
        query = parse_qs(parsed.query)
        host = parsed.hostname
        if not host or host in seen:
            continue
        seen.add(host)
        name = unquote(parsed.fragment or host)
        # Убрать флаг-эмодзи в начале имени.
        clean = name
        while clean and not clean[0].isalnum():
            clean = clean[1:].lstrip()
        nodes.append(
            {
                "name": clean or host,
                "host": host,
                "port": parsed.port or 443,
                "uuid": parsed.username or "",
                "flow": (query.get("flow") or [""])[0],
                "security": (query.get("security") or ["reality"])[0],
                "network": (query.get("type") or ["tcp"])[0],
                "sni": (query.get("sni") or [""])[0],
                "fp": (query.get("fp") or ["firefox"])[0],
                "pbk": (query.get("pbk") or [""])[0],
                "sid": (query.get("sid") or [""])[0],
                "spx": unquote((query.get("spx") or [""])[0]),
            }
        )

    def sort_key(node: dict) -> tuple:
        try:
            return (0, NAME_ORDER.index(node["name"]))
        except ValueError:
            return (1, node["name"])

    nodes.sort(key=sort_key)
    return nodes


def current_host(role: str) -> str:
    cfg = json.loads((config_dir(role) / "config.json").read_text(encoding="utf-8"))
    for outbound in cfg.get("outbounds", []):
        if outbound.get("protocol") == "vless":
            vnext = (outbound.get("settings") or {}).get("vnext") or []
            if vnext:
                return str(vnext[0].get("address") or "")
    return ""


def tcp_open(host: str, port: int, timeout: float = 3.0) -> bool:
    try:
        with socket.create_connection((host, port), timeout=timeout):
            return True
    except OSError:
        return False


def curl_ip(proxy: str | None, timeout: int = 10) -> str:
    cmd = ["curl", "-sS", "--max-time", str(timeout), "https://api.ipify.org"]
    if proxy:
        cmd[1:1] = ["--proxy", proxy]
    try:
        out = subprocess.check_output(cmd, stderr=subprocess.DEVNULL, text=True).strip()
    except (subprocess.CalledProcessError, FileNotFoundError):
        return ""
    if out.count(".") == 3 and all(part.isdigit() for part in out.split(".")):
        return out
    return ""


def wan_ip() -> str:
    return curl_ip(None, timeout=8)


def socks_ip() -> str:
    return curl_ip("socks5h://127.0.0.1:10808", timeout=10)


def socks_ok() -> bool:
    exit_ip = socks_ip()
    if not exit_ip:
        return False
    direct = wan_ip()
    if direct and exit_ip == direct:
        return False
    return True


def node_outbound(node: dict) -> dict:
    reality = {
        "serverName": node["sni"],
        "fingerprint": node["fp"] or "firefox",
        "publicKey": node["pbk"],
        "shortId": node["sid"],
    }
    if node.get("spx"):
        reality["spiderX"] = node["spx"]
    user = {"id": node["uuid"], "encryption": "none"}
    if node.get("flow"):
        user["flow"] = node["flow"]
    return {
        "protocol": "vless",
        "tag": "proxy",
        "settings": {
            "vnext": [
                {
                    "address": node["host"],
                    "port": int(node["port"]),
                    "users": [user],
                }
            ]
        },
        "streamSettings": {
            "network": node.get("network") or "tcp",
            "security": node.get("security") or "reality",
            "realitySettings": reality,
            "tcpSettings": {"header": {"type": "none"}},
        },
    }


def probe_node(node: dict) -> bool:
    if not node.get("uuid") or not node.get("pbk"):
        return False
    if not tcp_open(node["host"], int(node["port"])):
        return False
    cfg = {
        "log": {"loglevel": "warning"},
        "inbounds": [
            {
                "listen": "127.0.0.1",
                "port": PROBE_PORT,
                "protocol": "socks",
                "settings": {"udp": False},
            }
        ],
        "outbounds": [node_outbound(node), {"protocol": "freedom", "tag": "direct"}],
    }
    xray = shutil.which("xray") or "/usr/local/bin/xray"
    with tempfile.TemporaryDirectory(prefix="vless-probe-") as tmp:
        path = Path(tmp) / "config.json"
        path.write_text(json.dumps(cfg), encoding="utf-8")
        proc = subprocess.Popen(
            [xray, "run", "-c", str(path)],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        try:
            deadline = time.time() + 4
            while time.time() < deadline:
                if tcp_open("127.0.0.1", PROBE_PORT, timeout=0.3):
                    break
                if proc.poll() is not None:
                    return False
                time.sleep(0.15)
            exit_ip = curl_ip(f"socks5h://127.0.0.1:{PROBE_PORT}", timeout=8)
            if not exit_ip:
                return False
            direct = wan_ip()
            return not (direct and exit_ip == direct)
        finally:
            proc.terminate()
            try:
                proc.wait(timeout=2)
            except subprocess.TimeoutExpired:
                proc.kill()


def patch_local_config(cfg: dict, node: dict) -> dict:
    patched = json.loads(json.dumps(cfg))
    replaced = False
    for idx, outbound in enumerate(patched.get("outbounds", [])):
        if outbound.get("protocol") == "vless":
            tag = outbound.get("tag") or "proxy"
            fresh = node_outbound(node)
            fresh["tag"] = tag
            patched["outbounds"][idx] = fresh
            replaced = True
            break
    if not replaced:
        raise RuntimeError("в конфиге нет vless outbound")
    rules = patched.setdefault("routing", {}).setdefault("rules", [])
    host_rule = None
    for rule in rules:
        ips = rule.get("ip") or []
        if rule.get("outboundTag") == "direct" and any(str(ip).endswith("/32") for ip in ips):
            # Правило обхода самого VPN-сервера: один публичный /32, не LAN.
            if len(ips) == 1 and not str(ips[0]).startswith(("10.", "192.168.", "127.", "172.")):
                host_rule = rule
                break
    if host_rule is None:
        rules.insert(1, {"type": "field", "ip": [f"{node['host']}/32"], "outboundTag": "direct"})
    else:
        host_rule["ip"] = [f"{node['host']}/32"]
    return patched


def apply_local(role: str, node: dict) -> bool:
    directory = config_dir(role)
    active = directory / "config.json"
    space = directory / "config.space.json"
    backup = directory / f"config.json.bak-rotate-{datetime.now().strftime('%Y%m%dT%H%M%S')}"
    original = json.loads(active.read_text(encoding="utf-8"))
    shutil.copy2(active, backup)
    patched = patch_local_config(original, node)
    text = json.dumps(patched, ensure_ascii=False, indent=2) + "\n"
    active.write_text(text, encoding="utf-8")
    space.write_text(text, encoding="utf-8")
    os.chmod(active, 0o600)
    os.chmod(space, 0o600)
    subprocess.run(["sudo", "/usr/local/bin/fix-xray-config.sh"], check=False)
    subprocess.run(["sudo", "systemctl", "restart", "xray.service"], check=False)
    if role == "pi5":
        subprocess.run(
            ["systemctl", "--user", "restart", "cursor-proxy-http.service"],
            check=False,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
    time.sleep(2)
    if socks_ok():
        log(f"OK {role} -> {node['name']} {node['host']} exit={socks_ip()}")
        save_state(role, node, "ok")
        return True
    log(f"FAIL {role} {node['name']} {node['host']} — откат")
    shutil.copy2(backup, active)
    if space.exists():
        shutil.copy2(backup, space)
    subprocess.run(["sudo", "/usr/local/bin/fix-xray-config.sh"], check=False)
    subprocess.run(["sudo", "systemctl", "restart", "xray.service"], check=False)
    time.sleep(2)
    return False


def save_state(role: str, node: dict | None, status: str) -> None:
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    path = STATE_DIR / "rotate-state.json"
    data = {}
    if path.exists():
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            data = {}
    data[role] = {
        "status": status,
        "updated": now_iso(),
        "name": None if node is None else node.get("name"),
        "host": None if node is None else node.get("host"),
        "exit": socks_ip() if role != "office" else office_socks_ip(),
    }
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def working_nodes(nodes: list[dict]) -> list[dict]:
    good = []
    for node in nodes:
        ok = probe_node(node)
        log(f"PROBE {node['name']} {node['host']} {'OK' if ok else 'FAIL'}")
        if ok:
            good.append(node)
    return good


def pick_next(nodes: list[dict], current: str) -> dict | None:
    if not nodes:
        return None
    hosts = [n["host"] for n in nodes]
    if current in hosts:
        start = (hosts.index(current) + 1) % len(nodes)
        ordered = nodes[start:] + nodes[:start]
    else:
        ordered = nodes
    for node in ordered:
        if node["host"] != current or len(nodes) == 1:
            return node
    return nodes[0]


def with_lock(fn):
    def wrapper(*args, **kwargs):
        STATE_DIR.mkdir(parents=True, exist_ok=True)
        with LOCK_PATH.open("a+", encoding="utf-8") as fh:
            fcntl.flock(fh.fileno(), fcntl.LOCK_EX)
            return fn(*args, **kwargs)

    return wrapper


@with_lock
def cmd_probe(role: str) -> int:
    nodes = parse_nodes(fetch_subscription())
    log(f"подписка: {len(nodes)} уникальных узлов, роль {role}")
    good = working_nodes(nodes)
    log(f"рабочих: {len(good)} / {len(nodes)}")
    return 0 if good else 1


@with_lock
def cmd_nightly(role: str) -> int:
    if not mode_is_space():
        log(f"SKIP {role}: режим не space")
        return 0
    nodes = parse_nodes(fetch_subscription())
    current = current_host(role)
    log(f"nightly {role}: сейчас {current or '?'}")
    good = working_nodes(nodes)
    if not good:
        log(f"FAIL {role}: нет рабочих узлов")
        save_state(role, None, "no-working-node")
        return 1
    nxt = pick_next(good, current)
    if nxt is None:
        return 1
    if nxt["host"] == current and socks_ok():
        # Единственный живой узел: обновить ключи из свежей подписки.
        fresh = next(n for n in good if n["host"] == current)
        if apply_local(role, fresh):
            return 0
        return 1
    if apply_local(role, nxt):
        return 0
    # Если выбранный не встал, пробуем остальные рабочие.
    for node in good:
        if node["host"] == nxt["host"]:
            continue
        if apply_local(role, node):
            return 0
    save_state(role, None, "nightly-failed")
    return 1


@with_lock
def cmd_ensure(role: str) -> int:
    if not mode_is_space():
        log(f"SKIP {role}: режим не space")
        return 0
    nodes = parse_nodes(fetch_subscription())
    current = current_host(role)
    known = {n["host"] for n in nodes}
    alive = socks_ok()
    if alive and current in known:
        log(f"OK {role} ensure {current} exit={socks_ip()}")
        return 0
    reason = "socks-fail" if not alive else "host-missing-from-subscription"
    log(f"ENSURE {role}: {reason}, current={current or '?'}")
    good = working_nodes(nodes)
    # Сначала текущий, если он снова ожил после проверки.
    ordered = sorted(good, key=lambda n: 0 if n["host"] == current else 1)
    for node in ordered:
        if apply_local(role, node):
            return 0
    save_state(role, None, "ensure-failed")
    return 1


def office_ssh(script: str, timeout: int = 40) -> subprocess.CompletedProcess:
    env = os.environ.copy()
    for key in ("HTTP_PROXY", "HTTPS_PROXY", "ALL_PROXY", "LD_PRELOAD"):
        env.pop(key, None)
    return subprocess.run(
        [
            "sshpass",
            "-p",
            OFFICE_PASS,
            "ssh",
            "-o",
            "StrictHostKeyChecking=accept-new",
            "-o",
            "ConnectTimeout=12",
            "-p",
            str(OFFICE_PORT),
            f"root@{OFFICE_HOST}",
            "sh",
            "-s",
        ],
        input=script,
        text=True,
        capture_output=True,
        timeout=timeout,
        env=env,
    )


def office_socks_ip() -> str:
    proc = office_ssh(
        "curl -sS --max-time 10 --proxy socks5h://127.0.0.1:10808 https://api.ipify.org || true\n",
        timeout=20,
    )
    text = (proc.stdout or "").strip().splitlines()
    if not text:
        return ""
    ip = text[-1].strip()
    if ip.count(".") == 3:
        return ip
    return ""


def office_mode() -> str:
    proc = office_ssh("cat /opt/etc/xray/vpn-active 2>/dev/null || echo '?'\n", timeout=15)
    return (proc.stdout or "").strip() or "?"


def office_current_host() -> str:
    proc = office_ssh(
        "sed -n 's/.*\"address\": \"\\([0-9.]*\\)\".*/\\1/p' /opt/etc/xray/configs/04_outbounds.json | head -1\n",
        timeout=15,
    )
    return (proc.stdout or "").strip()


def office_apply(node: dict) -> bool:
    reality = {
        "serverName": node["sni"],
        "fingerprint": node["fp"] or "firefox",
        "publicKey": node["pbk"],
        "shortId": node["sid"],
    }
    if node.get("spx"):
        reality["spiderX"] = node["spx"]
    outbound = {
        "outbounds": [
            {"tag": "direct", "protocol": "freedom"},
            {"tag": "block", "protocol": "blackhole"},
            {
                "tag": "vless-reality",
                "protocol": "vless",
                "settings": {
                    "vnext": [
                        {
                            "address": node["host"],
                            "port": int(node["port"]),
                            "users": [
                                {
                                    "id": node["uuid"],
                                    "encryption": "none",
                                    "flow": node.get("flow") or "xtls-rprx-vision",
                                }
                            ],
                        }
                    ]
                },
                "streamSettings": {
                    "network": "tcp",
                    "security": "reality",
                    "realitySettings": reality,
                },
            },
        ]
    }
    payload = json.dumps(outbound, ensure_ascii=False, indent=2)
    remote = f"""
set -e
CFG=/opt/etc/xray/configs
PROF=/opt/etc/xray/profiles
TS=$(date +%Y%m%dT%H%M%S)
cp -a "$CFG/04_outbounds.json" "$CFG/04_outbounds.json.bak-rotate-$TS"
cp -a "$PROF/04_outbounds.space.json" "$PROF/04_outbounds.space.json.bak-rotate-$TS"
cp -a "$CFG/05_routing.json" "$CFG/05_routing.json.bak-rotate-$TS"
cat > "$PROF/04_outbounds.space.json" << 'ENDJSON'
{payload}
ENDJSON
cp -a "$PROF/04_outbounds.space.json" "$CFG/04_outbounds.json"
cat > "$CFG/05_routing.json" << 'ENDROUTE'
{{
  "routing": {{
    "domainStrategy": "IPIfNonMatch",
    "rules": [
      {{
        "type": "field",
        "ip": [
          "10.0.0.0/8",
          "172.16.0.0/12",
          "192.168.0.0/16",
          "127.0.0.0/8",
          "89.127.199.6/32",
          "130.17.8.47/32",
          "{node['host']}/32"
        ],
        "outboundTag": "direct"
      }},
      {{
        "type": "field",
        "domain": [
          "domain:etizer.net",
          "full:cdn-ru10-fr3-in-multi.etizer.net",
          "full:dl.flathub.org"
        ],
        "outboundTag": "direct"
      }},
      {{
        "type": "field",
        "source": [
          "10.1.30.81/32"
        ],
        "outboundTag": "direct"
      }},
      {{
        "type": "field",
        "outboundTag": "vless-reality",
        "network": "tcp,udp"
      }}
    ]
  }}
}}
ENDROUTE
echo space > /opt/etc/xray/vpn-active
/opt/etc/init.d/S99vpn-tunnel stop 2>/dev/null || true
/opt/etc/init.d/S99xkeen restart
sleep 3
curl -sS --max-time 12 --proxy socks5h://127.0.0.1:10808 https://api.ipify.org || echo FAIL
"""
    proc = office_ssh(remote, timeout=50)
    out = ((proc.stdout or "") + "\n" + (proc.stderr or "")).strip()
    log(f"office apply {node['name']} rc={proc.returncode} out={out.splitlines()[-1] if out else ''}")
    ip = office_socks_ip()
    if ip:
        log(f"OK office -> {node['name']} {node['host']} exit={ip}")
        save_state("office", node, "ok")
        return True
    log(f"FAIL office {node['name']} — откат")
    office_ssh(
        """
set -e
CFG=/opt/etc/xray/configs
PROF=/opt/etc/xray/profiles
last=$(ls -1t "$CFG"/04_outbounds.json.bak-rotate-* | head -1)
cp -a "$last" "$CFG/04_outbounds.json"
lastp=$(ls -1t "$PROF"/04_outbounds.space.json.bak-rotate-* | head -1)
cp -a "$lastp" "$PROF/04_outbounds.space.json"
lastr=$(ls -1t "$CFG"/05_routing.json.bak-rotate-* | head -1)
cp -a "$lastr" "$CFG/05_routing.json"
/opt/etc/init.d/S99xkeen restart
""",
        timeout=40,
    )
    return False


def office_probe_node(node: dict) -> bool:
    """Проверка узла с офиса: TCP через curl к порту и локальный SOCKS после apply не делаем.
    Офисный xray один, поэтому probe = короткая проверка TCP curl.
    Реальный Reality проверяется уже при apply с откатом.
    """
    script = f"curl -sS -o /dev/null --max-time 4 --connect-timeout 3 https://{node['host']}:{node['port']}/ ; echo $?\n"
    proc = office_ssh(script, timeout=12)
    # curl к Reality часто завершается ошибкой TLS, но connect при этом успешен (код 35).
    # Код 7 = не соединился.
    text = (proc.stdout or "").strip().splitlines()
    code = text[-1] if text else "1"
    return code not in {"7", "28", ""}


@with_lock
def cmd_office(nightly: bool) -> int:
    mode = office_mode()
    if mode != "space":
        log(f"SKIP office: mode={mode}")
        return 0
    nodes = parse_nodes(fetch_subscription())
    current = office_current_host()
    alive = bool(office_socks_ip())
    known = {n["host"] for n in nodes}
    if not nightly and alive and current in known:
        log(f"OK office ensure {current} exit={office_socks_ip()}")
        return 0
    log(f"office {'nightly' if nightly else 'ensure'}: current={current or '?'} alive={alive}")
    candidates = [n for n in nodes if office_probe_node(n)]
    log(f"office tcp-ok: {len(candidates)}")
    if nightly and alive and current in {n['host'] for n in candidates}:
        ordered_hosts = [n["host"] for n in candidates]
        start = (ordered_hosts.index(current) + 1) % len(candidates)
        candidates = candidates[start:] + candidates[:start]
    elif current:
        candidates = sorted(candidates, key=lambda n: 0 if n["host"] != current else 1)
    for node in candidates:
        if nightly and node["host"] == current and len(candidates) > 1:
            continue
        if office_apply(node):
            return 0
    save_state("office", None, "office-failed")
    return 1


def cmd_status(role: str) -> int:
    path = STATE_DIR / "rotate-state.json"
    print(f"role={role}")
    print(f"mode_space={mode_is_space()}")
    if role in {"pi5", "pi3", "kali"}:
        print(f"host={current_host(role)}")
        print(f"socks={socks_ip() or 'FAIL'}")
    if path.exists():
        print(path.read_text(encoding="utf-8"))
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Ротация локаций VLESS SPACE")
    parser.add_argument(
        "command",
        choices=["probe", "nightly", "ensure", "office-nightly", "office-ensure", "status"],
    )
    args = parser.parse_args()
    if args.command == "office-nightly":
        return cmd_office(True)
    if args.command == "office-ensure":
        return cmd_office(False)
    role = detect_role()
    if args.command == "probe":
        return cmd_probe(role)
    if args.command == "nightly":
        return cmd_nightly(role)
    if args.command == "ensure":
        return cmd_ensure(role)
    return cmd_status(role)


if __name__ == "__main__":
    sys.exit(main())
