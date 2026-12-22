exec(open('mons.py').read().split("if __name__=='__main__':")[0])
import mposes
i0=mposes.i0
def wk4(k): return mposes.wk(k,4)
hready=poses.P(poses.h0,hR=(.12,-.46,.86),wd=(-.36,-.36,.86),wn=(1,0,.2),hL=(.34,.28,.98))
POSE={'i':(poses.P(i0,hR=(.14,-.44,.80),wd=(-.36,-.36,.86),wn=(1,0,0),hL=(.14,.38,.88)),'m'),**{f'w{k}':(poses.P(wk4(k),wd=(-.34,-.36,.86),wn=(1,0,0)),'m') for k in range(4)},'bi':(hready,'b'),'bw':(poses.hw,'b'),'bs':(poses.hs,'b'),'bb':(poses.hb,'b'),'bh':(poses.hhit,'b')}
_L=poses.L; _P=poses.P; hw,hs,hf,hh=poses.hw,poses.hs,poses.hf,poses.hhit
hq1=_P(_L(hready,hw,.5),hR=(-.10,-.44,1.14),wd=(-.60,-.24,.76)); hq2=_P(_L(hw,hs,.34),hR=(.10,-.34,1.60),wd=(-.22,-.08,.97),wn=(1,0,0)); hq3=_P(_L(hw,hs,.72),hR=(.68,-.20,1.40),wd=(.74,-.08,.67),wn=(1,0,0))
hq4=_P(hf,wn=(-.4,-.1,-1)); hq5=_P(_L(hf,hready,.5),hR=(.50,-.26,.62),wd=(.86,-.16,.20),wn=(0,-.1,-1))
hs=poses.hs
ht0=_P(_L(hready,hw,.45),tw=-.50,hR=(-.06,-.46,.96),wd=(.42,-.30,.86)); ht1=_P(hw,pel=(-.10,0,.63),ch=(-.11,0,.96),hd=(-.02,0,1.34),tw=-.75,hR=(-.28,-.42,1.04),wd=(.98,-.04,.10),hL=(.34,.20,1.02))
ht3=_P(hs,pel=(.27,0,.58),ch=(.46,0,.93),hd=(.58,0,1.29),tw=.55,hR=(1.00,-.10,1.10),wd=(1,-.02,.02)); ht2=_P(_L(ht1,ht3,.55),hR=(.42,-.28,1.08),wd=(1,-.03,.06)); ht4=_P(_L(ht3,hready,.5),hR=(.46,-.34,.98),wd=(.80,-.22,.52))
hx0=_P(poses.hc0,hR=(-.16,-.44,1.0),wd=(-.55,-.30,.75)); hx1=_P(_L(poses.hc0,poses.hc1,.45),hR=(.16,-.36,1.60),wd=(-.10,-.10,1)); hx2_=poses.hc1
hr_=_L(hh,hready,.55); hb1=_P(hready,pel=(-.04,0,.66),ch=(-.03,0,1.0),hd=(.03,0,1.38),tw=-.85,hy=.75,hL=(.62,.06,1.24),hR=(.04,-.28,1.22),fR=(-.34,-.18,.09),fL=(.30,.14,.09)); hb2=_P(hb1,hR=(-.16,-.44,1.20),ch=(-.05,0,1.0))
POSE.update({k:(v,'b') for k,v in dict(bq1=hq1,bq2=hq2,bq3=hq3,bq4=hq4,bq5=hq5,bt0=ht0,bt1=ht1,bt2=ht2,bt3=ht3,bt4=ht4,bc0=hx0,bc1=hx1,bc2=hx2_,br=hr_,bo0=hb1,bo1=hb2,bv=poses.hv,bk=poses.hk,bd=poses.hd).items()})
THR=('dagger','rapier','spear','halberd'); BOWP=('bo0','bo1')
def wok(pn,gn):   # which pictures a pose needs
    if gn=='bow': return pn in BOWP
    if pn in BOWP: return gn not in WK
    if gn in WK and pn[:2]=='bq': return gn not in THR
    if gn in WK and pn[:2]=='bt': return gn in THR
    return True
VW={'m':(74,66,34,50,5,math.asin(.56),33),'b':(132,104,58,84,6,math.radians(13),46)}   # w,h,ax,ay,px,pitch,height in game units
SKIN=mk('hskin','#d8946a','#f0b88e',scale=5,rough=.55,bump=.12,bs=20,sss=.12)
GREY=mk('hgrey','#8c8c8c','#b4b4b4',scale=7,rough=.34,metal=.85,bump=.12,bs=16); GREYD=mk('hgreyd','#5c5c5c','#747474',scale=7,rough=.4,metal=.8,bump=.12,bs=16); GCL=mk('hgcl','#8a8a8a','#b0b0b0',scale=8,rough=.9,bump=.5,bs=40)   # neutral: tinted in the game by the gear's colour
LTH=mk('hlth','#4a2a16','#6e4426',scale=9,rough=.7,bump=.5,bs=30); GLD=mk('hgld','#b07a1c','#eab83e',scale=8,rough=.3,metal=.9,bump=.1); EYEW=mk('heyw','#efe8dc','#fffaf0',rough=.3,bump=0); HAIR=mk('hhair','#3a1e10','#6a3c20',scale=14,rough=.6,bump=1,bs=40)
def rig(p):   # frames shared by body and gear
    p={k:v.copy() for k,v in p.items()}
    for k in('pel','ch','hd','hR','hL'): p[k].z*=1.05
    pel,ch,hd_=p['pel'],p['ch'],p['hd']; tw=p['tw'][0]; C=frame(ch-pel,tw); PP=frame(V((0,0,1)),tw*.4); Hh=rx(frame((hd_-ch)*.5+V((0,0,1)),tw*.5+p['hy'][0]),p['hp'][0]); hc=hd_-V((0,0,.17)); K=.80
    class R: pass
    r=R(); r.p=p; r.C=C; r.PP=PP; r.Hh=Hh; r.c=lambda x,y,z:ch+C@V((x,y,z)); r.pp=lambda x,y,z:pel+PP@V((x,y,z)); r.h=lambda x,y,z:hc+(hd_+Hh@V((x,y,z))-hc)*K; r.K=K; r.sh={}; r.el={}; r.ha={}; r.hip={}; r.kn={}; r.ft={}; r.fd={}
    for s,k in((-1,'R'),(1,'L')):
        r.sh[k]=r.c(-.01,s*.255,.09); r.el[k],r.ha[k]=ik(r.sh[k],p['h'+k],.27,.27,V((-.35,s*.5,-.8))); r.hip[k]=r.pp(0,s*.105,-.06); r.kn[k],r.ft[k]=ik(r.hip[k],p['f'+k],.335,.335,V((1,s*.12,.1))); r.fd[k]=V((1,s*.18,0)).normalized()
    return r
