#!/usr/bin/env python3
"""Sanity-check generated Task 5 outputs."""
import csv, json, sys
from pathlib import Path
root=Path(__file__).resolve().parent
checks=[]
def ok(name, condition, detail=""):
    checks.append((name,bool(condition),detail))
for f in ["mfa_policy.py","test_mfa_policy.py","sign_in_policy.md","sign_ins.csv","people.csv","exceptions.csv","travel.csv","second_step_options.csv","out/replay_results.csv","out/wrongly_blocked.csv","out/summary.json","out/threshold_comparison.json","staff_guide.pdf","decision_paper.pdf","presentation.pptx","cost_summary.md","second_step_plan.csv"]:
    ok(f"exists: {f}",(root/f).is_file())
if (root/"out/summary.json").exists():
    s=json.loads((root/"out/summary.json").read_text())
    ok("replay event count",s["total_sign_ins"]==10362,str(s["total_sign_ins"]))
    ok("baseline decision totals",s["decisions"]=={"allow":3351,"ask":5617,"block":1394},str(s["decisions"]))
    ok("595 historical successful sessions flagged",s["wrongly_blocked_successes"]==595,str(s["wrongly_blocked_successes"]))
if (root/"out/replay_results.csv").exists():
    with open(root/"out/replay_results.csv",newline="",encoding="utf-8") as f: n=sum(1 for _ in csv.DictReader(f))
    ok("replay CSV rows",n==10362,str(n))
failed=[x for x in checks if not x[1]]
for name,passed,detail in checks: print(("PASS" if passed else "FAIL")+"  "+name+(f" ({detail})" if detail else ""))
print(f"\n{len(checks)-len(failed)}/{len(checks)} checks passed")
sys.exit(1 if failed else 0)
