#!/usr/bin/env python3
"""Offline MFA sign-in policy replay and RFC 6238 TOTP lab."""
from __future__ import annotations
import argparse, csv, hashlib, hmac, struct, time
from collections import Counter, defaultdict, deque
from datetime import datetime, timedelta, date
from pathlib import Path

SERVICE_ADDRESSES = {"svc-backup":"203.0.113.10","svc-sms":"203.0.113.11","svc-scanner":"203.0.113.12"}
HIGH_APPS = {"Finance System","Admin Portal","VPN"}

def parse_bool(v):
    return str(v).strip().lower() in {"yes","true","1"}

def decide(event, failed_history, travel, exceptions, failed_threshold=10):
    """Return (allow|ask|block, rule_id, explanation). Rule order follows source policy."""
    account=event["account"]; day=event["time"].date()
    if account == "emergency-admin":
        return "allow","R1","Emergency account: allow and alert every use"
    if account.startswith("svc-"):
        expected=SERVICE_ADDRESSES.get(account)
        address_ok=(event["address"] == expected)
        modern=event["protocol"] == "modern"
        exc=exceptions.get(account)
        exception_ok=bool(exc and exc["what"].startswith("old mail") and day <= date.fromisoformat(exc["ends"]) and event["protocol"]=="old")
        if address_ok and (modern or exception_ok):
            return "allow","R2","Service account from approved address and permitted protocol"
        return "block","R2","Service account address or protocol is not permitted"
    exc=exceptions.get(account)
    exception_ok=bool(exc and day <= date.fromisoformat(exc["ends"]) and event["protocol"]=="old")
    if event["protocol"]=="old" and not exception_ok:
        return "block","R3","Legacy mail protocol has no active written exception"
    if event["country"]!="India":
        allowed=any(t["account"]==account and t["country"]==event["country"] and date.fromisoformat(t["from"])<=day<=date.fromisoformat(t["until"]) for t in travel)
        if not allowed:
            return "block","R4","Sign-in outside India without matching approved travel"
    cutoff=event["time"]-timedelta(minutes=10)
    recent=sum(1 for t in failed_history[account] if cutoff <= t < event["time"])
    if recent>=failed_threshold and not parse_bool(event["managed_device"]):
        return "block","R5",f"{recent} failed attempts in prior 10 minutes on unmanaged device"
    managed=parse_bool(event["managed_device"]); method=event["method"]; app=event["app"]
    if app in HIGH_APPS:
        if method in {"password+app","passkey"}:
            if managed: return "allow","R6","High-impact app with strong factor on managed device"
            return "ask","R6","High-impact app with strong factor on unmanaged device"
        return "block","R6","High-impact app requires passkey or password plus app"
    if method in {"passkey","password+app"}:
        return "allow","R7","Normal app with strong factor"
    if method=="password+sms":
        return ("allow","R7","SMS factor on managed device") if managed else ("ask","R7","SMS factor on unmanaged device")
    if method=="password":
        return "ask","R7","Password-only sign-in requires a second step"
    return "block","R7","Unrecognised authentication method"

def read_csv(path):
    with open(path,newline="",encoding="utf-8-sig") as f: return list(csv.DictReader(f))

