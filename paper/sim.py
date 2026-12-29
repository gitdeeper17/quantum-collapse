import numpy as np, itertools
T=100
def mk(T):
    W=2*T+3
    return W
def run(seq,T=100,gam=0.0,rng=None,N=1,order="rightfirst",zfirst=True):
    # state arrays psi[c,x], x offset T+1
    W=2*T+3; off=T+1
    h=1/np.sqrt(2)
    out=[]
    # returns sigma at each block boundary (accumulated prob distribution)
    P=np.zeros((N,W))
    pass
def step_ops():
    pass
def evolve(blocks,gam,N,rng,T=100,variant=0):
    W=2*T+3; off=T+1
    psi=np.zeros((N,2,W),complex)
    psi[:,0,off]=1/np.sqrt(2); psi[:,1,off]=1/np.sqrt(2)
    sig={}
    def H(p):
        a=(p[:,0]+p[:,1])/np.sqrt(2); b=(p[:,0]-p[:,1])/np.sqrt(2)
        return np.stack([a,b],1)
    def Zc(p):
        q=p.copy(); q[:,1]*=-1; return q
    def S(p):
        q=np.zeros_like(p); q[:,0,:-1]=p[:,0,1:]; q[:,1,1:]=p[:,1,:-1]; return q
    def U1(p): return S(H(p))
    def U2(p): return S(H(Zc(p))) if variant==0 else S(Zc(H(p)))
    ops={1:U1,2:U2}
    nb=len(blocks)
    xs=np.arange(W)-off
    for b in range(nb):
        for o in blocks[b]:
            psi=ops[o](psi)
        if gam>0:
            flip=rng.random(N)<gam
            psi[flip,1,:]*=-1
        pr=(np.abs(psi)**2).sum(1).mean(0)
        m=(pr*xs).sum(); s=np.sqrt((pr*xs**2).sum()-m*m)
        sig[b+1]=s
    global LAST
    LAST=(xs,pr.copy())
    return sig
def alpha(sig,tb=(3,5,8,10,13,15,18,20,23,25)):
    x=np.log([4*t for t in tb]); y=np.log([sig[t] for t in tb])
    return np.polyfit(x,y,1)[0]
# application order: seq string read left->right as operator product: rightmost applied first
def block(seq): return list(reversed(seq))
protos={"H4":[1,1,1,1],"pal":[1,2,2,1],"nonpal":[1,2,1,2]}
if __name__=="__main__":
    rng=np.random.default_rng(1)
    for variant in (0,1):
        for name,seq in protos.items():
            bl=[block(seq)]*25
            s=evolve(bl,0,1,rng,variant=variant)
            print(variant,name,round(alpha(s),4),round(s[25],4),round(s[25]/100,4))
