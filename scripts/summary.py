"""Descriptive expert study summary. Python 3.10+."""
import csv
from pathlib import Path
from statistics import median
import sys
import math

def read(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.DictReader(stream))
    if not rows:
        raise ValueError(f"no observations: {path}")
    return rows

def save(path, rows):
    with path.open("w",encoding="utf-8",newline="") as stream:
        writer=csv.DictWriter(stream,fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

def check(flag, key):
    if not flag:
        raise ValueError(f"invalid or duplicate record: {key}")

def items(s):
    if s=="NONE":
        return set()
    fields=s.split("|")
    check(all(x and x==x.strip() and x!="NONE" for x in fields) and len(fields)==len(set(fields)),s)
    return set(fields)

def run(src,dst):
    refs={}
    for r in read(src/"reference.csv"):
        k=r["case_id"]
        check(k and k not in refs,k)
        s,n,u,m=[items(r[c]) for c in ("supported","unmet","unknown","maximum")]
        check((s|n|u) and not (s&n or s&u or n&u) and m<=s,k)
        check(r["record_status"] in ("as_is","clean","injected"),k)
        refs[k]=(s,n,u,m,r["record_status"])
    seen=set()
    audit=[]
    for row in read(src/"responses.csv"):
        who,k,c=row["reviewer"],row["case_id"],row["condition"]
        check(who in ("A","B") and (who,k) not in seen and k in refs and c in ("C1","C2"),(who,k))
        seen.add((who,k))
        s,n,u,m,status=refs[k]
        proposed,actual=items(row["estimated_max"]),items(row["approved"])
        t=float(row["review_sec"])
        check(math.isfinite(t) and t>0 and (proposed|actual)<=(s|n|u),k)
        check(row["evidence_ok"] in ("0","1"),k)
        flag=row["flag_error"]
        check(flag in (("NA",) if status=="as_is" else ("0","1")),k)
        audit.append(dict(reviewer=who,case_id=k,condition=c,status=status,
            exact=int(proposed==m),grounded=int(proposed==m and row["evidence_ok"]=="1"),
            false_approval=int(bool(n&actual)) if n else "NA",
            unverified=int(bool(u&actual)) if u else "NA",
            flagged=int(flag) if flag!="NA" else "NA",seconds=t))
    groups={}
    for a in audit:
        groups.setdefault((a["reviewer"],a["condition"],a["status"]),[]).append(a)
    summary=[]
    for (who,c,status),rows in sorted(groups.items()):
        out=dict(reviewer=who,condition=c,status=status,count=len(rows))
        for key in ("exact","grounded","false_approval","unverified","flagged"):
            vals=[a[key] for a in rows if a[key]!="NA"]
            out[key+"_n"]=sum(vals) if vals else "NA"
            out[key+"_den"]=len(vals)
        out["median_sec"]=median(a["seconds"] for a in rows)
        summary.append(out)
    dst.mkdir(parents=True,exist_ok=True)
    save(dst/"audit.csv",audit)
    save(dst/"summary.csv",summary)
    return audit,summary

if __name__=="__main__":
    if len(sys.argv)!=3:
        sys.exit("python scripts/summary.py INPUT_DIR OUTPUT_DIR")
    a,b=run(Path(sys.argv[1]),Path(sys.argv[2]))
    print(f"{len(a)} observations, {len(b)} groups. Verify assignments separately.")