def replay(data_dir, out_dir, failed_threshold=10):
    data_dir=Path(data_dir); out_dir=Path(out_dir); out_dir.mkdir(parents=True,exist_ok=True)
    events=read_csv(data_dir/"sign_ins.csv")
    people={p["account"]:p for p in read_csv(data_dir/"people.csv")}
    travel=read_csv(data_dir/"travel.csv")
    exceptions={e["account"]:e for e in read_csv(data_dir/"exceptions.csv")}
    events.sort(key=lambda e: datetime.fromisoformat(e["time"]))
    failed=defaultdict(deque); rows=[]; wrong=[]
    for e in events:
        e=dict(e); e["time"]=datetime.fromisoformat(e["time"])
        # Expire old failures before evaluating the current event.
        q=failed[e["account"]]
        while q and q[0] < e["time"]-timedelta(minutes=10): q.popleft()
        decision,rule,reason=decide(e,failed,travel,exceptions,failed_threshold)
        p=people.get(e["account"],{})
        row={**{k:v.isoformat(sep=" ") if isinstance(v,datetime) else v for k,v in e.items()},
             "decision":decision,"rule":rule,"reason":reason,
             "department":p.get("department","Unknown")}
        rows.append(row)
        if decision=="block" and e["result"]=="success": wrong.append(row)
        # A failed attempt counts for subsequent events, not its own decision.
        if e["result"]=="failed": q.append(e["time"])
    fields=list(rows[0])
    for filename,records in [("replay_results.csv",rows),("wrongly_blocked.csv",wrong)]:
        with open(out_dir/filename,"w",newline="",encoding="utf-8") as f:
            w=csv.DictWriter(f,fieldnames=fields); w.writeheader(); w.writerows(records)
    counts=Counter(r["decision"] for r in rows); rules=Counter(r["rule"] for r in rows)
    depts=defaultdict(Counter)
    for r in rows: depts[r["department"]][r["decision"]]+=1
    summary={"total_sign_ins":len(rows),"decisions":dict(counts),"by_rule":dict(rules),
             "wrongly_blocked_successes":len(wrong),
             "departments":{k:dict(v) for k,v in sorted(depts.items())}}
    import json
    (out_dir/"summary.json").write_text(json.dumps(summary,indent=2),encoding="utf-8")
    return rows,wrong,summary

def hotp(secret, counter, digits=6, digest=hashlib.sha1):
    key=secret.encode() if isinstance(secret,str) else secret
    mac=hmac.new(key,struct.pack(">Q",counter),digest).digest()
    offset=mac[-1]&0x0f
    binary=struct.unpack(">I",mac[offset:offset+4])[0]&0x7fffffff
    return str(binary%(10**digits)).zfill(digits)

def totp(secret, timestamp, step=30, digits=6, digest=hashlib.sha1):
    return hotp(secret,int(timestamp//step),digits,digest)

class TOTPVerifier:
    """Demo verifier: accepts +/- window steps, prevents replay, rate-limits failures."""
    def __init__(self,secret,step=30,digits=6,window=1,max_attempts=5,lock_seconds=300):
        self.secret=secret; self.step=step; self.digits=digits; self.window=window
        self.max_attempts=max_attempts; self.lock_seconds=lock_seconds
        self.used=set(); self.failures=0; self.locked_until=0
    def verify(self,code,now):
        if now < self.locked_until: return False,"locked"
        current=int(now//self.step)
        for counter in range(current-self.window,current+self.window+1):
            if counter < 0: continue
            if hmac.compare_digest(hotp(self.secret,counter,self.digits),str(code)):
                if counter in self.used: return False,"replayed"
                self.used.add(counter); self.failures=0
                return True,"accepted"
        self.failures+=1
        if self.failures>=self.max_attempts:
            self.locked_until=now+self.lock_seconds
            return False,"locked"
        return False,"invalid"

def main():
    ap=argparse.ArgumentParser(description="Offline MFA policy replay")
    ap.add_argument("--data",default=".",help="directory containing source CSV files")
    ap.add_argument("--out",default="out",help="output directory")
    ap.add_argument("--failed-threshold",type=int,default=10,help="unmanaged failed-attempt threshold (default 10)")
    a=ap.parse_args()
    rows,wrong,s=replay(a.data,a.out,a.failed_threshold)
    print(f"Replayed {s['total_sign_ins']} sign-ins")
    print("Decisions: "+", ".join(f"{k}={v}" for k,v in sorted(s["decisions"].items())))
    print(f"Successful sign-ins that policy would block: {len(wrong)}")
    print(f"Outputs written to {a.out}/")
if __name__=="__main__": main()
