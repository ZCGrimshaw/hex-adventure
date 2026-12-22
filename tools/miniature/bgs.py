import sys; _a=sys.argv[:]
exec(open('objs.py').read().split("if __name__=='__main__':")[0])
PXB=7
from mathutils import noise
def nz(x,y,s=1): return noise.noise(V((x*s,y*s,3.1)))
def ground(m,amp=.05,flat=1.0,x0=-3.6,x1=3.6,y0=-3.4,y1=3.25,path=None,pw=.55):
    nx_,ny_=90,84; vs=[]; 
    for j in range(ny_+1):
        for i in range(nx_+1):
            x=x0+(x1-x0)*i/nx_; y=y0+(y1-y0)*j/ny_; k=min(1,max(0,(y-1.6)/3)); vs.append((x,y,nz(x,y,1.1)*amp*(.4+k*3)+nz(x,y,4)*amp*.3+k*k*.12))
    obj(vs,[(j*(nx_+1)+i,j*(nx_+1)+i+1,(j+1)*(nx_+1)+i+1,(j+1)*(nx_+1)+i) for j in range(ny_) for i in range(nx_)],m,True,'g1')
    if path:
        N=120; w=lambda x,s:pw*(1+.28*nz(x,s*3,2.2)+.10*nz(x,s*5,8)); P=[(x0+(x1-x0)*i/N) for i in range(N+1)]; K=6; v2=[(x,path(x)+(-w(x,-1)+(w(x,-1)+w(x,1))*j/K),0) for j in range(K+1) for x in P]; v2=[(x,y,gz(x,y,amp)+.012-(.012 if n<N+1 or n>=K*(N+1) else 0)) for n,(x,y,_) in enumerate(v2)]; obj(v2,[(j*(N+1)+i,j*(N+1)+i+1,(j+1)*(N+1)+i+1,(j+1)*(N+1)+i) for j in range(K) for i in range(N)],DI,True,'g2')
    [ico(random.uniform(x0,x1),y1+.05,random.uniform(-.45,-.05),random.uniform(.12,.3),RK if m is not CAV and m is not OBS else m,2,.3,sm=False) for _ in range(40)]
def gz(x,y,amp=.05): k=min(1,max(0,(y-1.6)/3)); return nz(x,y,1.1)*amp*(.4+k*3)+nz(x,y,4)*amp*.3+k*k*.12
pth=lambda x:-.15+.18*math.sin(x*1.1)
def meadow(bi,trees=True):
    ground(B[bi]['top'],path=pth); newg(); P=[]
    for _ in range(9500):
        x=random.uniform(-2.9,2.9); y=-3+random.random()*6.2; 
        if abs(y-pth(x))<.55*(1+.35*nz(x,y,3)) and random.random()<.97: continue
        P.append((x,y,gz(x,y)))
    blades(bi,P,.085 if bi!='s' else .06)
    [ico(x,y,gz(x,y),random.uniform(.03,.09),RK,2,.3,sm=False) for x,y in((random.uniform(-2.6,2.6),pth(0)+random.choice((-1,1))*random.uniform(.5,.75)) for _ in range(26))]
    if bi!='s': [ico(x,y,gz(x,y)+.05,.019,FL[random.randrange(3)],1,0) for x,y in((random.uniform(-2.6,2.6),random.uniform(-2.8,2.8)) for _ in range(90)) if abs(y-pth(x))>.75]
    T=((-2.35,2.3,1.5),(-1.45,3.3,1.55),(-.6,4.4,1.5),(.35,3.7,1.35),(1.2,4.5,1.6),(1.9,3.0,1.5),(2.6,2.0,1.35),(-2.0,4.6,1.7),(2.4,4.8,1.7),(.75,5.6,1.7),(-1.2,5.6,1.7))
    for i,(x,y,s) in enumerate(T): y=1.75+(y-1.75)*.34; s*=.56; (pine if bi=='s' or i%3==1 else oak)(bi,x,y,gz(x,y)-.02,s*(1.0 if bi!='s' else 1.05))
    [bushu2(bi,x,y,s) for x,y,s in((-1.9,1.5,.9),(1.55,1.7,.8),(-.2,2.5,.9),(-2.5,-1.9,1.0),(2.5,-2.2,1.1))]
