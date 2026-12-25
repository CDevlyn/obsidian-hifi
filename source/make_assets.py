"""Makes the theme's two material tiles (brushed metal, wood) from noise, and subsets the fonts.
Nothing here is taken from a photo: the tiles are generated."""
import numpy as np, subprocess, sys, os
from PIL import Image
out=os.path.join(os.path.dirname(os.path.abspath(__file__)),'assets'); fonts=sys.argv[1]
rng=np.random.default_rng(80)
def smooth(a,n,axis):
    k=np.hanning(n+2)[1:-1]; k/=k.sum(); F=np.fft.fft(a,axis=axis); K=np.zeros(a.shape[axis]); K[:n]=k; K=np.roll(K,-(n//2))
    sh=[1,1]; sh[axis]=-1
    return np.real(np.fft.ifft(F*np.fft.fft(K).reshape(sh),axis=axis))
def norm(a): a=a-a.mean(); return a/a.std()
# brushed metal: vertical hairlines, neutral, carried in the alpha channel so it works on any colour
H,W=256,512
line=norm(np.tile(rng.normal(size=(1,W)),(H,1)))
a=line*.62+norm(smooth(rng.normal(size=(H,W)),201,0))*.62+norm(np.tile(smooth(rng.normal(size=(1,W)),21,1),(H,1)))*.3
a=np.clip(a*9,-26,26)
im=np.zeros((H,W,4),np.uint8); im[...,:3]=np.where(a[...,None]>0,255,0); im[...,3]=np.abs(a)
Image.fromarray(im).save(out+'/metal.webp',quality=55,method=6,alpha_quality=60)
# wood: straight grain, darker pores, slow wander. Grey; the theme colours it.
H,W=1024,128
y=np.arange(H)/H*2*np.pi; x=np.arange(W)
wander=6*np.sin(y)+3*np.sin(2*y+1.3)+1.5*np.sin(5*y+.4)
base=norm(smooth(rng.normal(size=(1,W)),7,1))[0]; broad=norm(smooth(rng.normal(size=(1,W)),31,1))[0]
g=np.zeros((H,W))
for j in range(H):
    s=(x+wander[j])%W; i0=np.floor(s).astype(int)%W; f=s-np.floor(s)
    g[j]=(base[i0]*(1-f)+base[(i0+1)%W]*f)*.55+(broad[i0]*(1-f)+broad[(i0+1)%W]*f)*.6
fine=norm(smooth(rng.normal(size=(H,W)),161,0))*.35
p=(rng.random((H,W))>.9975).astype(float); p=smooth(p,150,0)*90
v=np.clip(160+(g+fine)*24-np.clip(p,0,1.4)*34,40,240).astype(np.uint8)
Image.fromarray(v).save(out+'/wood.webp',quality=62,method=6)
U='U+0020-007E,U+00A0-017F,U+0192,U+0218-021B,U+02C6,U+02DA,U+02DC,U+2010-2015,U+2018-201E,U+2020-2022,U+2026,U+2030,U+2032,U+2033,U+2039,U+203A,U+2044,U+20AC,U+2122,U+2190-2193,U+2212,U+00D7'
subprocess.run(['fonttools','varLib.instancer',fonts+'/MonaSans-wdth-wght.ttf','wdth=100:125','wght=400:700','-o','/tmp/mona.ttf','-q'],check=True)
subprocess.run(['fonttools','varLib.instancer',fonts+'/SofiaSansExtraCondensed-wght.ttf','wght=500:700','-o','/tmp/sofia.ttf','-q'],check=True)
from fontTools.ttLib import TTFont
def rename(path,new):
    # the first font's licence reserves its name, so changed copies carry this theme's name instead
    f=TTFont(path)
    for r in list(f['name'].names):
        if r.nameID in(0,13,14): continue
        if r.nameID in(1,16): f['name'].setName(new,r.nameID,r.platformID,r.platEncID,r.langID)
        elif r.nameID==4: f['name'].setName(new,4,r.platformID,r.platEncID,r.langID)
        elif r.nameID in(3,6): f['name'].setName(new.replace(' ',''),r.nameID,r.platformID,r.platEncID,r.langID)
        elif r.nameID in(7,8,9,10,11,12,25): f['name'].removeNames(nameID=r.nameID)
    f.save(path)
rename('/tmp/mona.ttf','Superhet Sans'); rename('/tmp/sofia.ttf','Superhet Dial')
for n in('mona','sofia'):
    subprocess.run(['pyftsubset',f'/tmp/{n}.ttf','--unicodes='+U,'--flavor=woff2','--name-IDs=*','--layout-features=kern,liga,tnum,locl,mark,ccmp','--output-file='+out+'/'+{'mona':'sans','sofia':'dial'}[n]+'.woff2'],check=True)
