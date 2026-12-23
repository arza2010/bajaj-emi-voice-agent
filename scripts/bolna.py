#!/usr/bin/env python3
"""bolna.py list | pull <id> | push <id> [file] | executions <id> | execution <exec_id>
Reads BOLNA_API_KEY and MESA_CLASS_KEY from .env. Keys are replaced by placeholders in anything saved or printed."""
import json, os, sys, urllib.request, urllib.error
BASE = "https://api.bolna.ai"
NAMES = ("BOLNA_API_KEY", "MESA_CLASS_KEY")

def env():
    vals = {n: os.environ.get(n, "") for n in NAMES}
    if os.path.exists(".env"):
        for line in open(".env"):
            k, _, v = line.strip().partition("=")
            if k in vals: vals[k] = v.strip().strip('"\'')
    if vals["MESA_CLASS_KEY"].startswith("Bearer "):
        vals["MESA_CLASS_KEY"] = vals["MESA_CLASS_KEY"][7:]
    return vals

def mask(text, v):
    for n, s in v.items():
        if s: text = text.replace(s, "<%s>" % n)
    return text

def call(v, method, path, body=None):
    req = urllib.request.Request(BASE + path, data=body, method=method, headers={
        "Authorization": "Bearer " + v["BOLNA_API_KEY"], "Content-Type": "application/json",
        "User-Agent": "curl/8"})
    try:
        return urllib.request.urlopen(req, timeout=30).read().decode()
    except urllib.error.HTTPError as e:
        sys.exit("HTTP %s: %s" % (e.code, mask(e.read().decode(), v)))

def main(a):
    v = env()
    if not v["BOLNA_API_KEY"]: sys.exit("Put BOLNA_API_KEY in .env")
    cmd = a[0] if a else ""
    if cmd == "list": print(mask(call(v, "GET", "/v2/agent/all"), v))
    elif cmd == "pull":
        out = mask(json.dumps(json.loads(call(v, "GET", "/v2/agent/" + a[1])), indent=2, ensure_ascii=False), v)
        open("agent.json", "w").write(out); print("saved agent.json")
    elif cmd == "push":
        text = open(a[2] if len(a) > 2 else "agent.json").read()
        for n, s in v.items():
            if "<%s>" % n in text:
                if not s: sys.exit(n + " missing from .env")
                text = text.replace("<%s>" % n, s)
        d = json.loads(text)
        body = {k: d[k] for k in ("agent_config", "agent_prompts") if k in d}
        if len(body) != 2:
            sys.exit("File needs top-level agent_config and agent_prompts. A pulled agent has a different shape: "
                     "reshape it to match the Update Agent reference before pushing.")
        print(mask(call(v, "PUT", "/v2/agent/" + a[1], json.dumps(body).encode()), v))
    elif cmd == "executions": print(mask(call(v, "GET", "/v2/agent/%s/executions" % a[1]), v))
    elif cmd == "execution": print(mask(call(v, "GET", "/executions/" + a[1]), v))
    else: sys.exit(__doc__)

main(sys.argv[1:])
