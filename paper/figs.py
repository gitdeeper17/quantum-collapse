import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, numpy as np, json
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle
import sim
from sim import *
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":10.5,"axes.edgecolor":"#3A2A1E","axes.linewidth":1.0,"mathtext.fontset":"dejavusans","axes.spines.top":False,"axes.spines.right":False})
INK="#3A2A1E"; CH="#2166AC"; CP="#C62828"; CN="#2E8B3A"; ACC="#9A4A12"; FC="#FFFDF8"
COL={"H4":CH,"pal":CP,"nonpal":CN}; LAB={"H4":r"$U_{H4}$","pal":r"$U_{pal}$","nonpal":r"$U_{nonpal}$"}
E=json.load(open("extra.json"))
def save(fig,n): fig.savefig(f"figures/{n}.png",dpi=300,bbox_inches="tight",pad_inches=0.15,facecolor=FC); plt.close(fig)
def fig(w,h):
    f=plt.figure(figsize=(w,h),facecolor=FC); return f
G=[0.05,0.1,0.2,0.3,0.5]
AL={"H4":[0.9587,0.8936,0.7976,0.7410,0.7131],"pal":[0.8140,0.7223,0.5889,0.5126,0.4746],"nonpal":[0.9522,0.9122,0.8691,0.8475,0.8463]}
CI={"H4":[.0065,.0139,.0126,.0068,.0095],"pal":[.0100,.0199,.0110,.0061,.0133],"nonpal":[.0051,.0117,.0054,.0053,.0045]}
V={"H4":[.3976,.3443,.2762,.2367,.2021],"pal":[.1359,.1124,.0869,.0748,.0724],"nonpal":[.3027,.2791,.2509,.2342,.2203]}
A0={"H4":1.0144,"pal":0.9527,"nonpal":1.0069}
def zones(ax,horizontal=True,lab=True):
    ax.axhspan(0.95,1.05,color="#9CC3E6",alpha=.35,lw=0); ax.axhspan(0.45,0.55,color="#C9C0B4",alpha=.55,lw=0)
    ax.axhspan(0.55,0.95,color="#F2D9A8",alpha=.22,lw=0)
# ---------- F01 protocol blocks
def f01():
    f=fig(7.2,4.2); ax=f.add_axes([0,0,1,1]); ax.set_xlim(0,10); ax.set_ylim(0,6); ax.axis("off")
    ax.text(5,5.7,"Three four-step block protocols built from two elementary steps",ha="center",fontsize=12.5,fontweight="bold",color=INK)
    rows=[("H4",[1,1,1,1],4.5),("pal",[1,2,2,1],3.0),("nonpal",[1,2,1,2],1.5)]
    for name,seq,y in rows:
        ax.text(0.2,y+0.35,LAB[name],fontsize=13,color=COL[name],va="center",fontweight="bold")
        for i,o in enumerate(seq):
            x=2.3+i*1.65
            fc="#CFE0F3" if o==1 else "#F6C9A5"
            ax.add_patch(FancyBboxPatch((x,y),1.4,0.7,boxstyle="round,pad=0.02,rounding_size=0.08",fc=fc,ec=COL[name],lw=1.8))
            ax.text(x+0.7,y+0.35,r"$U_%d$"%o,ha="center",va="center",fontsize=13,color=INK)
        if name=="pal":
            xm=2.3+2*1.65-0.125; ax.plot([xm,xm],[y-0.25,y+0.95],ls="--",c=ACC,lw=1.5); ax.text(xm-0.1,y+0.9,"mirror axis",ha="right",fontsize=9,color=ACC)
        lab={"H4":"Hadamard only (safety check)","pal":"palindromic: reads the same reversed","nonpal":"not palindromic: reversal gives $U_2U_1U_2U_1$"}[name]
        ax.text(2.3,y-0.28,lab,fontsize=9.3,color=INK,va="center")
    ax.text(5,0.55,r"$U_1=S\cdot H\qquad U_2=S\cdot(H\cdot Z)\qquad$ block $=4$ elementary steps, $T=100$ steps $=25$ blocks",ha="center",fontsize=10.5,color=INK)
    ax.text(5,0.1,"Dephasing (Phase 3) acts between blocks only: with probability $\\gamma$, $Z$ on the coin",ha="center",fontsize=9.5,color=ACC)
    save(f,"F01_Protocols")