def bushu2(bi,x0,y0,s):
    newg(); L=B[bi]['leaf']; P=[]
    for dx,dy,dz,r in((-.18,.05,.15,.21),(.18,.06,.16,.22),(0,-.05,.18,.23),(0,.16,.25,.22)):
        c=V((x0+dx*s,y0+dy*s,gz(x0,y0)+dz*s)); ico(*c,r*.74*s,L[1],3,.2,g='b')
        for i in range(420): q=V((random.gauss(0,1),random.gauss(0,1),abs(random.gauss(0,1)))).normalized(); P.append((c+q*r*s*random.uniform(.8,1.1),q))
    cards(P,L,.034*s,'b')
def rocksback(m,ys=(2.4,5),n=26,s=(.4,.95),mm=None): [ico(random.uniform(-3,3),random.uniform(*ys),random.uniform(-.1,.35),random.uniform(*s),m,3,.32,(1,1,random.uniform(.9,1.5)),sm=False) for _ in range(n)]
def scat(m,n,s=(.03,.1),y=(-3,2.4),keep=lambda x,y:True): [ico(x,y_,gz(x,y_)+.01,random.uniform(*s),m,2,.3,sm=False) for x,y_ in((random.uniform(-2.7,2.7),random.uniform(*y)) for _ in range(n)) if keep(x,y_)]
def rock(): ground(COB[1] if 0 else RK,.08); newg(); scat(RK,150); rocksback(RK,(2.2,3.1),20,(.2,.5)); P=[(x,y,gz(x,y,.08)) for x,y in((random.uniform(-2.8,2.8),random.uniform(-3,3.2)) for _ in range(8000)) if nz(x,y,.9)>.12]; blades('m',P,.075); pine('m',-2.2,2.5,.1,.85); pine('m',2.1,2.7,.1,.9); pine('m',.4,2.9,.1,.7); pine('m',-1.2,2.9,.1,.65)
def bog():
    ground(MUD,.05); newg(); P=[(x,y,gz(x,y)) for x,y in((random.uniform(-2.8,2.8),random.uniform(-3,3.2)) for _ in range(9000)) if nz(x,y,.8)>-.02]; blades('m',P,.10); [con(x,y,gz(x,y)-.02+.045,r,r,.012,BOGW,26) for x,y,r in((-.3,-1.3,.7),(1.8,-1.9,.8),(-2.1,-.9,.6),(.4,1.6,.7),(2.0,1.2,.6),(-1.4,2.0,.7))]
    for x,y,s in((-2.2,2.6,1),(-.9,3.8,1.2),(1.0,3.4,1.1),(2.3,2.7,1),(.2,5,1.3),(-1.9,5,1.3),(2,5,1.3)): y=1.75+(y-1.75)*.36; s*=.62; newg(); b=V((x,y,0)); pts=[b,b+V((.08*s,0,.5*s)),b+V((-.05*s,0,.95*s)),b+V((.1*s,0,1.35*s))]; [ln(pts[i],pts[i+1],(.11-.028*i)*s,BK,(.08-.024*i)*s) for i in range(3)]; [ln(pts[1+i%2],pts[1+i%2]+V((sx*s*.42,.05,.38*s)),.04*s,BK,.008) for i,sx in enumerate((-1,1,.8,-.7))]; [ico(x+.15*math.cos(a),y+.15*math.sin(a),.02,.09,GMOSS,2,.3,(1.3,1.2,.5)) for a in(0,2,4)]