def body(f,r,o):   # the adventurer in his own clothes
    tun=o.get('tun',CM_('#2c58b8')); leg=o.get('leg',CM_('#2a2a44')); K=r.K; c,pp,h=r.c,r.pp,r.h
    t=f.q('tunic',tun,.016); cap(t,c(0,0,.02),r.p['pel']+V((0,0,.06)),.195,.16); sph(t,c(.03,0,.04),(.19,.24,.18),r.C)
    n=30; rows=[[pp((.175+.09*j/5+.012*math.sin(i*1.57+1)*j/5)*math.cos(i/n*6.283),(.175+.10*j/5+.012*math.sin(i*1.57)*j/5)*math.sin(i/n*6.283),.03-.055*j) for i in range(n+1)] for j in range(6)]; sheetm(f,'skirt',tun,rows)
    for s,k in((-1,'R'),(1,'L')):
        sh,el,ha=r.sh[k],r.el[k],r.ha[k]; cap(f.q('slv'+k,tun,.016),sh,el*.82+sh*.18,.100,.080); cone(f.q('cufs',CM_('#e8dcc0'),0),el*.9+sh*.1,el*.74+sh*.26,.088,.092,18); cap(f.q('arm'+k,SKIN,.014),el,ha,.062,.050); cone(f.q('brac',LTH,0),el*.55+ha*.45,el*.15+ha*.85,.076,.066,18); hg=f.q('hand'+k,SKIN,.012); sph(hg,ha,.068); fd_=(ha-el).normalized(); [cap(hg,ha+V((0,0,.045-.030*i))+fd_*.02,ha+V((0,0,.045-.030*i))+fd_*.065,.022,.019) for i in range(4)]
        hip,kn,ft,fd=r.hip[k],r.kn[k],r.ft[k],r.fd[k]; lg=f.q('leg'+k,leg,.016); cap(lg,hip,kn,.112,.086); cap(lg,kn,ft,.086,.076)
        if not o.get('noboot'): bt=f.q('boot'+k,o.get('bt',LTH),.016); cap(bt,kn*.36+ft*.64,ft,.094,.088); sph(bt,ft+fd*.07+V((0,0,-.012)),(.158,.088,.068),frame(V((0,0,1)),math.atan2(fd.y,fd.x))); cone(f.q('cuff',CM_('#9a6a3c'),0),kn*.40+ft*.60,kn*.28+ft*.72,.112,.108,18)
    cone(f.q('belt',LTH,0),pp(0,0,.05),pp(0,0,-.015),.188,.194,26); box(f.q('buck',GLD,0),pp(.195,0,.016),r.PP,(.016,.045,.038)); box(f.q('pch',LTH,.0),pp(.06,-.20,-.03),r.PP,(.05,.035,.055))
    cl=o.get('cape',CM_('#a8262c')); sc_=f.q('scarf',cl,.014); cap(sc_,c(.06,-.08,.19),c(.06,.08,.19),.068); cap(sc_,c(-.08,-.07,.19),c(-.08,.07,.19),.07); [cap(sc_,c(-.06,s*.11,.19),c(.05,s*.10,.19),.065) for s in(-1,1)]
    if not o.get('nocape'):
        cv=r.p['cape']; rows=[]; n=14; L=.62
        for j in range(9): t=j/8; base=c(-.13,0,.17)+V((cv.x*.75*t-.04*t,0,-L*t*(1-.35*min(1,abs(cv.x)*1.1)))); wd=.17+.13*t; rows.append([base+r.C@V((-.03*math.sin(i*1.35)*t-.06*(1-abs(2*i/n-1)**2),(2*i/n-1)*wd,0)) for i in range(n+1)])
        sheetm(f,'cape',cl,rows)
    face(f,r,o)
def face(f,r,o):
    h=r.h; K=r.K; Hh=r.Hh; e=lambda *a:tuple(x*K for x in a); g=f.q('head',o.get('skin',SKIN),.012); sph(g,h(0,0,.02),e(.200,.190,.210),Hh); sph(g,h(.075,0,-.09),e(.125,.120,.10),Hh); cap(g,h(.19,0,.01),h(.228,0,-.035),.030*K,.036*K); [sph(g,h(.12,s*.10,-.045),e(.08,.065,.06),Hh) for s in(-1,1)]; [sph(g,h(-.005,s*.198,-.02),e(.042,.03,.058),Hh) for s in(-1,1)]; cap(g,h(-.02,0,-.12),r.c(0,0,.12),.085,.09)
    for s in(-1,1): sph(f.q('eyew',EYEW,0),h(.170,s*.078,.024),e(.028,.036,.034),Hh); sph(f.q('eye',DRK,0),h(.192,s*.074,.022),e(.014,.021,.027),Hh); cap(f.q('brow',o.get('hair',HAIR),0),h(.188,s*.122,.082),h(.205,s*.040,.074),.017*K,.015*K)
    cap(f.q('mth',CM_('#7a3a30'),0),h(.190,-.034,-.108),h(.190,.034,-.108),.009*K)
    if o.get('bald'): return
    hr=f.q('hair',o.get('hair',HAIR),.012); sph(hr,h(-.055,0,.015),e(.198,.208,.205),Hh)
    for y,z,x in((-.17,-.12,-.03),(.17,-.12,-.03),(-.10,-.19,-.13),(.10,-.19,-.13),(0,-.21,-.15)): cap(hr,h(x,y*.95,.02),h(x-.03,y*1.06,z),.070*K,.030*K)
    if o.get('top'): [cap(hr,h(.02-.05*i,(i%3-1)*.09,.17),h(.12-.05*i,(i%3-1)*.11,.20),.07*K,.03*K) for i in range(6)]
