import numpy as np, json
from sim import *
out={}
# (a) window sensitivity, gamma=0 deterministic
wins={"reported (10 pts, 3-25)":(3,5,8,10,13,15,18,20,23,25),
      "all blocks 1-25":tuple(range(1,26)),
      "early 2-12":tuple(range(2,13)),
      "late 13-25":tuple(range(13,26)),
      "late 20-25":tuple(range(20,26))}
rng=np.random.default_rng(0)
W={}
for name,seq in protos.items():
    s=evolve([block(seq)]*25,0,1,rng)
    W[name]={w:round(alpha(s,tb),4) for w,tb in wins.items()}
    out.setdefault("sigma_gamma0",{})[name]=[float(s[t]) for t in range(1,26)]
out["window"]=W
print(json.dumps(W,indent=1))
# local slopes
for name in protos:
    sg=out["sigma_gamma0"][name]
    ls=[np.log(sg[i]/sg[i-1])/np.log((i+1)/i) for i in range(1,25)]
    out.setdefault("local_slope0",{})[name]=ls
    print(name,"local slopes last5",[round(x,3) for x in ls[-5:]])
# (b) MC window sensitivity at gamma=0.3 with N=1000, 3 seeds
M={}
for name in protos:
    bl=[block(protos[name])]*25
    for g in (0.3,):
        acc={w:[] for w in wins}
        sig_all=[]
        for sd in (12345,54321,99999):
            r=np.random.default_rng(sd); s=evolve(bl,g,1000,r)
            sig_all.append([s[t] for t in range(1,26)])
            for w,tb in wins.items(): acc[w].append(alpha(s,tb))
        M[name]={w:round(float(np.mean(v)),4) for w,v in acc.items()}
        out.setdefault("sigma_g03",{})[name]=np.mean(sig_all,0).tolist()
print(json.dumps(M,indent=1)); out["window_g03_N1000"]=M
# N sweep reproduce
ns={}
for N in (200,500,1000):
    a=[]
    for sd in (12345,54321,99999):
        r=np.random.default_rng(sd); s=evolve([block(protos["pal"])]*25,0.3,N,r); a.append(alpha(s))
    ns[N]=(float(np.mean(a)),float(np.std(a,ddof=1)))
print(ns); out["Nsweep_recomp"]=ns
# (c) flip stats
g=[0.05,0.1,0.2,0.3,0.5]
out["flips"]={"mean":[25*x for x in g],"p0":[(1-x)**25 for x in g],"meangap":[1/x for x in g]}
print(out["flips"])
# (d) band structure
def Bk(seq,k,variant=0):
    I=np.eye(2); Hm=np.array([[1,1],[1,-1]])/np.sqrt(2); Zm=np.diag([1,-1])
    Sk=np.diag([np.exp(-1j*k),np.exp(1j*k)])  # coin0 -> x-1
    U1=Sk@Hm; U2=Sk@Hm@Zm
    ops={1:U1,2:U2}
    B=I.copy()
    for o in seq: B=B@ops[o]   # operator product left-to-right
    return B
ks=np.linspace(-np.pi,np.pi,4001)
band={}
psi0=np.array([1,1])/np.sqrt(2)
for name,seq in protos.items():
    th=[];W2=[]
    for k in ks:
        ev,V=np.linalg.eig(Bk(seq,k))
        # orthonormalize
        ph=np.angle(ev)
        th.append(ph)
    th=np.array(th)
    # numeric velocities via unwrapped phases of eigenvectors tracked by sorting continuity
    band[name]=th.tolist()
out["band_ks"]=ks.tolist(); out["band"]=band
# asymptotic spread via derivative of eigenphases using perturbation: v = <v|dB/dk B^† ... > ; use finite differences with eigenprojectors
def asym(seq):
    dk=1e-5; m1=0;m2=0;n=0
    kk=np.linspace(-np.pi,np.pi,20001)[:-1]
    for k in kk:
        B=Bk(seq,k); ev,V=np.linalg.eig(B)
        Vi=np.linalg.inv(V)  # unitary if nondegenerate
        Bp=Bk(seq,k+dk); Bm=Bk(seq,k-dk)
        dB=(Bp-Bm)/(2*dk)
        # velocity operator in eigenbasis: i B^dag dB (position shift per block = -i d/dk phase)
        Vel=1j*B.conj().T@dB
        Vel_e=Vi@Vel@V
        c=Vi@psi0
        for j in range(2):
            w=abs(c[j])**2; v=np.real(Vel_e[j,j])
            m1+=w*v; m2+=w*v*v; n+=1
    n=n/2; m1/=n; m2/=n
    return m1,np.sqrt(m2-m1*m1)
asy={}
for name,seq in protos.items():
    m,s=asym(seq); asy[name]=(m/4,s/4); print(name,"drift/step",m/4,"sigma/step",s/4)
out["asym"]=asy
json.dump(out,open("extra.json","w"))