# ---------- F02 flow
def f02():
    f=fig(7.2,3.8); ax=f.add_axes([0,0,1,1]); ax.set_xlim(0,10); ax.set_ylim(0,5.2); ax.axis("off")
    ax.text(5,4.9,"Study design: three phases, two gates, two sensitivity checks",ha="center",fontsize=12.5,fontweight="bold",color=INK)
    items=[(0.2,"Phase 1\nbaseline","T0 norm\nT1 classical\nT2 Hadamard","#E3EEF8"),(2.75,"Phase 2\nsymmetry\nbreaking",r"$\gamma=0$"+"\n"+r"$\alpha$ for three"+"\nprotocols","#F9E6CF"),(5.3,"Phase 3\ndephasing",r"$\gamma\in\{0.05,\ldots,0.5\}$"+"\n3 seeds, $N=200$","#F6D5D5"),(7.85,"Sensitivity",r"$N\in\{200,500,1000\}$"+"\n"+r"$\gamma$ sweep","#E1EFD9")]
    for x,t,s,c in items:
        ax.add_patch(FancyBboxPatch((x,1.5),2.0,2.6,boxstyle="round,pad=0.03,rounding_size=0.12",fc=c,ec=INK,lw=1.4))
        ax.text(x+1.0,3.55,t,ha="center",va="center",fontsize=10.5,fontweight="bold",color=INK)
        ax.text(x+1.0,2.25,s,ha="center",va="center",fontsize=9,color=INK)
    for x in (2.25,4.8,7.35):
        ax.add_patch(FancyArrowPatch((x,2.8),(x+0.45,2.8),arrowstyle="-|>",mutation_scale=15,color=ACC,lw=1.8))
    ax.text(2.5,1.1,"Gate 1: T0, T1, T2 pass",ha="center",fontsize=9,color=ACC); ax.text(5.05,1.1,r"Gate 2: $\alpha_{H4}\in[0.95,1.05]$",ha="center",fontsize=9,color=ACC)
    ax.text(5,0.45,r"Thresholds fixed before execution: QUANTUM $[0.95,1.05]$   TRANSITIONAL $(0.55,0.95)$   CLASSICAL $[0.45,0.55]$",ha="center",fontsize=9.5,color=INK)
    save(f,"F02_Design")
# ---------- F03 dephasing events
def f03():
    f=fig(7.2,4.6)
    ax=f.add_axes([0.08,0.62,0.9,0.33]); rng=np.random.default_rng(12345)
    for j,g in enumerate((0.05,0.3)):
        fl=rng.random(25)<g
        ax.hlines(j,0.5,25.5,color="#B8A890",lw=3)
        for b in range(25):
            ax.plot(b+1,j,"|",c="#8A7A66",ms=9)
        for b in np.where(fl)[0]:
            ax.plot(b+1,j,"v",c=CP,ms=9)
        ax.text(0.2,j,r"$\gamma=%g$"%g,ha="right",va="center",fontsize=10.5,color=INK)
        ax.text(25.8,j,"%d flips"%fl.sum(),va="center",fontsize=9.5,color=INK)
    ax.set_xlim(0,29); ax.set_ylim(-0.6,1.6); ax.set_yticks([]); ax.set_xlabel("block index (25 blocks = 100 elementary steps)"); ax.spines["left"].set_visible(False)
    ax.set_title(r"One illustrative draw of $Z$ insertions per $\gamma$ (red triangles mark flips; not a result)",fontsize=10.5,color=INK)
    ax2=f.add_axes([0.08,0.1,0.38,0.35]); x=np.arange(5)
    ax2.bar(x,E["flips"]["mean"],color=ACC,width=0.6); ax2.set_xticks(x); ax2.set_xticklabels([str(g) for g in G]); ax2.set_xlabel(r"$\gamma$"); ax2.set_ylabel("expected flips per run"); ax2.set_title("derived: $25\\gamma$",fontsize=10)
    for i,v in enumerate(E["flips"]["mean"]): ax2.text(i,v+0.2,"%.2f"%v,ha="center",fontsize=8.5)
    ax3=f.add_axes([0.58,0.1,0.38,0.35]); ax3.bar(x,E["flips"]["p0"],color="#6B5B95",width=0.6); ax3.set_yscale("log"); ax3.set_xticks(x); ax3.set_xticklabels([str(g) for g in G]); ax3.set_xlabel(r"$\gamma$"); ax3.set_ylabel("P(no flip in a run)"); ax3.set_title(r"derived: $(1-\gamma)^{25}$",fontsize=10)
    for i,v in enumerate(E["flips"]["p0"]): ax3.text(i,v*1.5,"%.1e"%v,ha="center",fontsize=8)
    ax3.set_ylim(1e-8,3)
    save(f,"F03_DephasingEvents")
