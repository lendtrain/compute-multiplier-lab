"""Frozen low-budget positive-control calibration for depth stacking."""
import argparse,hashlib,json,math,os,platform,sys,time
from pathlib import Path
import numpy as np
from scipy.stats import t
import corpus as C, stack_model as M
R=Path(__file__).resolve().parent
ARMS=("dense_tune","dense_fixed","stack_tune","stack_fixed")
BUDGETS=(888,1000)
SEEDS=(532301,532307,532309,532313,532327,532331,532333,532349)
DEV=532409
LRS=(.0045,.007,.009)
CAL=96
PAIR=(("dense_tune","stack_tune"),("dense_fixed","stack_fixed"))
EDGE=0.005
CHARGE=M.unit(4)
def sha(k):return hashlib.sha256(Path(k).read_bytes()).hexdigest()
def put(p,val):
    tmp=Path(str(p)+".tmp")
    tmp.write_text(json.dumps(val,indent=2,sort_keys=True,allow_nan=False,default=lambda n:n.item())+"\n");tmp.replace(p)
def rates(eta,f):
    assert 0<f<=1.00000001
    return eta*min(1.,20.*f)*(.1+.9*.5*(1.+math.cos(math.pi*f)))
def fit(mode,seed,eta,budget,tr):
    p0=time.perf_counter();c0=time.process_time()
    growing=mode.startswith("stack")
    start=M.Opt(seed,2 if growing else 4);rg=np.random.default_rng(seed+383129)
    n2=(budget+10*M.unit(2)-1)//(10*M.unit(2)) if growing else 0
    bsmall=n2*M.unit(2); grow_charge=M.RESET_AND_COPY if growing else 0
    bwide=budget-bsmall-grow_charge; assert bwide>=M.unit(4)
    n4=bwide//M.unit(4);max_clip=1.
    for j in range(n2):
        er=rates(eta*math.sqrt(2),(j+1)/n2)
        _,cl=start.train(C.sample(tr,rg),er);max_clip=max(max_clip,cl)
    if growing:
        assert start.age==n2 and start.training_step==n2
        w0=time.perf_counter();start.grow();transition=time.perf_counter()-w0
        assert start.age==0 and start.depth==4 and start.training_step==n2
    else:transition=0.
    for j in range(n4):
        f=(j+1)*M.unit(4)/bwide
        rate=rates(eta,f)
        if j==0:first_wide_lr=rate
        _,cl=start.train(C.sample(tr,rg),rate);max_clip=max(max_clip,cl)
    train_matrix=n2*M.train_dense(2)+n4*M.train_dense(4)
    train_other=n2*M.train_reserve(2)+n4*M.train_reserve(4)
    spent=train_matrix+train_other+grow_charge
    assert budget>=spent>budget-M.unit(4) and start.training_step==n2+n4 and start.depth==4
    return start.p,{"train_dense":train_matrix,"train_reserve":train_other,"grow_reserve":grow_charge,"train_charged":spent,"available_fit_budget":budget,
        "train_waste":budget-spent,"updates_2":n2,"updates_4":n4,
        "actual_train_bytes":(n2+n4)*C.B*C.S,"postgrow_first_lr":first_wide_lr,"max_clip_coefficient":max_clip,"transition_wall":transition,
        "fit_wall":time.perf_counter()-p0,"fit_cpu":time.process_time()-c0}
def score_cost(parts):
    n=sum(len(v) for v in parts.values())*C.S
    return int(n*M.fwd_charge(4)),n
def score(p,parts):
    w=time.perf_counter();c=time.process_time();ds=0;ans={}
    for d,bs in parts.items():
        assert len(bs)%24==0
        ans[d]=float(np.mean([M.forward(p,bs[z:z+24]) for z in range(0,len(bs),24)]))
    cost,points=score_cost(parts)
    return {"macro":float(np.mean(list(ans.values()))),"by_domain":ans,"score_charged":cost,"score_dense":points*M.dense_per_target(4),"scored_targets":points,
            "score_wall":time.perf_counter()-w,"score_cpu":time.process_time()-c}
def cal(tr,parts):
    chosen={};records=[]
    for mode in ARMS:
        if mode.endswith("_fixed"):
            chosen[mode]={"eta":.007,"charge":0,"wall":0.,"cpu":0.};continue
        here=[]
        for eta in LRS:
            p,a=fit(mode,DEV,eta,CAL*CHARGE,tr)
            here.append(dict(mode=mode,seed=DEV,eta=eta,**a,**score(p,parts)))
        i=min(here,key=lambda r:(r["macro"],r["eta"]))
        chosen[mode]={"eta":i["eta"],"charge":sum(x["train_charged"]+x["score_charged"] for x in here),
                      "wall":sum(x["fit_wall"]+x["score_wall"] for x in here),"cpu":sum(x["fit_cpu"]+x["score_cpu"] for x in here)}
        records+=here
    return {"records":records,"chosen":chosen}
def one(mode,seed,n,tr,parts,ca):
    choice=ca["chosen"][mode];prescore,_=score_cost(parts)
    w,r=fit(mode,seed,choice["eta"],n*CHARGE-choice["charge"]-prescore,tr)
    s=score(w,parts);assert s["score_charged"]==prescore
    return dict(mode=mode,seed=seed,nominal=n,eta=choice["eta"],cal_charge=choice["charge"],charged_all_in=choice["charge"]+r["train_charged"]+s["score_charged"],
                wall_all_in=choice["wall"]+r["fit_wall"]+s["score_wall"],cpu_all_in=choice["cpu"]+r["fit_cpu"]+s["score_cpu"],**r,**s)
