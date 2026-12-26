"""Draws the five newer woods into assets/: oak, maple, cherry, black ash and ebony. Needs numpy and Pillow. Nothing is taken from a photo."""
import os
import numpy as np; from PIL import Image
rng=np.random.default_rng(71)
def smooth(a,n,axis):
    k=np.hanning(n+2)[1:-1]; k/=k.sum(); F=np.fft.fft(a,axis=axis); K=np.zeros(a.shape[axis]); K[:n]=k; K=np.roll(K,-(n//2)); sh=[1,1]; sh[axis]=-1
    return np.real(np.fft.ifft(F*np.fft.fft(K).reshape(sh),axis=axis))
norm=lambda a:(a-a.mean())/a.std()
H,W=1024,128; y=np.arange(H)/H*2*np.pi; x=np.arange(W)
def warp(row,w):
    g=np.zeros((H,W))
    for j in range(H):
        s=(x+w[j])%W; i0=np.floor(s).astype(int)%W; f=s-np.floor(s); g[j]=row[i0]*(1-f)+row[(i0+1)%W]*f
    return g
def cols(pal,g): # map 0..1 to palette
    pal=np.array([[int(p[i:i+2],16) for i in(1,3,5)] for p in pal],float); t=np.clip(g,0,1)*(len(pal)-1); i=np.minimum(t.astype(int),len(pal)-2); f=(t-i)[...,None]; return (pal[i]*(1-f)+pal[i+1]*f)
def pores(n,l,k): p=smooth((rng.random((H,W))>n).astype(float),l,0); return np.clip(p*k,0,1)
def save(n,a): Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(os.path.join(os.path.dirname(os.path.abspath(__file__)),'assets',f'{n}.webp'),quality=80,method=6)
r=lambda n:norm(smooth(rng.normal(size=(1,W)),n,1))[0]
fine=norm(smooth(rng.normal(size=(H,W)),121,0))
# oak: open pores, tall arches in the grain
w=10*np.sin(y)+3*np.sin(3*y+.7)
arch=np.zeros((H,W)); 
for j in range(H): arch[j]=np.sin((np.abs(x-64-w[j]*.6)**1.35)/3.1+4*np.sin(y[j])+2.2*np.cos(2*y[j]))
g=.55+.12*arch+.07*fine+.05*warp(r(5),w); a=cols(['#8f6636','#b98a4f','#cfa66a','#dfbd86'],g); a*=(1-.42*pores(.992,60,22))[...,None]; save('oak',a)
# maple: pale, close grain, slow shimmer across it
fig=norm(smooth(smooth(rng.normal(size=(H,W)),31,0),61,1)); g=.62+.07*warp(r(3),4*np.sin(y))+.05*fine+.09*fig; save('maple',cols(['#b98d58','#d9b685','#ecd2a8','#f5e3c4'],g))
# cherry: smooth, red brown, soft bands
g=.5+.16*warp(r(19),7*np.sin(y)+2*np.sin(3*y))+.07*warp(r(3),7*np.sin(y))+.06*fine; a=cols(['#5f2a17','#84401f','#a5582d','#bd7140'],g); a*=(1-.2*pores(.997,40,16))[...,None]; save('cherry',a)
# black ash: black stain, the open grain left visible
g=.24+.2*np.clip(warp(r(3),9*np.sin(y)+3*np.sin(2*y)),0,3)+.05*fine; a=cols(['#100f0e','#1d1b19','#3a3733','#59544d'],g); save('blackash',a)
# ebony: brown black with lighter stripes
g=.3+.24*warp(r(9),5*np.sin(y)+2*np.sin(4*y+1))+.05*fine; save('ebony',cols(['#120b08','#24160f','#4a2f1d','#7d5533'],g))
print('ok')