def CM_(c): return cm(c,'cloth')
def G_band(f,r):
    K=r.K; h=r.h; e=lambda *a:tuple(x*K for x in a); m=CM_('#c0262e'); g=f.q('band',m,.012); sph(g,h(-.012,0,.095),e(.214,.214,.165),r.Hh); kn=h(-.215,.02,.07); sph(g,kn,.048); [cap(g,kn,kn+r.p['cape']*.40+V((0,s*.05,-.03)),.032,.018) for s in(-1,1)]; cone(f.q('bandr',CM_('#e8dcc0'),0),h(.010,0,.050),h(.006,0,.078),.215*K,.217*K,30)
def G_helm(f,r,t):
    K=r.K; h=r.h; e=lambda *a:tuple(x*K for x in a); g=f.q('helm',GREY if t>1 else GCL,.012)
    if t==1: sph(g,h(-.015,0,.07),e(.226,.226,.205),r.Hh); [cap(g,h(-.02,s*.20,.03),h(.02,s*.20,-.12),.058*K,.04*K) for s in(-1,1)]; cone(f.q('hr',LTH,0),h(.012,0,.045),h(.006,0,.085),.232*K,.232*K,30); [sph(f.q('rv',GLD,0),h(.232*math.cos(a),.232*math.sin(a),.065),.013) for a in[i/8*6.283 for i in range(8)]]; cap(f.q('hr',LTH,0),h(.20,0,.09),h(-.18,0,.24),.02*K,.02*K)
    else:
        sph(g,h(-.012,0,.085),e(.228,.228,.21),r.Hh); [sph(g,h(-.03,s*.195,-.03),e(.125,.045,.13),r.Hh) for s in(-1,1)]; sph(g,h(-.15,0,-.06),e(.10,.17,.13),r.Hh); cone(f.q('rim',GREYD if t==2 else GLD,0),h(.014,0,.045),h(.006,0,.085),.238*K,.236*K,32); box(f.q('nose',GREY if t==2 else GLD,0),h(.238,0,-.005),r.Hh,e(.012,.020,.075))
        if t==2: pl=f.q('plm',CM_('#b8262c'),.012); hornc(pl,[h(.02,0,.29),h(-.07,0,.42),h(-.20,0,.40),h(-.30,0,.24),h(-.33,0,.08)],.045,.022); sph(f.q('rv',GLD,0),h(.0,0,.295),.026)
        else:
            for s in(-1,1): [cap(f.q('wg',GLD,0),h(-.02-.02*i,s*(.225+.012*i),.08+.02*i),h(-.12-.05*i,s*(.36-.02*i),.40-.095*i),.024,.007) for i in range(4)]
            [cone(f.q('crst',GLD,0),h(.10-.075*i,0,.275-.018*abs(i-1)),h(.06-.075*i,0,.38-.03*abs(i-1)),.032*K,.004,6) for i in range(4)]; sph(f.q('gemh',EMB,0),h(.225,0,.115),.026)
def G_chest(f,r,t):
    c,pp=r.c,r.pp; g=f.q('cui',GREY if t>1 else GCL,.014); cap(g,c(.0,0,.02),r.p['pel']+V((0,0,.09)),.215,.178); sph(g,c(.035,0,.05),(.20,.245,.175),r.C); 
    if t>1: [sph(g,c(.10,s*.085,.05),(.125,.115,.115),r.C) for s in(-1,1)]
    cone(f.q('nk',GREYD if t==2 else GLD if t==3 else LTH,0),c(.0,0,.175),c(.0,0,.215),.125,.115,24)
    for s,k in((-1,'R'),(1,'L')):
        sh=r.sh[k]; pg=f.q('pld'+k,GREY if t>1 else GCL,.012); n=1 if t==1 else 3
        for i in range(n): sph(pg,sh+r.C@V((0,s*(.03+.035*i),.055-.060*i)),((.130,.105,.075) if t<3 else (.155,.125,.085)),r.C)
        if t>=2: sph(f.q('pr',GLD if t==3 else GREYD,0),sh+r.C@V((.0,s*.045,.135 if t==3 else .125)),.028)
        if t==3: cone(f.q('pr',GLD,0),sh+r.C@V((0,s*.09,.10)),sh+r.C@V((-.03,s*.22,.24)),.045,.004,10)
    m=GREY if t>1 else GCL   # hanging plates over the hips
    for i in range(7): a=(i-3)*.62; x,y=.205*math.cos(a),.215*math.sin(a); q0=pp(x,y,.02); q1=pp(x*1.30,y*1.30,-.17); R=r.PP@M.Rotation(a,3,'Z')@M.Rotation(-.30,3,'Y'); box(f.q('tas',m,0),(q0+q1)/2+(q0+q1-r.p['pel']*2).normalized()*.008,R,(.012,.068,.10))
    cone(f.q('blt2',LTH,0),pp(0,0,.075),pp(0,0,.005),.208,.216,26); box(f.q('bk2',GLD,0),pp(.215,0,.04),r.PP,(.016,.05,.042))
    if t==1: [cap(f.q('st',LTH,0),c(.215,-.05,.12-.07*i),c(.215,.05,.09-.07*i),.010) for i in range(4)]
    if t==2: cap(f.q('ln',GREYD,0),c(.222,0,.13),c(.205,0,-.16),.012)
    if t==3: sph(f.q('gemc',EMB,0),c(.232,0,.06),(.022,.045,.055),r.C); [cap(f.q('ln3',GLD,0),c(.215,s*.03,.02),c(.16,s*.17,.13),.013) for s in(-1,1)]; [cap(f.q('ln3',GLD,0),c(.215,s*.02,-.01),c(.20,s*.02,-.17),.011) for s in(-1,1)]
