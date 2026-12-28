"""Portable deterministic fixture demo. No LLM or external requests."""
import json, subprocess
from pathlib import Path
import policy as p
HERE=Path(__file__).resolve().parent
def observe(url):
    p.check_url("fixture",url)
    r=subprocess.run(["node",str(HERE/"observe.mjs"),"fixture",url],capture_output=True,encoding="utf-8",check=True,timeout=18)
    return p.validate_snapshot("fixture",url,json.loads(r.stdout))
root="https://fixture.webkompas.invalid/"
s=observe(root)
url=p.decide("fixture","navigate",s,{"action":"follow","ids":["L1"]})
assert url==root+"jobs/invoice/"
s=observe(url)
e=p.decide("fixture","extract",s,{"action":"extract","ids":["T2","T3"]})
assert "£75" in e[0]["text"] and "one CSV" in e[1]["text"]
print(json.dumps({"status":"PASS","evidence":e,"external_requests":0},ensure_ascii=True,indent=2))
