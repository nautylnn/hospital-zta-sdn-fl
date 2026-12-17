"""Profile a local copy of the reviewed scorer. Only prepare totals, never send alerts.
Usage: python -B analysis/score_profile.py RUN_DIR INTEGRATION_REPO
"""
import sys, time, json, platform, hashlib, importlib.util
from pathlib import Path
import numpy as np

run,repo = map(Path,sys.argv[1:3])
path=repo/"services"/"fl_engine"/"edge_score.py"
spec=importlib.util.spec_from_file_location("local_scoring",path)
module=importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
out=dict(python=platform.python_version(),numpy=np.__version__,os=platform.platform(),
         source_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
         warmup=256, passes=3, samples_per_pass=21011, unit="microseconds")
with np.load(run/"shards"/"test.npz",allow_pickle=False) as data:
    x,y=data["X"],data["y"]
if len(x)!=21011:
    raise ValueError("Unexpected test partition")
for variant in ("base","fe"):
    m=json.loads((run/"final"/("model_"+variant+".json")).read_text())
    k=len(m["features"])
    records=[dict(zip(m["features"],row,strict=True)) for row in x[:,:k].tolist()]
    score=module.score
    for row in records[:256]:
        score(m,row)
    times=[]
    predicted=np.empty(len(x))
    for r in range(3):
        for i,row in enumerate(records):
            start=time.perf_counter_ns()
            val=score(m,row)
            end=time.perf_counter_ns()
            times.append((end-start)/1000)
            predicted[i]=val
    result={"p50_p95_p99_us":np.percentile(times,[50,95,99]).tolist(),
            "p50_each_pass_us":np.median(np.asarray(times).reshape(3,-1),axis=1).tolist()}
    for key,cut in [("detector",m["threshold"])]+([("review",0.8)] if variant=="fe" else []):
        counts={}
        for proto in (0,1):
            for no_reply in (0,1):
                idx=(x[:,5]==proto)&(x[:,9]==no_reply)
                decision=(predicted[idx]>=cut).astype(int)
                label=("UDP" if proto else "TCP")+("_silent" if no_reply else "_reply")
                counts[label]=np.bincount(2*y[idx]+decision,minlength=4).tolist()
        result[key]=counts
    out[variant]=result
print(json.dumps(out,indent=2))