def G_legs(f,r,t):
    for s,k in((-1,'R'),(1,'L')):
        hip,kn,ft=r.hip[k],r.kn[k],r.ft[k]; m=GREY if t>1 else GCL; g=f.q('th'+k,m,.012); cap(g,hip*.80+kn*.20,hip*.16+kn*.84,.122,.100); cap(g,kn*.92+ft*.08,kn*.5+ft*.5,.100,.092); u=(V((1,s*.12,.1))).normalized(); sph(f.q('kn'+k,GREYD if t==1 else GREY,0),kn+u*.055,(.065,.075,.075)); t>1 and cone(f.q('kt',GLD,0),kn+u*.10,kn+u*.165,.032,.004,8)
def G_boots(f,r,t):
    for s,k in((-1,'R'),(1,'L')):
        kn,ft,fd=r.kn[k],r.ft[k],r.fd[k]; m=GREY if t>1 else GCL; R=frame(V((0,0,1)),math.atan2(fd.y,fd.x)); b=f.q('bt'+k,m,.013); cap(b,kn*.34+ft*.66,ft,.106,.098); sph(b,ft+fd*.075+V((0,0,-.008)),(.170,.098,.078),R); cone(f.q('bcf',GLD if t>1 else LTH,0),kn*.42+ft*.58,kn*.33+ft*.67,.122,.118,20); box(f.q('sole',DRK,0),ft+fd*.07+V((0,0,-.078)),R,(.15,.082,.012))
        if t>1: [cone(f.q('wng',GLD,0),ft+V((-.06,s*.085,.06+.035*i)),ft+V((-.20+.03*i,s*.17,.12+.06*i)),.026,.003,7) for i in range(3)]; [cap(f.q('bln',GREYD,0),ft+fd*(.10+.055*i)+R@V((0,-.07,.045-.022*i)),ft+fd*(.10+.055*i)+R@V((0,.07,.045-.022*i)),.012) for i in range(2)]
def G_shield(f,r,t):
    p=r.p; sn=p['sn'].normalized(); sp=r.ha['L']*.8+r.el['L']*.2+sn*.09; up_=V((0,0,1)); x=(up_-sn*up_.dot(sn)).normalized(); y=sn.cross(x)
    if t==1: cone(f.q('shw',WO,0),sp-sn*.02,sp+sn*.028,.245,.235,30); cone(f.q('shr',GREY,0),sp-sn*.03,sp+sn*.014,.275,.270,30); sph(f.q('shb',GREY,0),sp+sn*.028,.07); [cap(f.q('shc',GREY,0),sp+v*.235+sn*.028,sp-v*.235+sn*.028,.018) for v in(x,y)]; [sph(f.q('shn',GLD,0),sp+(x*math.cos(a)+y*math.sin(a))*.255+sn*.018,.014) for a in[i/10*6.283 for i in range(10)]]
    else:
        def kite(sc_,d0,d1,n,m):
            P=[]
            for i in range(25):
                a=i/24*6.283; X=math.cos(a); Y=math.sin(a); hx=.30*X if X>0 else .40*X; wy=.235*(abs(Y)**.75)*(1 if Y>0 else -1)*(1 if X>-.2 else 1-(-X-.2)*.45); P.append((hx*sc_,wy*sc_))
            P=P[:-1]; k=len(P); bul=lambda a,b:.05*(1-(b/.25)**2)*(1 if sc_>.3 else 1); vs=[sp+x*(a+.02)+y*b+sn*d0 for a,b in P]+[sp+x*(a+.02)+y*b+sn*(d1) for a,b in P]+[sp+x*.02+sn*(d1+.045)]; f.q(n,m,0).add(vs,[tuple(range(k))]+[(i,(i+1)%k,k+(i+1)%k,k+i) for i in range(k)]+[(k+i,k+(i+1)%k,2*k) for i in range(k)])
        kite(1.10,-.03,.004,'krim',GREYD if t==2 else GLD); kite(1.0,-.01,.022,'kf',GREY)
        if t==2: cap(f.q('kc',GLD,0),sp+x*.25+sn*.06,sp-x*.28+sn*.05,.016); cap(f.q('kc',GLD,0),sp+x*.08+y*.18+sn*.05,sp+x*.08-y*.18+sn*.05,.016); sph(f.q('kc',GLD,0),sp+x*.08+sn*.075,.036)
        else: sph(f.q('kg',EMB,0),sp+x*.07+sn*.075,.055); [cone(f.q('kc',GLD,0),sp+x*.07+(x*math.cos(a)+y*math.sin(a))*.06+sn*.065,sp+x*.07+(x*math.cos(a)*1.25+y*math.sin(a))*.17+sn*.045,.024,.004,6) for a in[i/8*6.283 for i in range(8)]]
