# every picture is its own small file, unpacked only when the game needs it (no giant sheets to hold in a phone's memory)
exec(open('pack.py').read().split("def pack(L,W=2048")[0]); import base64,shutil
OUT='pk2'; shutil.rmtree(OUT,ignore_errors=True); os.makedirs(OUT); S={}; BL=[]
def add(n,im,meta,q):
    ok,b=cv2.imencode('.webp',im,[cv2.IMWRITE_WEBP_QUALITY,q]); S[n]=[len(BL),im.shape[1],im.shape[0]]+[round(float(v),3) for v in meta]; BL.append(b.tobytes())
def square(c,m=.03):
    h,w=c.shape[:2]; s=int(max(h,w)*(1+2*m)); o=np.zeros((s,s,4),np.uint8); y,x=(s-h)//2,(s-w)//2; o[y:y+h,x:x+w]=c; return o
import re
FAST=lambda n: bool(re.search(r'^H_b[qtcrovkd]\d?_|^M_.*_[wnrxy]$|^U_.*_b[qt]\d$|^U_.*_bw$',n))
for n,c,m in items:
    if n[0] in'IG':
        if n in('G_ring','G_ringg'): im=rd(f'raw/{n}.png'); c=np.dstack([grade(im[:,:,:3]),im[:,:,3]])
        else: c=square(c)
        add(n,c,[0,0,1,0,0],88)
    else: add(n,c,m,78 if FAST(n) else 86)
for n,d,m in dep: add(n,cv2.cvtColor((d//2*2+1) if FAST(n) else d,cv2.COLOR_GRAY2BGR),m,101)
# painted battle scenes
src=open('pack.py').read(); src=src[src.index("def fbm("):src.index("var={}")]; sheets=[]; spr={}; os.makedirs('pk2',exist_ok=True)
exec(src)
for n,v in spr.items():
    if n.startswith('B_'): b=open(sheets[v[0]],'rb').read(); S[n]=[len(BL),v[3],v[4],0,0,7,0,0]; BL.append(b)
V={}
for n in S:
    if n[0]=='T' and n.rsplit('_',1)[1].isdigit(): k=n[2:].rsplit('_',1)[0]; V[k]=V.get(k,0)+1
# interface kit
K={}
for f in sorted(glob.glob('raw/K_*.png')):
    n=os.path.basename(f)[2:-4]; im=rd(f); c=np.dstack([grade(im[:,:,:3],1.12,1.04),im[:,:,3]])
    if n.startswith('t_'):   # make the cloth, wood and paper repeat without a visible seam
        c=c[:,:,:3].astype(np.float32); H,W=c.shape[:2]; r=np.roll(c,(H//2,W//2),(0,1)); y=np.abs(np.linspace(-1,1,H))[:,None]; x=np.abs(np.linspace(-1,1,W))[None]; w=np.clip((np.maximum(x,y)-.45)/.45,0,1); w=(w*w*(3-2*w))[...,None]; c=c*(1-w)+r*w; m=cv2.GaussianBlur(c,(0,0),50); c=np.clip(c-m*.8+c.mean((0,1))*.8,0,255).astype(np.uint8); c=cv2.resize(c,(220,220),interpolation=cv2.INTER_AREA)
        if n=='t_felt': c=(c*.72).astype(np.uint8)
        if n=='t_wood': c=(c*.62).astype(np.uint8)
    ok,b=cv2.imencode('.webp',c,[cv2.IMWRITE_WEBP_QUALITY,88 if n!='title' else 90]); K[n]='data:image/webp;base64,'+base64.b64encode(b.tobytes()).decode()
z=cv2.imread('zc.webp',-1); z=cv2.resize(z,None,fx=300/z.shape[1],fy=300/z.shape[1],interpolation=cv2.INTER_AREA); ok,b=cv2.imencode('.webp',z,[cv2.IMWRITE_WEBP_QUALITY,88]); K['zc']='data:image/webp;base64,'+base64.b64encode(b.tobytes()).decode()
json.dump(dict(s=S,v=V,b=[base64.b64encode(b).decode() for b in BL]),open('pk2/data.json','w'),separators=(',',':')); json.dump(K,open('pk2/kit.json','w'))
print(len(S),'pictures',sum(map(len,BL))//1024,'KB; kit',sum(map(len,K.values()))//1024,'KB'); [os.remove(f) for f in glob.glob('pk2/*.webp')]
