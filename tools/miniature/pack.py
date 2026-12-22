import cv2,glob,json,os,sys,numpy as np,base64
np.random.seed(4); OUT='pk'; os.makedirs(OUT,exist_ok=True)
def rd(f):
    i=cv2.imread(f,-1); return (i/257).astype(np.uint8) if i.dtype==np.uint16 else i
def grade(c,sat=1.20,con=1.08):
    a=c.astype(np.float32); a=((a/255-.5)*con+.515)*255; a=a*np.array([.95,1.0,1.045],np.float32); m=a.mean(-1,keepdims=True); return np.clip(m+(a-m)*sat,0,255).astype(np.uint8)
PX={'O':5,'T':4.4,'S':3.4}; exec(''.join(l for l in open('objs.py') if l.startswith('PX=')))
OM=json.load(open('ometa.json'))
ometa=lambda n:OM[n[2:]]
MM={}
for l in open('raw/mons.txt'): a=l.split(); MM['M_'+a[0]]=(float(a[3]),float(a[4]),float(a[6]))
HV={'m':(34,50,5),'b':(58,84,6)}
items=[]; dep=[]; back=[]
def crop(im,th=6):
    ys,xs=np.where(im[:,:,3]>th)
    if len(ys)==0: return None
    y0,y1,x0,x1=max(0,ys.min()-1),ys.max()+2,max(0,xs.min()-1),xs.max()+2; return x0,y0,im[y0:y1,x0:x1]
miss=[]
for f in sorted(glob.glob('raw/*.png')):
    n=os.path.basename(f)[:-4]
    if n.endswith('_z') or n.startswith('B_'): continue
    t=n[0]; im=rd(f)
    if t in'IG':
        if n=='G_ringfull': continue
        r=crop(im); 
        if r is None: miss.append(n); continue
        x0,y0,c=r; c=np.dstack([grade(c[:,:,:3]),c[:,:,3]]); s=im.shape[0]; items.append((n,c,[x0/s,y0/s,0,c.shape[1]/s,c.shape[0]/s])); continue
    if t=='T': ax,ay,px=38,26,4.4
    elif t=='O': w,h,ax,ay=ometa(n); px=5
    elif t=='S': ax,ay,px=60,34,3.4
    elif t=='M': ax,ay,px=MM[n]
    elif t in'HU': k='b' if n.split('_')[1 if t=='H' else 2][0]=='b' else 'm'; ax,ay,px=HV[k]
    if t=='S': im=cv2.GaussianBlur(im,(0,0),2.2); im=im.copy(); im[:,:,:3]=cv2.addWeighted(im[:,:,:3],.45,np.full_like(im[:,:,:3],250),.55,0)
    if t=='O':   # soft shadow must fade before the picture edge
        H,W=im.shape[:2]; a=im[:,:,3].astype(np.float32); xs=np.minimum(np.arange(W),np.arange(W)[::-1]); ys=np.minimum(np.arange(H),np.arange(H)[::-1]); e=np.minimum(xs[None],ys[:,None])/(9*5.); e=np.clip(e,0,1); e=e*e*(3-2*e); lum=im[:,:,:3].max(2); sh=(a<200)&(lum<70); im=im.copy(); X=np.abs((np.arange(W)[None]+.5)/5-ax); Yy=((np.arange(H)[:,None]+.5)/5-ay+(4 if w>=50 else 2))/.56; hx=np.maximum(np.abs(Yy)/.866,X+np.abs(Yy)*.577); f=np.clip((36-hx)/6,0,1); im[:,:,3]=np.where(sh,a*e*f,a).astype(np.uint8)
    r=crop(im); 
    if r is None: miss.append(n); continue
    x0,y0,c=r; ys,xs=np.where(c[:,:,3]>215); 
    if len(ys)==0: ys,xs=np.where(c[:,:,3]>60)
    A=ax*px-x0; Y=ay*px-y0; ph=(Y-ys.min())/px; pw=(xs.max()-xs.min())/px; g=c[:,:,:3] if t=='H' and not n.endswith(('body','band')) else grade(c[:,:,:3],1.2 if t!='S' else 1); g=g.copy(); 
    items.append((n,np.dstack([g,c[:,:,3]]),[A/px,Y/px,px,ph,pw]))
    if t=='H':
        if not os.path.exists(f[:-4]+'_z.png'): items.pop(); continue
        z=rd(f[:-4]+'_z.png'); z=z[y0:y0+c.shape[0],x0:x0+c.shape[1]]; m=(z[:,:,3]>128).astype(np.uint8); d=z[:,:,0].copy(); d[m==0]=0
        if d.size==0 or d.shape!=c.shape[:2]: print('BADZ',n,d.shape,c.shape,x0,y0); items.pop(); continue
        for _ in range(14):   # spread depth outwards so soft edges read a sensible value
            k=cv2.dilate(d,np.ones((3,3))); d=np.where(m==0,k,d); m=np.maximum(m,cv2.dilate(m,np.ones((3,3))))
        dep.append((n+'_z',d,[0,0,px,0,0]))