WK=['sword','saber','dagger','rapier','gsword','club','axe','baxe','mace','flail','hammer','whammer','spear','halberd','scythe','staff','whip']
def G_weapon(f,r,wk):
    p=r.p; d=p['wd'].normalized(); ha=r.ha['R']; sd=p['wn']; sd=(sd-d*sd.dot(d)).normalized(); n=d.cross(sd); at=lambda z,o=0,q_=0:ha+d*z+sd*o+n*q_; g=lambda nm,m=GREY,v=0:f.q(nm,m,v); R=M((sd,n,d)).transposed()
    def slab(nm,m,out,th=.014,edge=.002):   # flat shape in the blade plane from (along, across) points, thin at the rim
        k=len(out); cz=sum(a for a,_ in out)/k; co=sum(b for _,b in out)/k; vs=[at(a,b,0) for a,b in out]+[at(cz+(a-cz)*.72,co+(b-co)*.72,th) for a,b in out]+[at(cz+(a-cz)*.72,co+(b-co)*.72,-th) for a,b in out]; g(nm,m).add(vs,[(i,(i+1)%k,k+(i+1)%k,k+i) for i in range(k)]+[(i,(i+1)%k,2*k+(i+1)%k,2*k+i) for i in range(k)]+[tuple(range(k,2*k)),tuple(range(2*k,3*k))])
    if wk in('sword','saber','dagger','rapier','gsword'):
        L={'sword':.74,'saber':.74,'dagger':.40,'rapier':.84,'gsword':1.04}[wk]; w={'sword':.060,'saber':.058,'dagger':.050,'rapier':.026,'gsword':.088}[wk]; gl=.10 if wk!='gsword' else .17; cap(g('grip',LTH),at(-gl),at(.09),.027); sph(g('gd',GLD),at(-gl-.02),.040)
        if wk=='rapier': [cap(g('gd',GLD),at(.10+.0*i,.11*math.cos(a),.11*math.sin(a)),at(-.05,.075*math.cos(a+.5),.075*math.sin(a+.5)),.009) for i,a in enumerate((0,1.57,3.14,4.71))]; cone(g('gd',GLD),at(.085),at(.11),.115,.085,20)
        else: gw=.13 if wk!='dagger' else .085; gw=.19 if wk=='gsword' else gw; cap(g('gd',GLD),at(.10,-gw),at(.10,gw),.024); [sph(g('gd',GLD),at(.10,s*gw),.032) for s in(-1,1)]
        b=g('bld_f'); o=.12; S_=14 if wk=='saber' else 1; bend=lambda t:(-.16*t*t if wk=='saber' else 0); st=[(i/12) for i in range(13)] if wk=='saber' else [0,.82,1]; vs=[]
        for t in st: ww=w*(1-.10*t) if t<.8 else w*.92*max(.03,(1-t)/.2 if t>.82 else 1); vs+=[at(o+L*t,ww+bend(t)),at(o+L*t,bend(t),.017),at(o+L*t,-ww+bend(t)),at(o+L*t,bend(t),-.017)]
        b.add(vs,[(a*4+i,a*4+(i+1)%4,a*4+4+(i+1)%4,a*4+4+i) for a in range(len(st)-1) for i in range(4)]); return
    if wk=='club': cl=g('clb',WO,.014); cap(cl,at(-.14),at(.25),.036,.055); cap(cl,at(.25),at(.62),.058,.105); [sph(cl,at(.35+.07*i,.07*math.cos(i*2.1),.07*math.sin(i*2.1)),.05) for i in range(4)]; [cone(g('spk'),at(.40+.08*(i%3),.08*math.cos(i*1.26),.08*math.sin(i*1.26)),at(.41+.08*(i%3),.17*math.cos(i*1.26),.17*math.sin(i*1.26)),.026,.003,8) for i in range(6)]; cone(g('ring'),at(.27),at(.31),.068,.072,18); return
    if wk=='whip':
        cap(g('grip',LTH),at(-.10),at(.20),.028,.022); sph(g('gd',GREY),at(-.11),.034); cone(g('gd',GREY),at(.12),at(.15),.034,.034,14); P0=[at(.20+.0*i) for i in range(1)]; pts=[at(.20)+V((.05*i+.10*math.sin(i*.55),-.05*math.cos(i*.7),.16*math.sin(i*.42)-.055*i)) for i in range(15)]; hornc(g('lash',LTH),pts,.022,.007); cone(g('tip'),pts[-1],pts[-1]+V((.05,0,-.03)),.018,.002,8); return
    L0,L1={'axe':(-.16,.56),'baxe':(-.28,.80),'mace':(-.14,.50),'flail':(-.14,.36),'hammer':(-.16,.54),'whammer':(-.30,.82),'spear':(-.52,1.00),'halberd':(-.52,1.02),'scythe':(-.50,.98),'staff':(-.60,.92)}[wk]
    cap(g('haft',WO),at(L0),at(L1),.026 if wk!='staff' else .030); cone(g('wrap',LTH),at(-.09),at(.09),.033,.033,14); sph(g('pom'),at(L0),.036)
    ax=lambda z,s,k=1:slab(f'ax{s}_f',GREY,[(z-.05*k,s*.02),(z-.17*k,s*.17*k),(z-.10*k,s*.215*k),(z,s*.23*k),(z+.10*k,s*.215*k),(z+.17*k,s*.17*k),(z+.05*k,s*.02)],.022)
    if wk=='axe': ax(L1-.09,1,1); box(g('hd'),at(L1-.09),R,(.05,.036,.06)); cone(g('hd'),at(L1-.09,-.04),at(L1-.09,-.14),.032,.004,8)
    if wk=='baxe': [ax(L1-.12,s,1.25) for s in(-1,1)]; box(g('hd'),at(L1-.12),R,(.045,.04,.09)); cone(g('hd'),at(L1-.02),at(L1+.12),.036,.003,8)
    if wk=='mace': sph(g('hd'),at(L1+.02),.085); [slab(f'fl{i}_f',GREY,[(L1-.09,0),(L1+.02,.0),(L1+.13,0)]) if 0 else cone(g('hd'),at(L1+.02,.06*math.cos(a),.06*math.sin(a)),at(L1+.02,.165*math.cos(a),.165*math.sin(a)),.045,.006,6) for i,a in enumerate([j/6*6.283 for j in range(6)])]; cone(g('hd'),at(L1+.08),at(L1+.18),.04,.004,8); cone(g('gd',GLD),at(L1-.09),at(L1-.06),.045,.045,14)
    if wk in('flail',): 
        e=at(L1); pts=[e+V((.045*i,-.01*i,.02*i-.035*i*i*.5)) for i in range(6)]; [sph(g('ch'),q_,(.028,.018,.024)) for q_ in pts]; b=pts[-1]+V((.05,0,-.10)); sph(g('hd'),b,.095); [cone(g('hd'),b+V(v)*.08,b+V(v)*.175,.03,.003,8) for v in((1,0,0),(-1,0,0),(0,-1,0),(0,1,0),(0,0,1),(0,0,-1),(.6,-.6,.5),(-.6,-.6,.5),(.6,-.6,-.5),(-.6,-.6,-.5))]
    if wk in('hammer','whammer'):
        k=1 if wk=='hammer' else 1.5; z=L1-.03; box(g('hd'),at(z),R,(.135*k,.062*k,.066*k)); [box(g('hd2',GREYD),at(z,s*.125*k),R,(.026*k,.074*k,.078*k)) for s in(-1,1)]; cone(g('gd',GLD),at(z+.05*k),at(z+.10*k),.036,.02,12); box(g('gd',GLD),at(z),R,(.022*k,.066*k,.070*k))
    leaf=lambda z,l,w:slab('lf_f',GREY,[(z,-.02),(z+l*.28,-w),(z+l,0),(z+l*.28,w),(z,.02)],.02)
    if wk=='spear': leaf(L1,.30,.068); cone(g('gd',GLD),at(L1-.05),at(L1+.02),.036,.030,14); cl=g('rib',CM_('#b8262c')); [cap(cl,at(L1-.05),at(L1-.05)+V((-.10,s*.04,-.14)),.018,.008) for s in(-1,1)]
    if wk=='halberd': leaf(L1,.26,.046); ax(L1-.12,1,1.05); cone(g('hd'),at(L1-.12,-.02),at(L1-.16,-.19),.036,.003,8); cone(g('gd',GLD),at(L1-.26),at(L1-.22),.036,.036,14)
    if wk=='scythe':
        N=14; Q=[(a/N) for a in range(N+1)]; cz=lambda t:(L1-.03+.10*math.sin(t*1.9)-.26*t*t, .04+.62*t); wd=lambda t:.075*(1-t)**.7+.003; up1=[(cz(t)[0]+wd(t),cz(t)[1]) for t in Q]; dn=[(cz(t)[0]-wd(t),cz(t)[1]) for t in Q]; vs=[at(a,b,0) for a,b in up1]+[at(a,b,.016*(1-t)+.002) for (a,b),t in zip([(cz(t)[0]+wd(t)*.4,cz(t)[1]) for t in Q],Q)]+[at(a,b,-.016*(1-t)-.002) for (a,b),t in zip([(cz(t)[0]+wd(t)*.4,cz(t)[1]) for t in Q],Q)]+[at(a,b,0) for a,b in dn]; k=N+1; g('sc_f').add(vs,[q_ for i in range(N) for q_ in((i,i+1,k+i+1,k+i),(i,i+1,2*k+i+1,2*k+i),(k+i,k+i+1,3*k+i+1,3*k+i),(2*k+i,2*k+i+1,3*k+i+1,3*k+i))]); cone(g('gd',GLD),at(L1-.08),at(L1+.02),.042,.042,14); cap(g('haft',WO),at(.30),at(.30,.10),.02)
    if wk=='staff': [cone(g('gd',GLD),at(a),at(a+.04),.038,.038,14) for a in(L0+.06,L1-.12,.18)]; [hornc(g('cw',GLD),[at(L1-.05,.02*math.cos(a),.02*math.sin(a)),at(L1+.05,.11*math.cos(a),.11*math.sin(a)),at(L1+.17,.10*math.cos(a),.10*math.sin(a)),at(L1+.24,.04*math.cos(a),.04*math.sin(a))],.022,.008) for a in(0,1.57,3.14,4.71)]; sph(g('orb',mk('orbg','#a0a0a0','#e8e8e8',scale=3,rough=.08,em=.7,bump=0)),at(L1+.10),.085)