# ---------- F04 classification axis
def f04():
    f=fig(7.2,2.9); ax=f.add_axes([0.04,0.25,0.92,0.45]); ax.set_xlim(0.3,1.1); ax.set_ylim(0,1); ax.set_yticks([])
    ax.axvspan(0.45,0.55,color="#C9C0B4",alpha=.8); ax.axvspan(0.55,0.95,color="#F2D9A8",alpha=.6); ax.axvspan(0.95,1.05,color="#9CC3E6",alpha=.8)
    for x,t in ((0.5,"CLASSICAL\n[0.45, 0.55]"),(0.75,"TRANSITIONAL\n(0.55, 0.95)"),(1.0,"QUANTUM\n[0.95, 1.05]")): ax.text(x,0.78,t,ha="center",va="center",fontsize=9.5,fontweight="bold",color=INK)
    for n,y in (("H4",0.38),("pal",0.22),("nonpal",0.06)):
        ax.plot(A0[n],y,"o",c=COL[n],ms=9); ax.text(A0[n]+0.012,y,"%s  %.4f"%(LAB[n],A0[n]),va="center",fontsize=9.5,color=COL[n])
    ax.set_xlabel(r"exponent $\alpha$ (Phase 2, $\gamma=0$)"); ax.spines["left"].set_visible(False)
    ax.annotate("0.0027 above\nlower bound",xy=(0.95,0.22),xytext=(0.84,0.40),fontsize=8.5,color=INK,arrowprops=dict(arrowstyle="->",color=INK))
    f.suptitle("Frozen classification thresholds and the three Phase 2 exponents",fontsize=12,fontweight="bold",color=INK,y=0.97)
    save(f,"F04_Thresholds")
