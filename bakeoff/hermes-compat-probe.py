#!/usr/bin/env python3
"""Hermes Desktop compatibility probe for one llama-swap lane (rig-win-16).

Hermes sends every turn with reasoning_effort "xhigh" (agent.reasoning_effort, kept on purpose),
streams, and offers tools. Some chat templates raise on effort values they do not know (Qwen4's
stock one 500'd on "none"/"medium" in rig-win-07), so a lane is only added to Hermes after:
  1. a streamed turn with reasoning_effort xhigh and one tool offered -> a well-formed tool call
  2. the tool result sent back -> a final text answer that uses it
  3. optional (--image): a picture turn, for lanes Hermes will mark supports_vision
Usage: hermes-compat-probe.py --lane q4-basalt [--image path.png]   (env BAKEOFF_KEY)
"""
import argparse, base64, json, os, sys, time, urllib.request

BASE = os.environ.get("BAKEOFF_BASE", "http://192.168.10.12:9292")
KEY = os.environ.get("BAKEOFF_KEY", "none")
TOOLS = [{"type": "function", "function": {
    "name": "get_weather", "description": "Current weather for a city.",
    "parameters": {"type": "object", "properties": {"city": {"type": "string"}}, "required": ["city"]}}}]


def stream(body):
    req = urllib.request.Request(BASE + "/v1/chat/completions", method="POST",
                                 data=json.dumps({**body, "stream": True}).encode(),
                                 headers={"Content-Type": "application/json", "Authorization": f"Bearer {KEY}"})
    text, reasoning, calls = [], [], {}
    with urllib.request.urlopen(req, timeout=1800) as r:
        for raw in r:
            line = raw.decode("utf-8", "ignore").strip()
            if not line.startswith("data:") or line == "data: [DONE]": continue
            try: ev = json.loads(line[5:])
            except ValueError: continue
            for ch in ev.get("choices") or []:
                d = ch.get("delta") or {}
                text.append(d.get("content") or ""); reasoning.append(d.get("reasoning_content") or "")
                for tc in d.get("tool_calls") or []:
                    c = calls.setdefault(tc.get("index", 0), {"id": "", "name": "", "args": ""})
                    c["id"] = tc.get("id") or c["id"]
                    fn = tc.get("function") or {}
                    c["name"] += fn.get("name") or ""; c["args"] += fn.get("arguments") or ""
    return "".join(text), "".join(reasoning), list(calls.values())


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--lane", required=True); ap.add_argument("--image")
    a = ap.parse_args(); ok = True
    msgs = [{"role": "user", "content": "What's the weather in Rochester, NY right now? Use the tool."}]
    t0 = time.time()
    text, reasoning, calls = stream({"model": a.lane, "messages": msgs, "tools": TOOLS,
                                     "reasoning_effort": "xhigh", "max_tokens": 4096})
    call = next((c for c in calls if c["name"] == "get_weather"), None)
    try: args = json.loads(call["args"]) if call else None
    except ValueError: args = None
    good = bool(args and "rochester" in str(args.get("city", "")).lower())
    print(f"[{a.lane}] 1 tool call xhigh: {'ok' if good else 'FAIL'} {call} ({time.time()-t0:.0f}s, reasoning {len(reasoning)} chars)")
    ok &= good
    if good:
        msgs += [{"role": "assistant", "content": text or None,
                  "tool_calls": [{"id": call["id"] or "call_0", "type": "function",
                                  "function": {"name": "get_weather", "arguments": call["args"]}}]},
                 {"role": "tool", "tool_call_id": call["id"] or "call_0",
                  "content": json.dumps({"city": "Rochester", "temp_f": 23, "sky": "light snow"})}]
        text2, _, _ = stream({"model": a.lane, "messages": msgs, "tools": TOOLS,
                              "reasoning_effort": "xhigh", "max_tokens": 4096})
        good2 = "23" in text2 and "snow" in text2.lower()
        print(f"[{a.lane}] 2 uses tool result: {'ok' if good2 else 'FAIL'} {text2.strip()[:160]!r}")
        ok &= good2
    if a.image:
        b64 = base64.b64encode(open(a.image, "rb").read()).decode()
        text3, _, _ = stream({"model": a.lane, "reasoning_effort": "xhigh", "max_tokens": 4096, "messages": [
            {"role": "user", "content": [{"type": "text", "text": "Read the text in this image exactly."},
                                         {"type": "image_url", "image_url": {"url": f"data:image/png;base64,{b64}"}}]}]})
        print(f"[{a.lane}] 3 vision: {text3.strip()[:200]!r}")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
