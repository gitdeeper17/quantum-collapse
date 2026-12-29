import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, numpy as np
from matplotlib.patches import Rectangle
fig=plt.figure(figsize=(8.27,11.69));fig.patch.set_facecolor("#FFF4E6")
ax=fig.add_axes([0,0,1,1]);ax.set_xlim(0,8.27);ax.set_ylim(0,11.69);ax.axis("off")
cols=["#F0C79A","#E9A96B","#BFD9DE","#9CC3CC"]
def band(y):
    for i,c in enumerate(cols): ax.add_patch(Rectangle((0.6,y+i*0.09-0.18),7.07,0.06,fc=c,ec="none"))
band(11.1);band(0.4)
for x in np.arange(0.8,7.6,0.55):
    for y in np.arange(1.2,10.6,0.55): ax.plot(x,y,".",c="#F0DEC6",ms=1.6)
ax.add_patch(Rectangle((0.3,0.3),7.67,11.09,fc="none",ec="#9A4A12",lw=0.9))
ax.add_patch(Rectangle((0.34,0.34),7.59,11.01,fc="none",ec="#2F6F7E",lw=0.4))
fig.savefig("bg.png",dpi=110)
