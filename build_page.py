# template.html + clips.json -> index.html
import json, sys, os
here = os.path.dirname(os.path.abspath(__file__))
FILES = {"H":"1B64yG9FmK7YpJ1op0L4Tm_z4zon3cPV7","U1":"19wDgnTjv-D-glSMDLcwvjfa1Wm3tQNbu",
         "U2":"1ee3FI-bEWjjYzJX7H8kTXwPmgi6bNhzF","U3":"1ZTVy-WKyAS_edpFWqTycHnjTdSEzh5Iz","U4":"1TNlQgv9qfDbFdHzxC6Bk4XWJVcAZS-WH"}
clips = json.load(open(os.path.join(here, "clips.json"), encoding="utf-8"))
for k, v in clips.items():
    if v[3].isdigit(): v[3] = f"듣고 가리켜요 {v[3]}번"
lines = ",\n".join(f"  {json.dumps(k)}:{json.dumps(v, ensure_ascii=False)}" for k, v in clips.items())
t = open(os.path.join(here, "template.html"), encoding="utf-8").read()
t = t.replace("__FILES__", json.dumps(FILES)).replace("__CLIPS__", "{\n" + lines + "\n}")
open(os.path.join(here, "index.html"), "w", encoding="utf-8", newline="\n").write(t)
print("ok", len(clips))
