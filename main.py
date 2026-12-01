#!/usr/bin/env python3
"""Local replicate and blank-correction summaries for microplate CSV exports."""
import argparse, csv, json, math, statistics, sys
from pathlib import Path

def analyze_rows(rows, blank_sample="blank"):
    parsed=[]; blanks=[]
    for line,row in enumerate(rows,2):
        sample=(row.get("sample") or "").strip()
        if not sample: raise ValueError(f"row {line}: sample is empty")
        try: value=float(row["value"])
        except (KeyError,TypeError,ValueError): raise ValueError(f"row {line}: value must be numeric")
        if not math.isfinite(value): raise ValueError(f"row {line}: value must be finite")
        if sample.casefold()==blank_sample.casefold(): blanks.append(value)
        else: parsed.append((sample,value))
    blank_mean=statistics.mean(blanks) if blanks else 0.0
    groups={}
    for sample,value in parsed: groups.setdefault(sample,[]).append(value-blank_mean)
    results=[]
    for sample,values in sorted(groups.items(),key=lambda x:x[0].casefold()):
        mean=statistics.mean(values)
        sd=statistics.stdev(values) if len(values)>1 else 0.0
        cv=abs(sd/mean*100) if mean else None
        results.append({"sample":sample,"n":len(values),"mean":mean,"stdev":sd,"cv_percent":cv})
    return {"blank_n":len(blanks),"blank_mean":blank_mean,"samples":results}

def self_test():
    rows=[{"sample":"blank","value":"0.1"},{"sample":"A","value":"1.1"},{"sample":"A","value":"1.3"}]
    result=analyze_rows(rows)
    assert result["samples"][0]["n"]==2
    assert abs(result["samples"][0]["mean"]-1.1)<1e-9
    print("PlateCalc self-test: OK")

def main():
    ap=argparse.ArgumentParser(description="Summarize microplate replicate values.")
    ap.add_argument("file",nargs="?",type=Path); ap.add_argument("--blank-sample",default="blank")
    ap.add_argument("--csv-out",type=Path); ap.add_argument("--self-test",action="store_true")
    a=ap.parse_args()
    if a.self_test: self_test(); return 0
    if not a.file: ap.error("CSV file is required")
    try:
        with a.file.open(newline="",encoding="utf-8-sig") as f:
            reader=csv.DictReader(f)
            if not reader.fieldnames or not {"sample","value"}.issubset(reader.fieldnames): raise ValueError("CSV needs sample and value columns")
            result=analyze_rows(reader,a.blank_sample)
    except (OSError,UnicodeError,ValueError,csv.Error) as exc: print(exc,file=sys.stderr); return 2
    print(json.dumps(result,indent=2))
    if a.csv_out:
        with a.csv_out.open("w",newline="",encoding="utf-8") as f:
            writer=csv.DictWriter(f,fieldnames=["sample","n","mean","stdev","cv_percent"]); writer.writeheader(); writer.writerows(result["samples"])
    return 0
if __name__=="__main__": raise SystemExit(main())