def G_bow(f,r):
    p=r.p; h=r.ha['L']+V((.03,0,0)); t=V((1,-.04,.0)).normalized(); u=V((0,0,1)); u=(u-t*u.dot(t)).normalized(); drawn=(p['hR'].x>-.1); g=f.q('bw',WO,.0); N=12; bd=.20 if drawn else .13; pts=[]
    for i in range(N+1): a=-1+2*i/N; pts.append(h+u*(a*(.50 if drawn else .54))-t*(bd*a*a-.0)+t*(.05*max(0,abs(a)-.85)/.15))
    for i in range(N): w=.024*(1-abs(-1+2*(i+.5)/N)*.55); cap(g,pts[i],pts[i+1],w,w)
    cap(f.q('bwr',LTH,0),h-u*.07,h+u*.07,.032); [sph(f.q('bwt',GLD,0),q,.018) for q in(pts[0],pts[-1])]; nk=r.ha['R']+t*.05 if drawn else (pts[0]+pts[-1])/2; [cap(f.q('str',CM_('#f0e8d8'),0),q,nk,.006) for q in(pts[0],pts[-1])]
    if drawn: e=h+t*.16; cap(f.q('arw',WO,0),nk,e,.010); cone(f.q('arh',GREY,0),e,e+t*.09,.026,.002,8); [cap(f.q('arf',CM_('#c0262e'),0),nk+t*.03,nk+t*.12+v*.03,.012,.006) for v in(u,-u)]
