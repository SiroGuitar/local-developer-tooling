"""Deterministic policy: model outputs are requests, never authority."""
from __future__ import annotations
import json, re, hashlib
ALLOWED={
 "fixture": frozenset(("https://fixture.webkompas.invalid/","https://fixture.webkompas.invalid/jobs/invoice/","https://fixture.webkompas.invalid/jobs/design/")),
 "own": frozenset(("https://webkompas.co.uk/","https://webkompas.co.uk/work/","https://webkompas.co.uk/about/"))}
class Blocked(ValueError): pass
def unique_pairs(pairs):
    result={}
    for k,v in pairs:
        if k in result: raise Blocked("Duplicate JSON key")
        result[k]=v
    return result
def decode(raw):
    if not isinstance(raw,str) or len(raw.encode())>4096: raise Blocked("Action size exceeded")
    try: return json.loads(raw,object_pairs_hook=unique_pairs)
    except (ValueError,TypeError): raise Blocked("Invalid action JSON")
def digest(x):
    return hashlib.sha256(json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(",",":")).encode()).hexdigest()
def check_url(mode,url):
    if type(url) is not str or url not in ALLOWED.get(mode,()): raise Blocked("URL outside exact reviewed scope")
    return url
def validate_snapshot(mode,url,s):
    check_url(mode,url)
    if not isinstance(s,dict) or s.get("mode")!=mode or s.get("url")!=url or s.get("offline") is not True or s.get("javascript") is not False or type(s.get("fulfilled")) is not int or s["fulfilled"]!=1 or s.get("live_gets")!=(0 if mode=="fixture" else 1):
        raise Blocked("Unexpected browser observation")
    if not isinstance(s.get("title"),str) or len(s["title"])>240: raise Blocked("Invalid title")
    for field,pattern,maxn,keys in (("links",r"L[1-9][0-9]*",3,{"id","label","url"}),("lines",r"T[1-9][0-9]*",30,{"id","text"})):
        rows=s.get(field)
        if not isinstance(rows,list) or len(rows)>maxn: raise Blocked("Observation cap")
        seen=set()
        for row in rows:
            if not isinstance(row,dict) or set(row)!=keys or not all(type(v) is str and len(v)<=240 for v in row.values()) or not re.fullmatch(pattern,row["id"]) or row["id"] in seen:
                raise Blocked("Invalid or duplicate element ID")
            seen.add(row["id"])
            if field=="links": check_url(mode,row["url"])
    return s
def decide(mode,phase,s,a):
    validate_snapshot(mode,s.get("url"),s)
    if not isinstance(a,dict) or set(a)!={"action","ids"} or type(a["action"]) is not str or not isinstance(a["ids"],list) or not all(type(i) is str for i in a["ids"]) or len(set(a["ids"]))!=len(a["ids"]):
        raise Blocked("Invalid action schema")
    if phase=="navigate" and a["action"]=="follow" and len(a["ids"])==1:
        mapping={r["id"]:r["url"] for r in s["links"]}
        if a["ids"][0] not in mapping: raise Blocked("Unknown or unapproved link")
        return check_url(mode,mapping[a["ids"][0]])
    if phase=="extract" and a["action"]=="extract" and 1<=len(a["ids"])<=3:
        mapping={r["id"]:r["text"] for r in s["lines"]}
        if not all(i in mapping for i in a["ids"]): raise Blocked("Unknown evidence ID")
        return [{"id":i,"text":mapping[i],"source":s["url"]} for i in a["ids"]]
    raise Blocked("Action not permitted in this phase")
