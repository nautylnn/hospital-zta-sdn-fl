"""Read-only verification of the archived integration run. Requires Python 3.10+ and NumPy.
Usage: python analysis/recheck.py PATH_TO_integrated-20261214
Outputs only aggregates and relative artifact hashes. Does not refit or choose thresholds.
"""
import hashlib
import json
from pathlib import Path
import sys
import numpy as np

root = Path(sys.argv[1])
def read(name):
    return json.loads((root / name).read_text(encoding="utf8"))

def require(ok, label):
    if not ok:
        raise ValueError(label)

def counts(y, pred):
    return np.bincount(2*y + pred.astype(int), minlength=4)

def f1(c):
    tn, fp, fn, tp = np.moveaxis(c, -1, 0)
    return 2*tp/(2*tp+fp+fn)

def classify(m, x):
    z = np.clip(np.log1p(x[:, :len(m['features'])])/20, 0, 1)
    for i, (w, b) in enumerate(zip(m['weights'], m['biases'], strict=True)):
        z = z @ np.asarray(w) + np.asarray(b)
        if i == 0:
            z = np.maximum(z, 0)
    return (1/(1+np.exp(-np.clip(z, -700, 700)))).ravel()

metrics = read('final/metrics.json')
eda = read('shards/eda.json')
groups = set()
sizes = {}
hashes = {}
for name in ('edge-a','edge-b','edge-iomt','validation','test'):
    file = root/'shards'/(name+'.npz')
    hashes[file.name] = hashlib.sha256(file.read_bytes()).hexdigest()
    with np.load(file, allow_pickle=False) as data:
        x, y = data['X'], data['y']
    require(x.shape == (len(y),10) and np.isfinite(x).all() and x.min()>=0, name)
    d,a,b,u,v,p = x[:,:6].T
    extra = np.column_stack([u/np.maximum(1,a),v/np.maximum(1,b),b/np.maximum(1,a),b==0])
    np.testing.assert_allclose(extra,x[:,6:])
    require(np.bincount(y).tolist()==[eda['clients'][name][k] for k in ('normal','ddos')],name)
    keys=set(map(tuple,x[:,:6]))
    require(not groups.intersection(keys),'overlapping base vectors')
    groups.update(keys)
    sizes[name]=len(keys)
require(len(groups)==eda['unique_vectors'],'vector count')
logs = [json.loads(row) for row in (root/'final/rounds.jsonl').read_text().splitlines()]
for label in ('base','fe'):
    require([z['round'] for z in logs if z['model']==label]==list(range(1,61)),label)
require(len(logs)==120 and all(row['rows']==[8732,12468,15540] for row in logs),'participation')
for name, m in metrics['models'].items():
    tn,fp,fn,tp=c=[m[key] for key in ('tn','fp','fn','tp')]
    require(tn+fp==15958 and tp+fn==5053,name)
    np.testing.assert_allclose([f1(c),tp/(tp+fp),tp/(tp+fn),fp/(fp+tn)],
                               [m[k] for k in ('f1','precision','recall','false_positive_rate')])
# The last loaded partition is test. Resample whole distinct base vectors in paired draws.
keys, idx, freq=np.unique(x[:,:6],axis=0,return_inverse=True,return_counts=True)
idx=idx.reshape(-1)
results=dict(numpy=np.__version__,unique=sizes,largest_group=int(freq.max()),hashes=hashes)
largest=idx==freq.argmax()
require(np.all(keys[freq.argmax()]==0) and not y[largest].any(),'largest group')
results['zero_group_size']=int(largest.sum())
by_group=[]
preds=[]
for label in ('base','fe','review'):
    file='model_'+('fe' if label=='review' else label)+'.json'
    model=read('final/'+file)
    require(model['transform']=='log1p_div20_clip01','transform')
    hashes[file]=hashlib.sha256((root/'final'/file).read_bytes()).hexdigest()
    ref=metrics['manual_review_080']['test'] if label=='review' else metrics['models']['fedavg_'+label]
    if label!='review':
        require(model['threshold']==ref['threshold'],'threshold')
    pred=classify(model,x)>=ref['threshold']
    preds.append(pred)
    require(not pred[largest].any(),'unexpected positive in largest group')
    c=counts(y,pred)
    require(c.tolist()==[ref[k] for k in ('tn','fp','fn','tp')],label)
    mat=np.zeros((len(keys),4),dtype=np.int64)
    np.add.at(mat,(idx,2*y+pred.astype(int)),1)
    by_group.append(mat)
    results[label]=dict(confusion=c.tolist(),accuracy=float((c[0]+c[3])/len(y)),
                        f1=float(f1(c)),macro=float((f1(c)+f1(c[::-1]))/2),
                        fp_groups=int(np.count_nonzero(mat[:,1])),fn_groups=int(np.count_nonzero(mat[:,2])),
                        biggest_fp=int(mat[:,1].max()),biggest_fn=int(mat[:,2].max()),excluding_zeros=counts(y[~largest],pred[~largest]).tolist())
for k in (0,1):
    results['paired_class_'+str(k)]=counts(preds[0][y==k].astype(int),preds[1][y==k]).tolist()
rng=np.random.default_rng(20261216)
mats=np.stack(by_group,axis=1)
draws=[]
for _ in range(2000):
    mult=np.bincount(rng.integers(len(keys),size=len(keys)),minlength=len(keys))
    draws.append(f1((mult @ mats.reshape(len(keys),12)).reshape(3,4)))
draws=np.array(draws)
results['percentiles']=np.percentile(np.column_stack((draws,draws[:,1]-draws[:,0])),[2.5,50,97.5],axis=0).tolist()
print(json.dumps(results,indent=2))
