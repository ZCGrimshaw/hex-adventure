from core import *
PX=4.4
# grass-like regions use the approved ground; everything else gets its own top
def island(top,lipm,sidem=None,hole=None,water=None,rim=None,front=RK):
    newg(); a=ring(0,0,.965,0); e=ring(0,0,.985,-.05); c=ring(0,0,.98,-.17)
    if hole:
        i=ring(0,0,.76,0,.035); obj(a+i,wall,top,g='t'); k=ring(0,0,.66,-.2,.03); obj(i+k,wall,rim or SAND,g='r'); obj(ring(0,0,.74,-.095),[tuple(range(6))],water,g='w')
    else: obj(a,[tuple(range(6))],top,g='t')
    obj(a+e,wall,lipm,g='l'); obj(e+c,wall,lipm,g='l'); d=ring(0,0,.945,-.16); f=ring(0,0,.76,-.62,.05); h=ring(0,0,.26,-1.02,.1); sm=sidem or DI; obj(d+f,wall,sm,g='s'); obj(f+h,wall,sm,g='s')
    for k in range(30): i=random.choice((3,4,5)); u=random.random(); w=random.uniform(.05,.98); p=V(d[i]).lerp(V(d[(i+1)%6]),u).lerp(V(f[i]).lerp(V(f[(i+1)%6]),u),w); ico(*p,random.uniform(.03,.11),front,2,.22)
def pave(ms,n=9,jit=.14,th=.05,gap=.012,z=.012,rough=.12):   # irregular flagstones by relaxed voronoi cells clipped to the hex
    pts=[]; s=1.9/n
    for i in range(-n,n+1):
        for j in range(-n,n+1): pts.append(V(((i+(j%2)*.5)*s+random.uniform(-jit,jit)*s*2,j*s*.88+random.uniform(-jit,jit)*s*2)))
    HX=[V((math.cos(math.pi/3*i),math.sin(math.pi/3*i)))*.95 for i in range(6)]
    def clip(P,q,nv):
        o=[]
        for i in range(len(P)):
            a,b=P[i],P[(i+1)%len(P)]; da,db=(a-q).dot(nv),(b-q).dot(nv)
            if da<=0: o.append(a)
            if da*db<0: o.append(a.lerp(b,da/(da-db)))
        return o
    for c in pts:
        if c.length>1.1: continue
        P=[V(h) for h in HX]
        for d in pts:
            if d is c or (d-c).length>s*3: continue
            P=clip(P,(c+d)/2-(d-c).normalized()*gap,(d-c))
            if len(P)<3: break
        if len(P)>=3:
            A=abs(sum(P[i].x*P[(i+1)%len(P)].y-P[(i+1)%len(P)].x*P[i].y for i in range(len(P)))/2)
            if A>s*s*.12: poly([(p.x,p.y) for p in P],z+random.uniform(0,rough*.12),random.choice(ms),th,g='p')
def scat(m,n,r0,r1,flat=.6): [ico(*inh(1,.92),.01,random.uniform(r0,r1),m,2,.25,(1,1,flat)) for _ in range(n)]
def flowers(bi,n):
    for i in range(n): x,y=inh(1,.86); ico(x,y,.09,.024,random.choice(FL),1,0,g='fl')
def grass(bi,v): tile(bi,0,0,dens={'m':760,'a':760,'s':900}[bi],bh=.115); (scat(RK,(0,3,1,2)[v],.03,.07),flowers(bi,(3,0,7,2)[v]) if bi!='s' else scat(SN,5,.06,.13,.4))
def tufts(bi,n,h=.13): blades(bi,[(*inh(1,.93),0) for _ in range(n)],h)
def spring(dry):
    island(RK if dry else B['m']['top'],LIP['m'],hole=1,water=(SOILT if dry else mk('spw','#2a98c8','#7ae0f0',scale=2,rough=.05,em=.35,bump=.1,bs=6)),rim=RK); tufts('m',260 if not dry else 90)
    for i in range(15): a=i/15*6.283; ico(.76*math.cos(a),.70*math.sin(a),.02,random.uniform(.07,.12),RK,2,.22,(1,1,.8))
def water(m,rim,bi='m',lily=0):
    island(B[bi]['top'],LIP[bi],hole=1,water=m,rim=rim); pts=[]
    while len(pts)<330:
        x,y=inh(1,.96)
        if math.hypot(x,y/.92)>.77: pts.append((x,y,0))
    blades(bi,pts,.13)
    for i in range(12): a=random.random()*6.283; ico(.75*math.cos(a),.68*math.sin(a),-.03,random.uniform(.035,.08),RK,2,.22)
def chasm(cave):
    top=CAV if cave else B['m']['top']; lp=CAV if cave else LIP['m']; 
    for s in(-1,1):   # two halves with a jagged gap that runs front to back
        ys=[.835-.167*i for i in range(11)]; J=[(.19+.05*math.sin(i*2.1+s)+random.uniform(-.03,.03)) for i in range(11)]; W2=[.04*math.sin(i*1.3) for i in range(11)]
        P=[(s*J[i]+W2[i],ys[i]) for i in range(11)]+[(s*.4825,-.835),(s*.965,0),(s*.4825,.835)]
        n=len(P); a=[(x,y,0) for x,y in P]; b=[(x*1.0,y,-.17) for x,y in P]; c=[(x*.9+s*.03,y*.86,-.62) for x,y in P]; d=[(x*.55+s*.1,y*.4,-1.0) for x,y in P]; sd=lambda m0,m1:[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]
        obj(a,[tuple(range(n))],top,g='t'); obj(a+b,sd(0,1),lp if cave else DI,g='l'); obj(b+c,sd(0,1),CAV if cave else DI,g='s'); obj(c+d,sd(0,1),CAV if cave else DI,g='s')
        for i in range(34): j=random.randrange(10); y=ys[j]+random.uniform(-.1,.1); ico(s*(J[j]+.0)+W2[j]+s*random.uniform(-.02,.04),max(-.8,min(.8,y)),random.uniform(-.5,-.01),random.uniform(.03,.08),CAV if cave else RK,2,.25)
        for i in range(14): x=s*random.uniform(.25,.9); ico(x,-.835*min(1,(.965-abs(x))/.4825)*.95,random.uniform(-.55,-.12),random.uniform(.03,.09),CAV if cave else RK,2,.25)
    if not cave:
        pts=[]
        while len(pts)<380:
            x,y=inh(1,.96)
            if abs(x)>.27: pts.append((x,y,0))
        blades('m',pts,.115)
