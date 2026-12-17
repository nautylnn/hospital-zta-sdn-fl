"""Read the frozen split. Compute collision diagnostics with no changes to the classifiers."""
from pathlib import Path
import sys, json, numpy as np

def audit(x,y):
    _,groups=np.unique(x,axis=0,return_inverse=True)
    g=groups.reshape(-1)
    freq=np.zeros((g.max()+1,2),dtype=np.int64)
    np.add.at(freq,(g,y),1)
    mixed=(freq.min(axis=1)>0)
    total=freq.sum(axis=1)
    return {'groups':len(freq),'singleton':int((total==1).sum()),
        'mixed':int(mixed.sum()),'mixed_rows':int(freq[mixed].sum()),
        'min_errors':int(freq.min(axis=1).sum()),
        'largest_five':int(np.sort(total)[-5:].sum()),
        'rows':len(y),'effective_groups':float(len(y)**2 / (total @ total))}
out={}
covered={}
for site in ['edge-a','edge-b','edge-iomt','validation','test']:
    with np.load(Path(sys.argv[1])/'shards'/(site+'.npz'),allow_pickle=False) as p:
        x,y=p['X'][:,:6],p['y']
    out[site]={}
    for key,cols in [('all',[0,1,2,3,4,5]),('no_duration',[1,2,3,4,5]),
                     ('counts_proto',[1,2,5]),('proto',[5])]:
        out[site][key]=audit(x[:,cols],y)
        seen=covered.setdefault(key,set())
        vector=list(map(tuple,x[:,cols]))
        if site.startswith("edge-"):
            seen.update(vector)
        else:
            out[site][key]["train_matches"]=sum(v in seen for v in vector)
print(json.dumps(out,indent=2))
