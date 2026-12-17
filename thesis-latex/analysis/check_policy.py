"""Read-only test of the generated review policy. No process, switch or network access.
Usage: python analysis/check_policy.py INTEGRATION_REPO
Models only the exact-match subset emitted by the reviewed helper, not OpenFlow in general.
"""
import ast
import collections
import hashlib
import ipaddress
import json
from pathlib import Path
import re
import sys

repo=Path(sys.argv[1])
path=repo/"services"/"sdn_zta"/"hospital-pep"
source=path.read_bytes()
tree=ast.parse(source)
# Retain only the two pure plan builders. Never run the helper's main or device code.
tree.body=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name in {"bundle","quarantine"}
           or isinstance(n,ast.Assign) and getattr(n.targets[0],"id","") in {"COOKIE","Q"}]
scope=dict(re=re,ipaddress=ipaddress)
exec(compile(tree,str(path),"exec"),scope)
def check(ok,msg):
    if not ok:
        raise ValueError(msg)

def parse(plan):
    rules=[]
    for line in plan.splitlines():
        if line.startswith("flow delete "):
            continue
        check(line.startswith("flow add "),"unrecognized operation")
        prefix,action=line[9:].split(",actions=")
        tests={}
        for entry in prefix.split(","):
            if entry in ("arp","ip"):
                tests["kind"]=entry
            else:
                key,value=entry.split("=")
                check(key in {"cookie","table","in_port","priority","dl_src","dl_dst","dl_vlan",
                              "arp_sha","arp_spa","arp_tpa","nw_src","nw_dst","hard_timeout"},key)
                check(key not in tests,key)
                tests[key]=value
        check(tests.pop("table")=="0","table")
        tests.pop("cookie")
        priority=int(tests.pop("priority"))
        if priority==500:
            check(tests.pop("hard_timeout")=="60","expiry")
        check(action=="drop" or re.fullmatch(r"output:\d+",action),action)
        rules.append((priority,tests,action))
    return rules

def decide(rules,frame):
    hits=[(priority,action) for priority,match,action in rules
          if all(frame.get(k)==v for k,v in match.items())]
    priority=max(p for p,_ in hits)
    verdict={a for p,a in hits if p==priority}
    check(len(verdict)==1,"conflicting actions at highest priority")
    return verdict.pop()

def cases(cfg):
    gateway=dict(port=cfg["uplink"],ip=cfg["gateway_ip"],mac=cfg["gateway_mac"])
    for ep in cfg["endpoints"]:
        for src,dst in [(ep,gateway),(gateway,ep)]:
            for kind in ("ip","arp"):
                f=dict(kind=kind,in_port=str(src["port"]),dl_src=src["mac"],
                       dl_dst=dst["mac"],dl_vlan="0xffff")
                if kind=="ip":
                    f.update(nw_src=src["ip"],nw_dst=dst["ip"])
                else:
                    f.update(arp_sha=src["mac"],arp_spa=src["ip"],arp_tpa=dst["ip"])
                yield "gateway",f,ep["port"],"output:"+str(dst["port"])
                yield "tagged",dict(f,dl_vlan="10"),None,"drop"
                yield "wrong_source_mac",dict(f,dl_src="02:00:00:00:ff:ee"),None,"drop"
                yield "unexpected_port",dict(f,in_port="88"),None,"drop"
                key="arp_spa" if kind=="arp" else ("nw_src" if src==ep else "nw_dst")
                yield "wrong_ip",dict(f,**{key:"192.0.2.99"}),None,"drop"
        for peer in cfg["endpoints"]:
            if ep==peer:
                continue
            for kind in ("ip","arp"):
                f=dict(kind=kind,in_port=str(ep["port"]),dl_src=ep["mac"],
                       dl_dst=peer["mac"],dl_vlan="0xffff")
                if kind=="ip":
                    f.update(nw_src=ep["ip"],nw_dst=peer["ip"])
                else:
                    f.update(arp_sha=ep["mac"],arp_spa=ep["ip"],arp_tpa=peer["ip"])
                yield "peer",f,None,"drop"

out={"helper_sha256":hashlib.sha256(source).hexdigest(),"states":[]}
for name in ["OVS-A","OVS-B"]:
    cfg=json.loads((repo/"infra"/"review"/"generated"/(name+".json")).read_text())
    base=parse(scope["bundle"](cfg,"isolated"))
    states=[("isolated",base,None),("hold",parse(scope["bundle"](cfg,"hold")),None)]
    for item in cfg["endpoints"]:
        port=item["port"]
        _,plan=scope["quarantine"](cfg,port)
        states.append(("restricted-"+str(port),base+parse(plan),port))
    for state,rules,target in states:
        families=collections.Counter()
        allowed=0
        for family,frame,port,expected in cases(cfg):
            if state=="hold" or (target is not None and port==target):
                expected="drop"
            observed=decide(rules,frame)
            check(observed==expected,(name,state,family,observed,expected))
            families[family]+=1
            allowed+=int(observed!="drop")
        out["states"].append(dict(switch=name,state=state,rules=len(rules),
                             cases=sum(families.values()),allowed=allowed,groups=families))
print(json.dumps(out,indent=2))