T={}
for bi,n in(('m',4),('a',3),('s',3)):
    for v in range(n): T[f'T_grass{"" if bi=="m" else bi}_{v}']=lambda bi=bi,v=v: grass(bi,v)
for v in range(2):
    T[f'T_dirt_{v}']=lambda: (island(SOILT,DI),scat(RK,14,.02,.07),tufts('m',40))
    T[f'T_bog_{v}']=lambda: (island(MUD,MUD,hole=1,water=BOGW,rim=MUD),tufts('a',70,.2),tufts('m',60,.16),[con(x,y,-.05,.03,.015,random.uniform(.15,.3),BK,7) for x,y in(inh(1,.8) for _ in range(4))])
    T[f'T_dirtroad_{v}']=lambda: (island(SOILT,RK),scat(RK,46,.02,.06,.4))
    T[f'T_sandroad_{v}']=lambda: (island(SAND,RK),pave(SAN,8))
    T[f'T_slateroad_{v}']=lambda: (island(CAV,RK),pave(SLA,7))
    T[f'T_cobble_{v}']=lambda: (island(SOILT,RK),pave(COB,10,.17,.06,.016))
    T[f'T_burnt_{v}']=lambda: (island(BUR,BUR,BUR),scat(BUR,22,.03,.09),scat(EMB2,9,.01,.02),[con(x,y,0,.012,.003,.12,BK,5) for x,y in(inh(1,.85) for _ in range(12))])
    T[f'T_ice_{v}']=lambda: (island(IC,SN,mk('ices','#5a88a8','#a8d0e4',scale=2,rough=.2),front=IC),[ico(*inh(1,.85),0,random.uniform(.08,.2),SN,3,.2,(1.3,1,.2)) for _ in range(7)],[ico(*V(p).lerp(V(q),random.random()),-.03,.075,SN,3,.2,(1.4,1.4,.5)) for p,q in[((.9*math.cos(i*math.pi/3),.9*math.sin(i*math.pi/3)),(.9*math.cos((i+1)*math.pi/3),.9*math.sin((i+1)*math.pi/3))) for i in range(6)] for _ in range(2)])
    T[f'T_marble_{v}']=lambda: (island(MAR[1],MAR[0],LAV,front=LAV),pave(MAR,5,.0,.05,.008,rough=0))
    T[f'T_obsid_{v}']=lambda: (island(OBS,OBS,OBS,front=OBS),pave([OBS],6,.2,.07,.022,rough=.3),scat(OBS,12,.03,.1,1),scat(EMR,5,.008,.014))
    T[f'T_crys_{v}']=lambda: (island(CRYM[2],CRYM[0],CRYM[2],front=PU),pave(CRYM,7,.2,.08,.012,rough=.5),[con(x,y,0,.02,.004,random.uniform(.06,.16),PU,6,(random.uniform(-.3,.3),random.uniform(-.3,.3),0)) for x,y in(inh(1,.88) for _ in range(12))])
for v in range(3):
    T[f'T_stone_{v}']=lambda: (island(RK,RK),pave([RK,COB[1],RK],6,.2,.09,.02,rough=.4),scat(RK,8,.03,.08),tufts('m',90,.09),scat(GMOSS,6,.05,.12,.25))
    T[f'T_cave_{v}']=lambda: (island(CAV,CAV,CAV,front=CAV),pave([CAV],6,.2,.08,.012,rough=.35),scat(CAV,18,.03,.09))
T['T_water_0']=lambda: water(WA,SAND); T['T_deep_0']=lambda: water(mk('dpw','#0c2c48','#174a6c',scale=2,rough=.05,bump=.1,bs=5),RK); T['T_spring_0']=lambda: spring(0); T['T_springdry_0']=lambda: spring(1)
T['T_cpool_0']=lambda: (island(CAV,CAV,CAV,hole=1,water=mk('cpw','#0c3a44','#1c7078',scale=2,rough=.05,em=.25,bump=.1),rim=CAV,front=CAV),[ico(.76*math.cos(a),.7*math.sin(a),0,random.uniform(.05,.11),CAV,2,.25) for a in[i/14*6.28 for i in range(14)]])
T['T_chasm_grass']=lambda: chasm(0); T['T_chasm_cave']=lambda: chasm(1)
if __name__=='__main__':
    only=ARGV[1:]; t0=time.time(); n=0; view(76,70,38,26,PX)
    for i,(k,f) in enumerate(T.items()):
        if only and not any(k.startswith(o) for o in only): continue
        random.seed(i*13+5); clear(); f(); shoot(k,40); n+=1
    log_(f'TILES {n} {time.time()-t0:.0f}s')
