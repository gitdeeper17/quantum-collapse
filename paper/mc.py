import numpy as np, json, time
from sim import *
gams=[0.05,0.1,0.2,0.3,0.5]; seeds=[12345,54321,99999]
res={}
t0=time.time()
for name,seq in protos.items():
    bl=[block(seq)]*25
    for g in gams:
        al=[];vv=[]
        for sd in seeds:
            rng=np.random.default_rng(sd)
            s=evolve(bl,g,200,rng)
            al.append(alpha(s)); vv.append(s[25]/100)
        res[f"{name}_{g}"]=(float(np.mean(al)),float(np.std(al,ddof=1)),float(np.mean(vv)))
        print(name,g,[round(x,4) for x in res[f"{name}_{g}"]],flush=True)
json.dump(res,open("mc_res.json","w"))
print(time.time()-t0)