def pack(L,W=2048,Hm=4096):
    L=sorted(L,key=lambda q:-q[1].shape[0]); S=[]; cur=[]; x=y=rowh=0
    for it in L:
        h,w=it[1].shape[:2]
        if x+w+2>W: x=0; y+=rowh+2; rowh=0
        if y+h+2>Hm: S.append((cur,Hm)); cur=[]; x=y=rowh=0
        cur.append((it,x,y)); x+=w+2; rowh=max(rowh,h)
    S.append((cur,y+rowh)); return S
sheets=[]; spr={}
def emit(L,gray,name,q):
    for cur,H in pack(L):
        im=np.zeros((H,2048) if gray else (H,2048,4),np.uint8); i=len(sheets)
        for (n,c,m),x,y in cur: h,w=c.shape[:2]; im[y:y+h,x:x+w]=c; spr[n]=[i,x,y,w,h]+[round(float(v),3) for v in m]
        f=f'{OUT}/{name}{i}.webp'; cv2.imwrite(f,cv2.cvtColor(im,cv2.COLOR_GRAY2BGR) if gray else im,[cv2.IMWRITE_WEBP_QUALITY,q]); sheets.append(f)
grp={}
for it in items: grp.setdefault({'T':'world','O':'world','S':'world','M':'mons','U':'mons','H':'hero','I':'icons','G':'icons'}[it[0][0]],[]).append(it)
for g in('world','mons','hero','icons'): g in grp and emit(grp[g],0,g,86)
emit(dep,1,'depth',101)
def fbm(h,w,o=5,sx=5,sy=3):
    a=np.zeros((h,w),np.float32); t=0
    for k in range(o): n=np.random.rand(int(sy*2**k)+2,int(sx*2**k)+2).astype(np.float32); a+=cv2.resize(n,(w,h),interpolation=cv2.INTER_CUBIC)*.5**k; t+=.5**k
    return a/t
for f in sorted(glob.glob('raw/B_*.png')):
    n=os.path.basename(f)[:-4]; im=rd(f); H,W=im.shape[:2]; a=im[:,:,3:]/255.; v=np.linspace(0,1,H,dtype=np.float32)[:,None]; k=n[2:]
    if k in('cave','crys','hall','lair'): c0,c1=dict(cave=((26,18,16),(40,30,28)),crys=((60,30,24),(120,70,40)),hall=((40,36,44),(60,56,64)),lair=((40,12,24),(30,40,120)))[k]; sky=np.array(c0,np.float32)*(1-v[...,None])+np.array(c1,np.float32)*v[...,None]; sky=np.repeat(sky,W,1)
    else:
        u=np.clip(v*2.2,0,1); top,bot=((180,143,95),(196,216,236)) if k not in('burnt','bog') else ((92,80,96),(90,140,206)) if k=='burnt' else ((120,122,92),(150,190,184)); sky=np.array(top,np.float32)*(1-u[...,None])+np.array(bot,np.float32)*u[...,None]; q=np.clip(fbm(H,W)*3.2-1.45,0,1); s=np.clip(q-np.roll(q,10,0)*.5,0,1); q=cv2.GaussianBlur(q,(0,0),4)[...,None]*.8; sky=sky*(1-q)+np.array((234,244,252),np.float32)*(.84+.16*s[...,None])*q
    c=im[:,:,:3]*a+sky*(1-a); g=cv2.GaussianBlur(np.clip(c-190,0,255).astype(np.float32),(0,0),12); c=np.clip(c+g*.4,0,255).astype(np.uint8); c=grade(c).astype(np.float32); X=(np.arange(W)/W-.5)[None]; Y=(np.arange(H)/H-.5)[:,None]; c*=(1-.5*np.clip(np.hypot(X,Y*.9)-.34,0,1)**1.2)[...,None]
    i=len(sheets); fo=f'{OUT}/{n}.webp'; cv2.imwrite(fo,np.clip(c,0,255).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,84]); sheets.append(fo); spr[n]=[i,0,0,W,H,0,0,7,0,0]
var={}
for n in spr:
    if n[0]=='T' and n.rsplit('_',1)[1].isdigit(): k=n[2:].rsplit('_',1)[0]; var[k]=var.get(k,0)+1
json.dump(dict(s=spr,v=var,files=sheets),open(OUT+'/meta.json','w'),separators=(',',':'))
print('sprites',len(spr),'missing',miss,'files',[(os.path.basename(f),os.path.getsize(f)//1024) for f in sheets],'total KB',sum(os.path.getsize(f) for f in sheets)//1024)
