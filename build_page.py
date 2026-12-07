# template.html + clips.json -> index.html
import json, sys, os
here = os.path.dirname(os.path.abspath(__file__))
FILES = {"H":"1uwBRH6zwSRXs5ydQIdHqiyFLic0cAhz3","U1":"1RfwbafyCiPL6fuXpo6obUFAx5BAnJXkp",
         "U2":"1HiY5jTK0KpFWxYjhgNJ_IrnZdeWIOSuG","U3":"1kqBiDV7FE7rXLMDMfZcAEYYwhvTZt6Fv","U4":"1WeSZkqI37HZahKu7Q03FXI89RnKJklZJ"}
clips = json.load(open(os.path.join(here, "clips.json"), encoding="utf-8"))
for k, v in clips.items():
    if v[3].isdigit(): v[3] = f"듣고 가리켜요 {v[3]}번"
lines = ",\n".join(f"  {json.dumps(k)}:{json.dumps(v, ensure_ascii=False)}" for k, v in clips.items())
t = open(os.path.join(here, "template.html"), encoding="utf-8").read()
t = t.replace("__FILES__", json.dumps(FILES)).replace("__CLIPS__", "{\n" + lines + "\n}")
open(os.path.join(here, "index.html"), "w", encoding="utf-8", newline="\n").write(t)
print("ok", len(clips))
