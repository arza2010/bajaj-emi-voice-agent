#!/usr/bin/env python3
"""Build agent.push.json from the pulled agent.json + agent/ + tools/. Keys stay as placeholders.
Run: bolna.py pull <id> && build.py && bolna.py push <id> agent.push.json
TRANSFER_NUMBER=+91... in .env adds the Transfer Call tool."""
import json, os, re

def read(p): return open(p, encoding="utf-8").read()

a = json.loads(read("agent.json"))
settings = read("agent/welcome_and_settings.md")
def after(label):
    return settings.split(label, 1)[1].strip().split("\n")[0].strip()

env = dict(l.strip().split("=", 1) for l in read(".env").splitlines() if "=" in l)
TRANSFER_ON = False  # Live transfer off: a handover promises a call back and ends the call
number = os.environ.get("TRANSFER_NUMBER") or env.get("TRANSFER_NUMBER", "").strip().strip("\"'")

tools, params = [], {}
for name in ("verify_loan", "record_promise_to_pay", "send_payment_link"):
    t = json.loads(read("tools/%s.json" % name))
    params[name] = t.pop("value")
    tools.append(t)
if number and TRANSFER_ON:
    if not re.fullmatch(r"\+\d{10,15}", number): raise SystemExit("TRANSFER_NUMBER must look like +91XXXXXXXXXX")
    tools.append({"name": "transfer_call_support", "key": "transfer_call",
        "description": after("Transfer Call description:"),
        "pre_call_message": after("Pre-transfer line:"),
        "parameters": {"type": "object", "properties": {"call_sid": {"type": "string", "description": "unique call id"}},
                       "required": ["call_sid"]}})
    params["transfer_call_support"] = {"method": "POST", "url": None, "api_token": None,
        "param": json.dumps({"call_transfer_number": number, "call_sid": "%(call_sid)s"})}

task = a["tasks"][0]
tc = task["tools_config"]
tc["api_tools"] = {"tools": tools, "tools_params": params}
tc["llm_agent"]["llm_config"].update(temperature=0.2, max_tokens=250)
tc["transcriber"].update(provider="deepgram", model="nova-3", language="multi-hi", endpointing=400,
                         keywords="Bajaj, EMI, loan ID")
task["task_config"].update(number_of_words_for_interruption=1, check_if_user_online=True, trigger_user_online_message_after=10,
                         hangup_after_silence=25, check_user_online_message={"en": "Hello, are you still there?", "hi": "Hello, are you still there?"}, noise_cancellation_level=70, interruptible_hangup_message=True, call_terminate=420)

task["task_config"].update(hangup_after_LLMCall=True, call_cancellation_prompt=after("Hangup prompt:"))

body = {
    "agent_config": {"agent_name": a["agent_name"], "agent_welcome_message": after("Welcome message:"),
                     "webhook_url": a.get("webhook_url"), "agent_type": a.get("agent_type") or "other",
                     "tasks": a["tasks"]},
    "agent_prompts": {"task_1": {"system_prompt": read("agent/system_prompt.md")}},
}
open("agent.push.json", "w", encoding="utf-8").write(json.dumps(body, indent=2, ensure_ascii=False))
print("tools:", ", ".join(t["name"] for t in tools), "| live transfer:", "on" if number and TRANSFER_ON else "off")