# ---------- F05 phase 1
def f05():
    rng=np.random.default_rng(0)
    s=sim.evolve([block([1,1,1,1])]*25,0,1,rng)
    f=fig(7.2,3.2); ax=f.add_axes([0.08,0.17,0.4,0.72]); ts=np.arange(1,26)*4
    ax.loglog(ts,[s[t] for t in range(1,26)],"o-",c=CH,ms=4,label="Hadamard (this study)")
    ax.loglog(ts,np.sqrt(ts),"s-",c="#555",ms=3,label=r"classical $\sqrt{t}$")
    ax.loglog(ts,0.4529*ts,"--",c=CH,alpha=.5,lw=1); ax.set_xlabel("elementary steps $t$"); ax.set_ylabel(r"position spread $\sigma(t)$"); ax.legend(fontsize=8.5,frameon=False); ax.set_title(r"(a) $\alpha=1.0144$ versus $0.5$",fontsize=10)
    ax2=f.add_axes([0.58,0.17,0.4,0.72]); sim.evolve([block([1,1,1,1])]*25,0,1,rng); xs,pr=sim.LAST
    ax2.fill_between(xs,pr,color=CH,alpha=.55,lw=0); ax2.plot(xs,pr,c=CH,lw=.8)
    from math import comb
    bx=np.arange(-100,101,2); bp=[comb(100,(100+x)//2)/2**100 for x in bx]; ax2.plot(bx,np.array(bp)*2,c="#444",lw=1.8,label="binomial (classical)")
    ax2.set_xlim(-105,105); ax2.set_xlabel("position $x$"); ax2.set_ylabel("$p(x)$"); ax2.legend(fontsize=8.5,frameon=False,loc="upper right"); ax2.set_title("(b) distribution at $t=100$",fontsize=10)
    save(f,"F05_Phase1")
# ---------- F06 phase2 distributions
def f06():
    f=fig(7.2,5.2); rng=np.random.default_rng(0)
    for i,n in enumerate(("H4","pal","nonpal")):
        ax=f.add_axes([0.09,0.7-i*0.3,0.88,0.23]); sim.evolve([block(protos[n])]*25,0,1,rng); xs,pr=sim.LAST
        ax.fill_between(xs,pr,color=COL[n],alpha=.55,lw=0); ax.plot(xs,pr,c=COL[n],lw=.8)
        ax.set_xlim(-100,100); ax.set_ylabel("$p(x)$"); ax.text(0.98 if n!="nonpal" else 0.02,0.8,"%s   $\\sigma(100)=%.2f$"%(LAB[n],np.sqrt((pr*xs**2).sum()-((pr*xs).sum())**2)),transform=ax.transAxes,ha="right" if n!="nonpal" else "left",fontsize=10.5,color=COL[n],fontweight="bold")
        if i<2: ax.set_xticklabels([])
    ax.set_xlabel("position $x$ after $T=100$ elementary steps ($\\gamma=0$)")
    f.suptitle("Phase 2 output distributions: all three remain ballistic, with different spread",fontsize=11.5,fontweight="bold",color=INK,y=0.95)
    save(f,"F06_Phase2Distributions")
# ---------- F07 phase2 bars
def f07():
    f=fig(5.6,4.2); ax=f.add_axes([0.14,0.14,0.82,0.78]); zones(ax)
    for i,n in enumerate(("H4","pal","nonpal")):
        ax.bar(i,A0[n]-0.85,bottom=0.85,color=COL[n],width=0.5); ax.text(i,A0[n]+0.006,"%.4f"%A0[n],ha="center",fontweight="bold",fontsize=10)
    ax.axhline(1.0,ls="--",c="#666",lw=1); ax.set_ylim(0.85,1.06); ax.set_xticks(range(3)); ax.set_xticklabels([LAB[n] for n in ("H4","pal","nonpal")],fontsize=11); ax.set_ylabel(r"exponent $\alpha$")
    ax.set_title(r"Phase 2: $\alpha$ for three protocols ($\gamma=0$)",fontsize=11,fontweight="bold",color=INK)
    save(f,"F07_Phase2Alpha")
# ---------- F08 alpha vs gamma
def f08():
    f=fig(6.4,4.9); ax=f.add_axes([0.13,0.17,0.84,0.76]); zones(ax)
    x=np.arange(5)
    for n in ("H4","pal","nonpal"):
        ax.errorbar(x,AL[n],yerr=CI[n],fmt="o-",c=COL[n],lw=2,ms=6,capsize=3,label=LAB[n])
    ax.set_xticks(x); ax.set_xticklabels([str(g) for g in G]); ax.set_xlabel(r"dephasing probability per block $\gamma$"); ax.set_ylabel(r"exponent $\alpha$ (mean of 3 seeds)")
    ax.set_ylim(0.4,1.05); ax.legend(loc="upper center",bbox_to_anchor=(0.5,-0.13),ncol=3,fontsize=10,frameon=False)
    ax.text(4.45,1.0,"QUANTUM",ha="right",va="center",fontsize=8.5,color="#2D5F8B",fontweight="bold"); ax.text(4.45,0.5,"CLASSICAL",ha="right",va="center",fontsize=8.5,color="#555",fontweight="bold")
    ax.set_title(r"Phase 3: $\alpha$ versus $\gamma$ (bars: reported normal-approximation CI95)",fontsize=10.5,fontweight="bold",color=INK)
    save(f,"F08_AlphaVsGamma")
# ---------- F09 v vs gamma
def f09():
    f=fig(6.4,4.4); ax=f.add_axes([0.13,0.14,0.84,0.78]); x=np.arange(5)
    for n in ("H4","pal","nonpal"): ax.plot(x,V[n],"o-",c=COL[n],lw=2,ms=6,label=LAB[n])
    ax.set_xticks(x); ax.set_xticklabels([str(g) for g in G]); ax.set_ylim(0,0.45); ax.set_xlabel(r"dephasing probability per block $\gamma$"); ax.set_ylabel(r"amplitude $v=\sigma(100)/100$")
    ax.axhline(0.1,ls=":",c="#777",lw=1); ax.text(2.25,0.105,"classical $\\sigma(100)/100=0.1$",fontsize=8.5,color="#555")
    ax.annotate("H4 and nonpal cross\nbetween $\\gamma=0.2$ and $0.3$",xy=(3.1,0.236),xytext=(1.5,0.165),fontsize=9,arrowprops=dict(arrowstyle="->",color=INK),color=INK)
    ax.legend(fontsize=10,frameon=False,loc="upper right"); ax.set_title(r"Phase 3: amplitude $v$ versus $\gamma$",fontsize=11,fontweight="bold",color=INK)
    save(f,"F09_AmplitudeVsGamma")
# ---------- F10 sigma vs classical
def f10():
    f=fig(6.4,4.2); ax=f.add_axes([0.13,0.14,0.84,0.78]); x=np.arange(6)
    gg=[0]+G
    sg0={"H4":45.285,"pal":18.17,"nonpal":33.987}
    for n in ("H4","pal","nonpal"):
        y=[sg0[n]]+[100*v for v in V[n]]; ax.plot(x,y,"o-",c=COL[n],lw=2,ms=6,label=LAB[n])
    ax.axhline(10,ls="--",c="#444",lw=1.4); ax.text(5.05,10.8,r"classical walk $\sigma(100)=10$",ha="right",fontsize=9,color="#444")
    ax.set_xticks(x); ax.set_xticklabels([str(g) for g in gg]); ax.set_xlabel(r"$\gamma$"); ax.set_ylabel(r"$\sigma(100)$ (lattice units)"); ax.set_ylim(0,50)
    ax.annotate(r"$U_{pal}$ at $\gamma=0.3$: $\sigma=7.48<10$",xy=(4,7.48),xytext=(1.2,3.5),fontsize=9,arrowprops=dict(arrowstyle="->",color=INK),color=INK)
    ax.legend(frameon=False,fontsize=10); ax.set_title(r"derived: spread $\sigma(100)=100\,v$ against the classical reference",fontsize=10.5,fontweight="bold",color=INK)
    save(f,"F10_SigmaVsClassical")
# ---------- F11 N sweep
def f11():
    f=fig(6.0,4.3); ax=f.add_axes([0.15,0.14,0.8,0.78]); ax.axhspan(0.45,0.55,color="#C9C0B4",alpha=.55,lw=0)
    N=[200,500,1000]; m=[0.5126,0.5143,0.5175]; c=[0.0133,0.0159,0.0114]
    ax.errorbar(range(3),m,yerr=c,fmt="o-",c=CP,lw=2,ms=7,capsize=5,label="reported (t-based CI95)")
    ax.axhline(0.5,ls="--",c="#666",lw=1)
    rc=E["Nsweep_recomp"]; ax.plot(np.arange(3)+0.12,[rc[str(n)][0] for n in N],"D",c="#444",ms=6,label="independent re-implementation")
    ax.set_xticks(range(3)); ax.set_xticklabels(N); ax.set_xlim(-0.5,2.5); ax.set_ylim(0.45,0.56); ax.set_xlabel("trajectories $N$"); ax.set_ylabel(r"$\alpha$ of $U_{pal}$ at $\gamma=0.3$"); ax.legend(fontsize=9,frameon=False,loc="upper left")
    ax.set_title("Sensitivity 1: stability under $N$ (3 seeds)",fontsize=11,fontweight="bold",color=INK)
    save(f,"F11_NSweep")
# ---------- F12 reproduction scatter
def f12():
    M=json.load(open("mc_res.json"))
    f=fig(7.0,3.4)
    ax=f.add_axes([0.08,0.17,0.38,0.7]); ax2=f.add_axes([0.58,0.17,0.38,0.7])
    for n in ("H4","pal","nonpal"):
        a=[M[f"{n}_{g}"][0] for g in G]; v=[M[f"{n}_{g}"][2] for g in G]
        ax.plot(AL[n],a,"o",c=COL[n],label=LAB[n]); ax2.plot(V[n],v,"o",c=COL[n])
    for a_,lim in ((ax,(0.4,1.0)),(ax2,(0.05,0.42))):
        a_.plot(lim,lim,c="#777",lw=1); a_.set_xlim(lim); a_.set_ylim(lim); a_.set_xlabel("reported"); a_.set_ylabel("re-computed")
    ax.set_title(r"(a) $\alpha$, 15 cells",fontsize=10); ax2.set_title("(b) $v$, 15 cells",fontsize=10); ax.legend(fontsize=9,frameon=False,loc="upper left")
    save(f,"F12_Reproduction")
# ---------- F13 sigma(t) gamma=0 and local slopes
def f13():
    f=fig(7.2,3.4); ax=f.add_axes([0.08,0.17,0.4,0.72]); ax2=f.add_axes([0.58,0.17,0.4,0.72]); ts=np.arange(1,26)
    for n in ("H4","pal","nonpal"):
        sg=E["sigma_gamma0"][n]; ax.loglog(4*ts,sg,"o-",c=COL[n],ms=3.5,label=LAB[n]); ax2.plot(4*ts[1:],E["local_slope0"][n],"o-",c=COL[n],ms=3.5)
    ax.loglog(4*ts,np.sqrt(4*ts),":",c="#555",label=r"$\sqrt{t}$")
    ax.set_xlabel("elementary steps $t$"); ax.set_ylabel(r"$\sigma(t)$"); ax.legend(fontsize=8.5,frameon=False); ax.set_title(r"(a) $\sigma(t)$ at $\gamma=0$",fontsize=10)
    ax2.axhline(1,c="#666",ls="--",lw=1); ax2.set_ylim(0.3,1.3); ax2.set_xlabel("elementary steps $t$"); ax2.set_ylabel("local slope $d\\log\\sigma/d\\log t$"); ax2.set_title("(b) block-to-block local slope",fontsize=10)
    save(f,"F13_SigmaOfT")
# ---------- F14 window sensitivity
def f14():
    W=E["window"]; M=E["window_g03_N1000"]
    names=list(W["H4"].keys()); short=["reported\n(10 pts)","all\n1-25","early\n2-12","late\n13-25","late\n20-25"]
    f=fig(7.2,3.9)
    for k,(D,t) in enumerate(((W,r"(a) $\gamma=0$, deterministic"),(M,r"(b) $\gamma=0.3$, $N=1000$, 3 seeds"))):
        ax=f.add_axes([0.08+k*0.5,0.27,0.4,0.6]); zones(ax); w=0.26
        for i,n in enumerate(("H4","pal","nonpal")):
            ax.bar(np.arange(5)+(i-1)*w,[D[n][a] for a in names],w,color=COL[n],label=LAB[n])
        ax.set_xticks(range(5)); ax.set_xticklabels(short,fontsize=7.5); ax.set_ylim(0.4,1.08); ax.set_title(t,fontsize=10)
        if k==0: ax.set_ylabel(r"fitted $\alpha$"); h,l=ax.get_legend_handles_labels()
    f.legend(h,l,loc="lower center",ncol=3,fontsize=9.5,frameon=False)
    f.suptitle("derived: window sensitivity of the exponent (not part of the frozen protocol)",fontsize=11,fontweight="bold",color=INK,y=0.98)
    save(f,"F14_WindowSensitivity")
# ---------- F15 bands
def f15():
    ks=np.array(E["band_ks"]); f=fig(7.2,4.6)
    for i,n in enumerate(("H4","pal","nonpal")):
        ax=f.add_axes([0.07+i*0.32,0.5,0.27,0.4]); th=np.array(E["band"][n])
        ax.plot(ks,th[:,0],".",ms=1.2,c=COL[n]); ax.plot(ks,th[:,1],".",ms=1.2,c=COL[n])
        ax.set_xlim(-np.pi,np.pi); ax.set_ylim(-np.pi,np.pi); ax.set_xticks([-np.pi,0,np.pi]); ax.set_xticklabels([r"$-\pi$","0",r"$\pi$"]); ax.set_xlabel("$k$")
        if i==0: ax.set_ylabel("block eigenphase $\\theta(k)$")
        ax.set_title(LAB[n],fontsize=11,color=COL[n],fontweight="bold")
    ax=f.add_axes([0.1,0.08,0.85,0.27]); y=np.arange(3); w=0.34
    fin=[0.4529,0.1817,0.3399]; asy=[E["asym"][n][1] for n in ("H4","pal","nonpal")]
    ax.barh(y+w/2,fin,w,color="#B8A890",label=r"finite: $\sigma(100)/100$"); ax.barh(y-w/2,asy,w,color=ACC,label="derived: band-structure limit")
    ax.set_yticks(y); ax.set_yticklabels([LAB[n] for n in ("H4","pal","nonpal")]); ax.invert_yaxis(); ax.set_xlabel("spread rate $\\sigma/t$"); ax.legend(fontsize=8.5,frameon=False,loc="center right")
    for i,(a,b) in enumerate(zip(fin,asy)): ax.text(max(a,b)+0.01,i,"%.4f / %.4f"%(a,b),va="center",fontsize=8.5)
    ax.set_xlim(0,0.85)
    save(f,"F15_Bands")
# ---------- F16 distributions at gamma 0.3
def f16():
    f=fig(7.2,5.0)
    for i,n in enumerate(("H4","pal","nonpal")):
        ax=f.add_axes([0.09,0.7-i*0.3,0.88,0.23]); r=np.random.default_rng(12345)
        sim.evolve([block(protos[n])]*25,0.3,1000,r); xs,pr=sim.LAST
        ax.fill_between(xs,pr,color=COL[n],alpha=.55,lw=0); ax.plot(xs,pr,c=COL[n],lw=.8)
        sd=np.sqrt((pr*xs**2).sum()-((pr*xs).sum())**2); ax.set_xlim(-100,100)
        ax.text(-97,ax.get_ylim()[1]*0.78,"%s   $\\sigma(100)=%.1f$"%(LAB[n],sd),fontsize=10.5,color=COL[n],fontweight="bold"); ax.set_ylabel("$p(x)$")
        if i<2: ax.set_xticklabels([])
    ax.set_xlabel("position $x$ after $T=100$ elementary steps ($\\gamma=0.3$, $N=1000$, one seed)")
    f.suptitle("derived: trajectory-averaged distributions at $\\gamma=0.3$",fontsize=11.5,fontweight="bold",color=INK,y=0.95)
    save(f,"F16_Phase3Distributions")
for fn in (f01,f02,f03,f04,f05,f06,f07,f08,f09,f10,f11,f12,f13,f14,f15,f16): fn()
print("ok")
