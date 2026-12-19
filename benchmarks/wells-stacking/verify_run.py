"""Check comparable reproduced losses/costs against the recorded research results."""
import argparse,hashlib,json,math
from pathlib import Path
SCORE_FIELDS=("macro","by_domain")
ROW_KEY=("mode","seed","nominal")
MEASURE_KEYS=("eta","macro","by_domain","updates_2","updates_4","train_dense","train_reserve","grow_reserve","train_charged","score_charged","score_dense","scored_targets")
FIT_KEYS=MEASURE_KEYS+("charged_all_in","cal_charge",)
def read(p):return json.loads(Path(p).read_text())
def canonical_sha(x):
    s=json.dumps(x,sort_keys=True,separators=(",",":"),allow_nan=False)
    return hashlib.sha256(s.encode()).hexdigest()
def compare(measured,known,names,tol):
    for k in names:
        a,b=measured[k],known[k]
        if k=="by_domain":
            assert set(a)==set(b)
            assert all(abs(float(a[d])-float(b[d]))<=tol for d in a),(k,a,b)
        elif k=="macro":
            assert math.isfinite(a) and math.isfinite(b) and abs(a-b)<=tol,(k,a,b)
        else:
            assert a==b,(k,a,b)
def main():
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument("--manifest",default="manifest.json")
    a.add_argument("--result",default="results.json")
    a.add_argument("--calibration",default="calibration.json")
    a.add_argument("--reference",type=Path,default=Path(__file__).with_name("verified_results.json"))
    a.add_argument("--one",help="Check one model outcome produced by stack_run.py one.")
    a.add_argument("--atol",type=float,default=2e-6)
    o=a.parse_args(); assert 0<o.atol<=.001
    ref=read(o.reference);manifest=read(o.manifest)
    assert manifest["split_docs"]==ref["document_split"]
    assert canonical_sha(manifest["eval_windows"])==ref["evaluation_offset_sha256"]
    assert canonical_sha(manifest["volumes"])==ref["cleaned_volume_metadata_sha256"]
    lookup={tuple(x[y] for y in ROW_KEY):x for x in ref["final_fits"]}
    if o.one:
        record=read(o.one); index=tuple(record[k] for k in ROW_KEY)
        compare(record,lookup[index],FIT_KEYS,o.atol)
        print("One full training+score replay, 5 public volumes, evaluation offsets, and charged costs verified.")
        return
    result=read(o.result);cal=read(o.calibration)
    assert result["actual_study_ops"]==ref["study_totals"]["charged_operations_equivalent"]
    assert result["actual_study_dense"]==ref["study_totals"]["dense_matrix_flops"]
    rows={tuple(x[k] for k in ROW_KEY):x for x in result["rows"]}
    assert len(rows)==len(result["rows"]) and rows.keys()==lookup.keys()
    for i,x in rows.items():compare(x,lookup[i],FIT_KEYS,o.atol)
    t={(x["mode"],x["eta"]):x for x in ref["calibration_fits"]}
    assert len(cal["records"])==len(t)
    for x in cal["records"]:compare(x,t[(x["mode"],x["eta"])],MEASURE_KEYS,o.atol)
    assert result["summary"]["sensitivity_pass"]==ref["summary"]["sensitivity_pass"]
    assert result["summary"]["at_least_10pct_saving_pass"]==ref["summary"]["at_least_10pct_saving_pass"]
    print("Verified 64 final runs, 6 calibrations, 5 editions, held-out offsets, exact charged costs and both decisions.")
if __name__=="__main__":main()

