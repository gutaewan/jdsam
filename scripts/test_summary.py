from pathlib import Path
from tempfile import TemporaryDirectory
from summary import run, read, save

root=Path(__file__).resolve().parents[1]
with TemporaryDirectory() as d:
    tmp=Path(d)
    a,b=run(root/"examples",tmp)
    assert len(a)==8 and len(b)==8
    assert a[0]["exact"]==1 and a[0]["grounded"]==0
    assert a[1]["false_approval"]==1 and a[1]["unverified"]=="NA"
    assert a[2]["unverified"]==1 and a[2]["false_approval"]=="NA"
    assert a[3]["exact"]==1 and a[3]["grounded"]==1
    assert a[4]["flagged"]==1 and a[6]["flagged"]==0
    save(tmp/"reference.csv",read(root/"examples/reference.csv"))
    raw=read(root/"examples/responses.csv")
    for bad in [raw+raw[:1],[dict(raw[0],review_sec="nan")],[dict(raw[0],approved="BAD")]]:
        save(tmp/"responses.csv",bad)
        try:
            run(tmp,tmp)
        except ValueError:
            continue
        raise AssertionError("Invalid input accepted")
plan=read(root/"materials/allocation.csv")
assert len(plan)==32
for x in "AB":
    for c in ("C1","C2"):
        rows=[r for r in plan if r["reviewer"]==x and r["condition"]==c]
        assert [sum(r["record_status"]==s for r in rows) for s in ("as_is","clean","injected")]==[6,1,1]
for k in set(r["case_id"] for r in plan):
    pair=[r for r in plan if r["case_id"]==k]
    assert len(pair)==2 and pair[0]["condition"]!=pair[1]["condition"] and pair[0]["reviewer"]!=pair[1]["reviewer"]
print("PASS: scoring, input validation and allocation")
