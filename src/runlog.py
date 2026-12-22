#!/usr/bin/env python3
"""Run one command and append a redacted JSON line to logs/steps.jsonl.
usage: runlog.py <step> <label> <timeout_s> -- <cmd...>   (env: RL_CWD, RL_ENVF=extra env json)"""
import json, os, re, subprocess, sys, time
step, label, tmo = sys.argv[1], sys.argv[2], int(sys.argv[3])
cmd = sys.argv[sys.argv.index("--") + 1:]
base = os.environ.get("RL_BASE", "/mnt/data/tmp/poidh-vercel-1626")
KEEP = ("PATH", "LANG", "LC_ALL", "TERM", "TMPDIR", "CLAUDECODE", "CLAUDE_CODE_ENTRYPOINT")
env = {k: v for k, v in os.environ.items() if k in KEEP}  # minimal env: no session tokens, no account ids
env.update({"HOME": base + "/home", "XDG_CONFIG_HOME": base + "/home/.config", "XDG_DATA_HOME": base + "/home/.local/share",
            "XDG_CACHE_HOME": base + "/home/.cache", "npm_config_cache": base + "/home/.npm", "NO_COLOR": "1"})
if os.environ.get("RL_ENVF"): env.update(json.loads(os.environ["RL_ENVF"]))
for k in filter(None, os.environ.get("RL_DROP", "").split(",")): env.pop(k, None)
SEC = [(re.compile(r"https?://[^\s\"']*claim[^\s\"']*", re.I), "<claim-url redacted>"),
       (re.compile(r"user_code=[A-Z0-9-]+"), "user_code=<code>"),
       (re.compile(r"(?i)(token|secret|password|authorization|bearer|api[_-]?key)(['\"\s:=]+)([A-Za-z0-9._\-]{16,})"), r"\1\2<redacted>"),
       (re.compile(r"\b(0x[0-9a-fA-F]{40})\b"), "<addr>"), (re.compile(r"\b[\w.+-]+@[\w-]+\.[\w.]+\b"), "<email>"),
       (re.compile(r"/home/[a-z0-9_]+"), "/home/<user>"), (re.compile(r"\b(ey[A-Za-z0-9_-]{20,}\.[A-Za-z0-9_-]{10,})\b"), "<jwt>")]
def red(s):
    for rx, rep in SEC: s = rx.sub(rep, s)
    return s
t0 = time.time(); ts = time.strftime("%Y-%m-%dT%H:%M:%S+07:00", time.localtime(t0))
try:
    p = subprocess.run(cmd, cwd=os.environ.get("RL_CWD", base + "/work"), env=env, capture_output=True, text=True, timeout=tmo)
    rc, out, err, to = p.returncode, p.stdout, p.stderr, False
except subprocess.TimeoutExpired as e:
    rc, out, err, to = 124, (e.stdout or b"").decode() if isinstance(e.stdout, bytes) else (e.stdout or ""), (e.stderr or b"").decode() if isinstance(e.stderr, bytes) else (e.stderr or ""), True
dt = round(time.time() - t0, 2)
rec = {"host": os.environ.get("RL_HOST", "nuc-starlink-id"), "step": step, "label": label, "ts": ts, "cmd": red(" ".join(cmd))[:400], "seconds": dt, "exit": rc, "timeout": to,
       "stdout_tail": red(out)[-1800:], "stderr_tail": red(err)[-1200:], "stdout_bytes": len(out)}
open(base + "/logs/steps.jsonl", "a").write(json.dumps(rec, ensure_ascii=False) + "\n")
print(f"[{step}] {label}: exit {rc}{' TIMEOUT' if to else ''} in {dt}s")
print(red(out)[-3000:] if os.environ.get("RL_SHOW", "1") == "1" else "")
if err.strip() and os.environ.get("RL_SHOW", "1") == "1": print("--stderr--\n" + red(err)[-1200:])