def burnt(): ground(BUR,.07); newg(); scat(BUR,130); rocksback(BUR,(2.2,3.1),18,(.2,.45)); [ico(x,y,gz(x,y),.03,EMO,1,.2) for x,y in((random.uniform(-2.7,2.7),random.uniform(-3,3)) for _ in range(60))]; [con(x,y,gz(x,y)+.02,r,r,.012,LAVA,22) for x,y,r in((-.2,-1.7,.45),(2,-1.4,.4),(-1.7,1.5,.4),(.9,1.9,.45))]; [(ln((x,y,0),(x+.05,y,1.0*s),.07*s,DRK,.02),ln((x+.02,y,.5*s),(x+.35*s,y,.9*s),.03*s,DRK,.006),ln((x+.03,y,.65*s),(x-.3*s,y,1.0*s),.03*s,DRK,.006)) for x,y,s in((-2.2,2.3,1.0),(-.8,2.8,.9),(1.1,2.6,.9),(2.3,2.4,1.1))]
def cave(cr=0):
    ground(CAV,.09,y1=6); newg(); scat(CAV,110); rocksback(CAV,(2.6,5),44,(.6,1.3)); [ico(random.uniform(-3.2,3.2),random.uniform(4,5.5),random.uniform(.8,3.2),random.uniform(.7,1.2),CAV,3,.34,sm=False) for _ in range(40)]
    for _ in range(14): x=random.uniform(-2.8,2.8); y=random.uniform(1.8,3.6); h=random.uniform(.4,1.3); con(x,y,-.03,h*.2,.01,h,CAV,9)
    for _ in range(16): x=random.uniform(-2.8,2.8); y=random.uniform(2.6,4); h=random.uniform(.4,1.0); con(x,y,2.75-h,.01,h*.22,h+.3,CAV,9)
    M_=CRB if cr else PU; C=(.35,.8,1) if cr else (.65,.4,1)
    for x,y,s in((-2.3,2.2,1.3),(-.9,3.1,1.1),(1.0,2.9,1.3),(2.4,2.3,1.5),(-2.5,-1.8,.8),(2.5,-2.0,.9),(.2,3.6,1.6))[:7 if cr else 5]:
        for dx,h,r,t in((0,.6,.10,0),(-.16,.40,.075,-.35),(.17,.44,.08,.36),(.05,.26,.05,.15)): con(x+dx*s,y,-.02,r*.8*s,r*s,h*.66*s,M_,6,(0,t,0)); con(x+dx*s+math.sin(t)*h*.64*s,y,h*.64*math.cos(t)*s-.02,r*s,.004,h*.36*s,M_,6,(0,t,0))
        light(x,y-.6,.5,34 if cr else 20,C,.2)
def paved(ms,amp=0):
    pts=[]; newg()
    for j in range(20):
        for i in range(17): s=.36; x=(i-8+(j%2)*.5)*s+random.uniform(-.02,.02); y=-3.2+j*.33; bxx(x,y,-.03+random.uniform(-.008,.008),(s*.93,.30,.09),random.choice(ms),(0,0,random.uniform(-.04,.04)),.02)
def town():
    ground(DI,.0); paved(COB); 
    for k,x,y,s,kw in(('store',-2.0,2.7,1.35,{}),('spellshop',-.75,3.7,1.3,dict(tower=1)),('inn',.6,3.1,1.35,dict(big=1)),('jeweler',2.1,2.7,1.35,{}),('red',-1.7,4.8,1.7,{}),('alchemist',1.6,4.9,1.7,{})): newg(); house(k,.36 if kw.get('tower') else .42,.32,.5 if kw.get('tower') else .38,x=x,y=1.9+(y-1.9)*.5,s=s*.66,**kw)
    newg(); barrel(-1.3,1.7,0,1.3); crate(1.35,1.8,0,1.4,.4); barrel(1.6,1.6,0,1.1); [(ln((x,1.5,0),(x,1.5,.95),.024,IRN),con(x,1.5,.95,.07,.085,.16,EMY,8),con(x,1.5,1.11,.11,.01,.09,IRN,8)) for x in(-2.45,.0,2.5)]; oak('m',-2.75,2.6,0,.8); oak('m',2.75,2.7,0,.8)