GEAR={'body':lambda f,r:body(f,r,{}),'band':G_band,**{f'helm{t}':(lambda f,r,t=t:G_helm(f,r,t)) for t in(1,2,3)},**{f'chest{t}':(lambda f,r,t=t:G_chest(f,r,t)) for t in(1,2,3)},**{f'legs{t}':(lambda f,r,t=t:G_legs(f,r,t)) for t in(1,2)},**{f'boots{t}':(lambda f,r,t=t:G_boots(f,r,t)) for t in(1,2)},**{f'shield{t}':(lambda f,r,t=t:G_shield(f,r,t)) for t in(1,2,3)},'bow':G_bow,**{k:(lambda f,r,k=k:G_weapon(f,r,k)) for k in WK}}
# ---------- townsfolk and hired help: same body, own outfits, drawn whole
def tintm(c): return cm(c,'metal')
def outfit(cls,f,r):
    global GREY,GREYD,GCL
    g0=(GREY,GREYD,GCL); 
    def gear(c,*names):
        global GREY,GREYD,GCL
        GREY,GREYD,GCL=cm(c,'metal'),cm(shade(c,-.35),'metal'),cm(c,'cloth')
        for n_ in names: GEAR[n_](f,r)
        GREY,GREYD,GCL=g0
    h=r.h; c=r.c; pp=r.pp; K=r.K
    def robe(col,L=.62,trim='#e0b040'):
        n=34; rows=[[pp((.18+.13*j/6+.014*math.sin(i*1.65)*j/6)*math.cos(i/n*6.283),(.18+.14*j/6+.014*math.cos(i*1.65)*j/6)*math.sin(i/n*6.283),.06-L*j/6) for i in range(n+1)] for j in range(7)]; sheetm(f,'robe',CM_(col),rows); sheetm(f,'robt',CM_(trim),[[p+(p-pp(0,0,p.z-r.p['pel'].z))*.03+V((0,0,z)) for p in rows[6]] for z in(.05,-.012)])
    if cls=='Sellsword': body(f,r,dict(tun=CM_('#6a4a2c'),leg=CM_('#3a3430'),cape=CM_('#4a5a3a'),hair=cm('#1c1614','fur'),top=1,nocape=1)); gear('#9aa4b0','chest2','gsword')
    if cls=='Shieldbearer': body(f,r,dict(tun=CM_('#2a5a9a'),leg=CM_('#2a3348'),cape=CM_('#2a5a9a'))); gear('#c8d2dc','helm2','chest2','legs1','shield2','spear')
    if cls=='Scout': body(f,r,dict(tun=CM_('#4a7a34'),leg=CM_('#4a3a28'),cape=CM_('#35602a'))); g=f.q('hood',CM_('#35602a'),.012); sph(g,h(-.03,0,.05),(.235*K,.232*K,.225*K),r.Hh); hornc(g,[h(-.12,0,.16),h(-.24,0,.14),h(-.32,0,.02)],.09*K,.03*K); cone(f.q('qv',LTH,0),c(-.17,-.10,-.14),c(-.20,-.16,.26),.06,.07,14); [cap(f.q('ar',WO,0),c(-.19,-.15+.02*i,.2),c(-.21,-.18+.03*i,.38),.008) for i in range(4)]; [cap(f.q('af',CM_('#e8e0d0'),0),c(-.205,-.172+.028*i,.34),c(-.212,-.182+.03*i,.40),.018) for i in range(4)]; gear('#b8c0c8','dagger')
    if cls=='King':
        body(f,r,dict(tun=CM_('#7a1a2a'),leg=CM_('#4a1420'),cape=CM_('#9a1a2c'),hair=cm('#b8b0a8','fur'))); robe('#7a1a2a'); fm=[cm('#f4efe4','fur'),cm('#e4dccc','fur')]; col=f.q('erm',cm('#f4efe4','fur'),.014); [cap(col,c(.12*math.cos(a),.17*math.sin(a),.17),c(.12*math.cos(a+.7),.17*math.sin(a+.7),.17),.075) for a in[i*.7 for i in range(9)]]; bd=f.q('beard',cm('#c8c0b6','fur'),.012); [cap(bd,h(.13,y,-.11),h(.15,y*.6,-.30+abs(y)*.8),.062*K,.028*K) for y in(-.12,-.06,0,.06,.12)]; [cap(bd,h(.20,s*.02,-.075),h(.18,s*.10,-.10),.026*K,.015*K) for s in(-1,1)]; z=h(0,0,.17); crown(f,z,.165,.15,8,GLD); 
        ha=r.ha['R']; cap(f.q('spt',GLD,0),ha-V((0,0,.12)),ha+V((.06,0,.42)),.022); sph(f.q('spg',EMR,0),ha+V((.065,0,.47)),.05)
    if cls=='Seer': body(f,r,dict(tun=CM_('#5a2a8a'),leg=CM_('#3a1a5a'),cape=CM_('#4a2078'),hair=cm('#d8d4e0','fur'))); robe('#5a2a8a',.62,'#c8a040'); g=f.q('hood',CM_('#4a2078'),.012); sph(g,h(-.035,0,.055),(.235*K,.235*K,.235*K),r.Hh); hornc(g,[h(-.10,0,.19),h(-.22,0,.22),h(-.32,0,.10)],.09*K,.03*K); sph(f.q('gmh',EMP,0),h(.205,0,.165),.026); cone(f.q('hdr',GLD,0),h(.015,0,.115),h(.008,0,.14),.235*K,.234*K,30); hl=r.ha['L']; sph(f.q('orb',EMP,0),hl+V((.05,0,.13)),.085); L_=f.T@(hl+V((.1,-.1,.3))); light(L_.x,L_.y,L_.z,1.2,(.8,.4,1),.05); gear('#c86aff','staff')
    if cls=='Merchant': body(f,r,dict(tun=CM_('#2a7a6a'),leg=CM_('#5a4a34'),cape=CM_('#d8a040'),nocape=1,hair=cm('#6a4428','fur'))); f.q('ap',CM_('#e0d4b8'),0); box(f.q('ap',CM_('#e0d4b8'),0),pp(.225,0,-.12),r.PP@M.Rotation(-.30,3,'Y'),(.012,.13,.17)); box(f.q('ap',CM_('#e0d4b8'),0),c(.212,0,-.05),r.C,(.012,.10,.12)); g=f.q('hat',CM_('#8a5a2a'),.012); sph(g,h(-.01,0,.13),(.20*K,.20*K,.17*K),r.Hh); cone(g,h(.0,0,.095),h(-.004,0,.125),.36*K,.35*K,30); cone(f.q('hb',CM_('#c0262e'),0),h(0,0,.125),h(-.004,0,.165),.212*K,.208*K,30); bg=f.q('pack',CM_('#a8743c'),.02); sph(bg,c(-.30,0,.02),(.19,.25,.27)); cap(f.q('rl',CM_('#c0503a'),.0),c(-.30,-.24,.32),c(-.30,.24,.32),.075); [sph(f.q('rl2',CM_('#e8c890'),0),c(-.30,s*.27,.32),.055) for s in(-1,1)]; mu=f.q('mst',cm('#6a4428','fur'),0); [cap(mu,h(.215,s*.015,-.075),h(.18,s*.12,-.10),.028*K,.012*K) for s in(-1,1)]; sph(f.q('coin',GLD,0),r.ha['R']+V((.04,0,.08)),(.05,.02,.05))