def pair(control,candidate):
    assert tuple(a["seed"] for a in control)==tuple(a["seed"] for a in candidate)==SEEDS
    x=np.array([a["macro"]-b["macro"] for a,b in zip(control,candidate)])
    n=len(x);mu=float(np.mean(x));u=t.isf(.05/(2*4),n-1)*np.std(x,ddof=1)/n**.5
    return dict(delta=mu,sim95=[float(mu-u),float(mu+u)],stack_wins=int(np.count_nonzero(x>0)),
                domains={d:float(np.mean([a["by_domain"][d]-b["by_domain"][d] for a,b in zip(control,candidate)])) for d in C.DOM})
def summary(rows):
    by={k:{m:sorted([r for r in rows if r["mode"]==m and r["nominal"]==k],key=lambda x:x["seed"]) for m in ARMS} for k in BUDGETS}
    assert all(len(r)==len(SEEDS) for b in by.values() for r in b.values())
    tab={b:{m:{"mean_nats":float(np.mean([x["macro"] for x in z])),
        "domains":{d:float(np.mean([x["by_domain"][d] for x in z])) for d in C.DOM},"all_in_charge":max(x["charged_all_in"] for x in z),
        "all_in_median_s":float(np.median([x["wall_all_in"] for x in z])),"updates":[z[0]["updates_2"],z[0]["updates_4"]],"final_model_params":M.params(4)} for m,z in r.items()} for b,r in by.items()}
    lo,hi=BUDGETS
    master={};cheaper={}
    for c,w in PAIR:
        master[w]=pair(by[hi][c],by[hi][w]);cheaper[w]=pair(by[hi][c],by[lo][w])
        cheaper[w]["actual_charge_ratio"]=tab[lo][w]["all_in_charge"]/tab[hi][c]["all_in_charge"]
    sensitivity=all(a["delta"]>=EDGE and a["sim95"][0]>0 for a in master.values())
    arithmetic=all(a["sim95"][0]>0 and a["actual_charge_ratio"]<=.9 for a in cheaper.values())
    return {"means":tab,"largest_equal_allowance_contrasts":master,"lower_stack_vs_higher_dense":cheaper,"sensitivity_pass":bool(sensitivity),
       "at_least_10pct_saving_pass":bool(sensitivity and arithmetic)}
def go():
    arg=argparse.ArgumentParser();arg.add_argument("action",choices=["freeze","run","one"]);arg.add_argument("--out",type=Path,default=R)
    arg.add_argument("--mode",choices=ARMS,default="stack_fixed");arg.add_argument("--seed",type=int,default=SEEDS[0]);arg.add_argument("--budget",type=int,choices=BUDGETS,default=BUDGETS[-1])
    a=arg.parse_args()
    st=time.perf_counter();c0=time.process_time();tr,e,proof=C.build()
    if a.action=="freeze":
        assert a.out==R and not (R/"frozen.json").exists() and not (R/"results.json").exists()
        put(R/"manifest.json",proof);put(R/"checks.json",M.checks())
        put(R/"frozen.json",{n:sha(R/n) for n in ("corpus.py","stack_model.py","stack_run.py","protocol.md","manifest.json","checks.json","public_sources.json")})
        print(sha(R/"frozen.json"),proof["split_docs"],CHARGE);return
    f=json.loads((R/"frozen.json").read_text());assert all(sha(R/k)==h for k,h in f.items())
    assert json.dumps(proof,sort_keys=True)==json.dumps(json.loads((R/"manifest.json").read_text()),sort_keys=True)
    if a.action=="one":
        info=json.loads((R/"calibration.json").read_text())
        print(json.dumps(one(a.mode,a.seed,a.budget,tr,e["test"],info),sort_keys=True));return
    assert not(a.out/"results.json").exists()
    c=cal(tr,e["dev"]);put(a.out/"calibration.json",c)
    print("calibration locked",[(k,x["eta"]) for k,x in c["chosen"].items()],flush=True)
    rows=[]
    for n in BUDGETS:
        for j,seed in enumerate(SEEDS):
            i=j%len(ARMS)
            for m in ARMS[i:]+ARMS[:i]:rows.append(one(m,seed,n,tr,e["test"],c))
            print("done",n,seed,flush=True)
    z=summary(rows); records=rows+c["records"]
    put(a.out/"results.json",dict(frozen_sha256=sha(R/"frozen.json"),rows=rows,summary=z,tuning_fits=len(c["records"]),screen_fits=len(rows),
         actual_study_ops=sum(x["train_charged"]+x["score_charged"] for x in records),actual_study_dense=sum(x["train_dense"]+x["score_dense"] for x in records),
         study_wall_s=time.perf_counter()-st,study_cpu_s=time.process_time()-c0,
         versions={"python":sys.version,"numpy":np.__version__,"platform":platform.platform(),"blas_threads":os.getenv("OPENBLAS_NUM_THREADS"),**C.VERSION}))
    print("gates",z["sensitivity_pass"],z["at_least_10pct_saving_pass"],"time",time.perf_counter()-st)
if __name__=="__main__":go()

