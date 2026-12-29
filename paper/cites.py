import re,sys,glob
R={
"dirac1928":r"Dirac, P. A. M. (1928). The quantum theory of the electron. \textit{Proceedings of the Royal Society of London A, 117}(778), 610--624. doi:10.1098/rspa.1928.0023",
"childs2009":r"Childs, A. M. (2009). Universal computation by quantum walk. \textit{Physical Review Letters, 102}, 180501. doi:10.1103/PhysRevLett.102.180501",
"aharonov1993":r"Aharonov, Y., Davidovich, L., \& Zagury, N. (1993). Quantum random walks. \textit{Physical Review A, 48}(2), 1687--1690. doi:10.1103/PhysRevA.48.1687",
"meyer1996":r"Meyer, D. A. (1996). From quantum cellular automata to quantum lattice gases. \textit{Journal of Statistical Physics, 85}, 551--574. doi:10.1007/BF02199356",
"kempe2003":r"Kempe, J. (2003). Quantum random walks: An introductory overview. \textit{Contemporary Physics, 44}(4), 307--327. doi:10.1080/00107151031000110776",
"nayak2000":r"Nayak, A., \& Vishwanath, A. (2000). Quantum walk on the line. arXiv:quant-ph/0010117.",
"ambainis2001":r"Ambainis, A., Bach, E., Nayak, A., Vishwanath, A., \& Watrous, J. (2001). One-dimensional quantum walks. \textit{Proceedings of the 33rd Annual ACM Symposium on Theory of Computing}, 37--49. doi:10.1145/380752.380757",
"konno2002":r"Konno, N. (2002). Quantum random walks in one dimension. \textit{Quantum Information Processing, 1}(5), 345--354. doi:10.1023/A:1023413713008",
"strauch2006":r"Strauch, F. W. (2006). Relativistic quantum walks. \textit{Physical Review A, 74}, 030301(R). doi:10.1103/PhysRevA.74.030301",
"bialynicki1994":r"Bia{\l}ynicki-Birula, I. (1994). Weyl, Dirac, and Maxwell equations on a lattice as unitary cellular automata. \textit{Physical Review D, 49}(12), 6920--6927. doi:10.1103/PhysRevD.49.6920",
"arrighi2014":r"Arrighi, P., Nesme, V., \& Forets, M. (2014). The Dirac equation as a quantum walk: Higher dimensions, observational convergence. \textit{Journal of Physics A, 47}, 465302. doi:10.1088/1751-8113/47/46/465302",
"venegas2012":r"Venegas-Andraca, S. E. (2012). Quantum walks: A comprehensive review. \textit{Quantum Information Processing, 11}, 1015--1106. doi:10.1007/s11128-012-0432-5",
"brun2003prl":r"Brun, T. A., Carteret, H. A., \& Ambainis, A. (2003). Quantum to classical transition for random walks. \textit{Physical Review Letters, 91}, 130602. doi:10.1103/PhysRevLett.91.130602",
"brun2003pra":r"Brun, T. A., Carteret, H. A., \& Ambainis, A. (2003). Quantum random walks with decoherent coins. \textit{Physical Review A, 67}, 032304. doi:10.1103/PhysRevA.67.032304",
"kendon2003":r"Kendon, V., \& Tregenna, B. (2003). Decoherence can be useful in quantum walks. \textit{Physical Review A, 67}, 042315. doi:10.1103/PhysRevA.67.042315",
"kendon2007":r"Kendon, V. (2007). Decoherence in quantum walks: A review. \textit{Mathematical Structures in Computer Science, 17}(6), 1169--1220. doi:10.1017/S0960129507006354",
"romanelli2005":r"Romanelli, A., Siri, R., Abal, G., Auyuanet, A., \& Donangelo, R. (2005). Decoherence in the quantum walk on the line. \textit{Physica A, 347}, 137--152. doi:10.1016/j.physa.2004.08.070",
"schreiber2011":r"Schreiber, A., Cassemiro, K. N., Poto\v{c}ek, V., G\'abris, A., Jex, I., \& Silberhorn, C. (2011). Decoherence and disorder in quantum walks: From ballistic spread to localization. \textit{Physical Review Letters, 106}, 180403. doi:10.1103/PhysRevLett.106.180403",
"karski2009":r"Karski, M., F\"orster, L., Choi, J.-M., Steffen, A., Alt, W., Meschede, D., \& Widera, A. (2009). Quantum walk in position space with single optically trapped atoms. \textit{Science, 325}(5937), 174--177. doi:10.1126/science.1174436",
"strang1968":r"Strang, G. (1968). On the construction and comparison of difference schemes. \textit{SIAM Journal on Numerical Analysis, 5}(3), 506--517. doi:10.1137/0705041",
"suzuki1990":r"Suzuki, M. (1990). Fractal decomposition of exponential operators with applications to many-body theories and Monte Carlo simulations. \textit{Physics Letters A, 146}(6), 319--323. doi:10.1016/0375-9601(90)90962-N",
"hairer2006":r"Hairer, E., Lubich, C., \& Wanner, G. (2006). \textit{Geometric Numerical Integration: Structure-Preserving Algorithms for Ordinary Differential Equations} (2nd ed.). Springer. doi:10.1007/3-540-30666-8",
"kerstan2026":r"Kerstan, S. F., \& Hegemann, N. (2026). Palindromic Dirac walks: Quantum circuits for atoms and molecules. arXiv:2612.37606.",
"nosek2018":r"Nosek, B. A., Ebersole, C. R., DeHaven, A. C., \& Mellor, D. T. (2018). The preregistration revolution. \textit{Proceedings of the National Academy of Sciences, 115}(11), 2600--2606. doi:10.1073/pnas.1708274114",
"baladi2026":r"Baladi, S. (2026). quantum-collapse: When does symmetry breaking cause a quantum walk to collapse to classical? Zenodo. doi:10.5281/zenodo.25736294",
}
files=sys.argv[1:]  # in build order, refs excluded
order=[]
pat=re.compile(r"\[(@[^\]]+)\]")
def repl_factory(num):
    def f(m):
        keys=[k.strip()[1:] for k in m.group(1).split(";")]
        ids=[]
        for k in keys:
            assert k in R,k
            if k not in num: num[k]=len(num)+1
            ids.append(num[k])
        ids=sorted(set(ids))
        # compress ranges
        out=[];i=0
        while i<len(ids):
            j=i
            while j+1<len(ids) and ids[j+1]==ids[j]+1: j+=1
            out.append(str(ids[i]) if i==j else (f"{ids[i]}, {ids[j]}" if j==i+1 else f"{ids[i]}--{ids[j]}"))
            i=j+1
        return "["+", ".join(out)+"]"
    return f
num={}
for f in files:
    t=open(f).read()
    # handle the odd ", [@..]" case: join adjacent
    t=pat.sub(repl_factory(num),t)
    open(f,"w").write(t)
assert len(num)==len(R),(set(R)-set(num))
inv=sorted(num.items(),key=lambda kv:kv[1])
with open("mdw/refs.md","w") as o:
    o.write("# References {-}\n\n```{=latex}\n\\begingroup\\small\n")
    for k,n in inv: o.write("\\refitem{[%d] %s}\n"%(n,R[k]))
    o.write("\\endgroup\n```\n")
print(len(num))