HUM=['Sellsword','Shieldbearer','Scout','King','Seer','Merchant']
def figH(kind,yaw=-42): w,h_,ax,ay,px,pit,H=VW[kind]; k=H/GU/1.62; return M.Scale(k,4)@M.Rotation(math.radians(yaw),4,'Z')
if __name__=='__main__':
    # depth pass: distance along the view as grey, used by the game to stack gear correctly
    dm=bpy.data.materials.new('depth'); dm.use_nodes=True; nt=dm.node_tree; nt.nodes.clear(); cd=nt.nodes.new('ShaderNodeCameraData'); mr=nt.nodes.new('ShaderNodeMapRange'); em=nt.nodes.new('ShaderNodeEmission'); ou=nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(cd.outputs['View Z Depth'],mr.inputs[0]); nt.links.new(mr.outputs[0],em.inputs[0]); nt.links.new(em.outputs[0],ou.inputs[0])
    def border(objs,pad=8):
        fw=cam.matrix_world.inverted(); dg=bpy.context.evaluated_depsgraph_get(); s_=cam.data.ortho_scale; W_,H_=sc.render.resolution_x,sc.render.resolution_y; m_=max(W_,H_); xs,ys=[],[]
        for o in objs:
            e=o.evaluated_get(dg)
            for c in e.bound_box: p=fw@(e.matrix_world@V(c)); xs.append(p.x/s_*m_/W_+.5); ys.append(p.y/s_*m_/H_+.5)
        r=sc.render; r.use_border=True; r.use_crop_to_border=False; r.border_min_x,r.border_max_x=max(0,min(xs)-pad/W_),min(1,max(xs)+pad/W_); r.border_min_y,r.border_max_y=max(0,min(ys)-pad/H_),min(1,max(ys)+pad/H_)
    only=[a for a in ARGV[1:]]; t0=time.time(); n=0; vl=sc.view_layers[0]; DI=(cam.location.length if 0 else None)
    def depthshot(name,k):
        d0=cam.location.dot(cam.matrix_world.to_3x3()@V((0,0,1))); mr.inputs[1].default_value=d0-1.0*k; mr.inputs[2].default_value=d0+1.0*k
        vt=sc.view_settings.view_transform,sc.render.image_settings.color_depth; ex=sc.view_settings.exposure,sc.view_settings.gamma,sc.view_settings.look; sc.view_settings.look='None'; sc.view_settings.view_transform='Raw'; sc.view_settings.exposure=0; vl.material_override=dm; dn=sc.cycles.use_denoising; sc.cycles.use_denoising=False; r_=sc.render.resolution_percentage; sc.render.resolution_percentage=100; shoot(name+'_z',4); sc.render.resolution_percentage=r_; sc.cycles.use_denoising=dn; vl.material_override=None; sc.view_settings.view_transform=vt[0]; sc.view_settings.exposure=ex[0]; sc.view_settings.look=ex[2]
    if 'TIPS' in os.environ:
        import json; out={}; TL=dict(sword=.86,saber=.86,dagger=.52,rapier=.96,gsword=1.16,club=.62,axe=.56,baxe=.80,mace=.62,flail=.50,hammer=.56,whammer=.84,spear=1.28,halberd=1.26,scythe=.95,staff=1.05,whip=.9)
        w,h_,ax,ay,px,pit,H=VW['b']; T=figH('b'); view(w,h_,ax,ay,px,pit); bpy.context.view_layer.update(); iv=cam.matrix_world.inverted(); sx=cam.data.ortho_scale/max(w,h_); pr=lambda q:[round((iv@(T@q)).x/sx+w/2-ax,1),round(h_/2-(iv@(T@q)).y/sx-ay,1)]
        for pn,(p,kind) in POSE.items():
            if kind!='b' or pn in BOWP: continue
            r=rig(p); d=r.p['wd'].normalized(); out[pn]={k:pr(r.ha['R']+d*TL[k])+pr(r.ha['R']+d*TL[k]*.45) for k in WK if wok(pn,k)}
        json.dump(out,open('raw/htips.json','w'),separators=(',',':')); print('TIPS ok'); sys.exit()
    for pn,(p,kind) in POSE.items():
        if 'BONLY' in os.environ and kind=='m': continue
        w,h_,ax,ay,px,pit,H=VW[kind]
        for gn,fn in GEAR.items():
            if only and not (gn in only or pn+':'+gn in only or pn+':' in only): continue
            if not wok(pn,gn): continue
            if 'SKIP' in os.environ and os.path.exists(f'raw/H_{pn}_{gn}_z.png'): continue
            random.seed(5); clear(); catcher(False); T=figH(kind); r=rig(p)
            if gn!='body':   # the body still shades the gear, but isn't drawn
                f0=Fig(T); body(f0,r,dict(nocape=1)); f0.done(); [setattr(o,'visible_camera',False) for o in f0.o.values()]
            f=Fig(T); fn(f,r); f.done(); view(w,h_,ax,ay,px,pit); bpy.context.view_layer.update(); border(list(f.o.values())); nm=f'H_{pn}_{gn}'; shoot(nm,24)
            if gn!='body': [setattr(o,'hide_render',True) for o in f0.o.values()]
            depthshot(nm,1.0); n+=1
    for cl in HUM:
        if only and cl not in only: continue
        for pn in(['i','w0','w2','bi','bs'] if 'BONLY' not in os.environ else ['bt0','bt1','bt2','bt4'] if cl in('Shieldbearer','Scout') else ['bw','bq2','bq3','bq4','bq5']):
            if 'BONLY' in os.environ and cl not in HUM[:3]: continue
            p,kind=POSE[pn]; w,h_,ax,ay,px,pit,H=VW[kind]
            if cl in('King','Seer','Merchant') and pn not in('i','bi'): continue
            random.seed(5); clear(); catcher(False); f=Fig(figH(kind)); outfit(cl,f,rig(p)); f.done(); sc.render.use_border=False; view(w,h_,ax,ay,px,pit); shoot(f'U_{cl}_{pn}',32); n+=1
    log_(f'HERO {n} {time.time()-t0:.0f}s')