def hall():
    paved([LAV,COB[0]]); newg(); bxx(0,-.1,.025,(6.5,1.25,.02),CLOTHR,bev=.004); [bxx(0,-.1+s*.60,.03,(6.5,.05,.02),GOLD,bev=.004) for s in(-1,1)]; [[bxx((i-4.5+(j%2)*.5)*.66,4.0+random.uniform(-.02,.02),.15+j*.30,(.64,.3,.285),random.choice(COB[:2]),bev=.02) for i in range(11)] for j in range(11)]
    for x in(-2.35,-.8,.8,2.35): con(x,3.0,0,.26,.24,.2,LAV,16); con(x,3.0,.2,.17,.16,2.3,LAV,16); con(x,3.0,2.4,.17,.3,.25,LAV,16)
    for x in(-1.58,1.58): obj([(x-.32,3.78,2.6),(x+.32,3.78,2.6),(x+.32,3.78,1.05),(x,3.78,.75),(x-.32,3.78,1.05)],[(0,1,2,3,4)],PURP); con(x,3.74,1.8,.17,.17,.03,GOLD,20,(math.pi/2,0,0))
    for x in(-2.35,-.8,.8,2.35): bxx(x,2.78,1.35,(.07,.06,.2),IRN); ico(x,2.68,1.52,.07,EMO,2,.1); light(x,2.3,1.6,24,(1,.6,.25),.1)
    bxx(0,3.45,.08,(1.7,.8,.16),RK,bev=.02); bxx(0,3.5,.5,(.62,.5,.14),GOLD,bev=.03); bxx(0,3.68,1.05,(.62,.09,1.2),GOLD,bev=.05); bxx(0,3.62,1.0,(.44,.08,.9),CLOTHR,bev=.05); [bxx(s*.29,3.5,.68,(.08,.5,.08),GOLD,bev=.02) for s in(-1,1)]; [ico(s*.29,3.68,1.72,.07,GOLD,2,0) for s in(-1,1)]; con(0,3.68,1.62,.12,.0,.26,EMR,6)
def lair():
    ground(OBS,.10,y1=6); newg(); scat(OBS,110); [con(x,y,gz(x,y,.1)+.02,r,r,.012,LAVA,24) for x,y,r in((-.1,-1.6,.5),(2.1,-1.7,.5),(-2.2,1.2,.5),(.6,1.9,.6),(-.9,2.6,.5))]; [light(x,y,.35,22,(1,.4,.1),.15) for x,y in((-.1,-1.6),(-2.2,1.2),(.6,1.9),(2.1,2.2))]
    for _ in range(44): x=random.uniform(-3,3); y=random.uniform(2.2,5); h=random.uniform(.7,2.4); con(x,y,-.05,h*.16,.01,h,OBS,5,(random.uniform(-.1,.1),-x*.09,random.random()))
    skull(-1.5,1.4,.05,2.2); skull(1.7,1.5,.05,1.7); [bonel((x,-2+.3*i,.06),(x+.4,-2.1+.3*i,.06),1.5) for i,x in enumerate((-2.2,1.0))]
BG=dict(meadow=lambda:meadow('m'),autumn=lambda:meadow('a'),snow=lambda:meadow('s'),rock=rock,bog=bog,burnt=burnt,cave=cave,crys=lambda:cave(1),town=town,hall=hall,lair=lair)
if __name__=='__main__':
    t0=time.time(); W0=sc.world.node_tree.nodes.get('Background'); st0=W0.inputs[1].default_value if W0 else 0; SUN=[(o.data,o.data.energy) for o in sc.objects if o.type=='LIGHT']
    for i,(k,f) in enumerate(BG.items()):
        if _a[1:] and k not in _a[1:]: continue
        random.seed(40+i); clear(); catcher(False); ins=k in('cave','crys','hall','lair'); d={'cave':.42,'crys':.40,'hall':.6,'lair':.45}.get(k,1)
        for l,e in SUN: l.energy=e*d
        if W0: W0.inputs[1].default_value=st0*d
        f(); view(160,84,80,62,PXB,math.radians(13)); shoot('B_'+k,64); log_(f'BG {k} {time.time()-t0:.0f}s')
