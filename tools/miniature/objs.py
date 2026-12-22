from core import *
PX=5
O={}   # name -> (w,h,ax,ay,fn) in game units; 1 blender unit = 34 game units
def D(n,w,h,ax,ay,f): O[n]=(w,h,ax,ay,f)
def cyl(x,y,z,r,h,m,n=20,rot=(0,0,0),bev=0): return con(x,y,z,r,r,h,m,n,rot,bev)
def ln(a,b,r,m,r2=None,n=10,g=None):
    G_=G(); a,b=V(a),V(b); cap(G_,a,b,r,r2 if r2 is not None else r); return obj(G_.v,G_.f,m,True,g)
def fire(x,y,z,s=1):   # stylised flame body; the game animates its own flame on top
    for i in range(6): a=i*1.05; ln((x+.06*s*math.cos(a),y+.06*s*math.sin(a),z),(x+.02*s*math.cos(a+1),y+.02*s*math.sin(a+1),z+s*random.uniform(.16,.3)),.045*s,EMO if i%2 else EMY,.004)
    light(x,y-.1,z+.2*s,9*s,(1,.55,.2),.1)
def win(x,y,z,w=.09,h=.12,yaw=0): bxx(x,y,z,(w+.035,.03,h+.035),WD2,(0,0,yaw),.008); bxx(x,y-.012,z,(w,.03,h),EMY,(0,0,yaw),.004); bxx(x,y-.02,z,(.012,.035,h),WD2,(0,0,yaw),.002); bxx(x,y-.02,z,(w,.035,.012),WD2,(0,0,yaw),.002)
def shingles(P0,P1,P2,P3,m,rows=7,cols=8,th=.025):   # P0,P1 eave; P3,P2 ridge
    P0,P1,P2,P3=map(V,(P0,P1,P2,P3)); nn=(P1-P0).cross(P3-P0).normalized(); nn=nn if nn.z>0 else -nn
    obj([P0,P1,P2,P3],[(0,1,2,3)],m,g='roofb')
    for r in range(rows):
        t0,t1=r/rows,(r+1.35)/rows
        for c in range(cols+1):
            o=(r%2)*.5; u0=max(0,(c-o)/cols); u1=min(1,(c+1-o)/cols)
            if u1-u0<.02: continue
            f=lambda u,t:(P0.lerp(P1,u)).lerp(P3.lerp(P2,u),min(1,t)); g_=.06*(u1-u0); a,b,d,e=f(u0+g_,t0),f(u1-g_,t0),f(u1-g_,t1),f(u0+g_,t1); j=random.uniform(.6,1.4)
            up=nn*th*j; dn=nn*.004; vs=[a+up,b+up,d+dn,e+dn,a-nn*.004,b-nn*.004]; obj(vs,[(0,1,2,3),(0,4,5,1),(0,3,4),(1,5,2)],m,g='roof%d%d'%(r,c))
def roofmat(k,c): return mk('rf'+k,c[2],c[3],scale=3,rough=.8,bump=.5,bs=20)
RC=dict(store=['#5a1818','#962a24','#962a24','#cc4a34'],spellshop=['','','#2a3aa0','#4a6ad8'],enchanter=['','','#6a2898','#a050d0'],alchemist=['','','#2a7a34','#4ab04a'],stable=['','','#7a4e22','#a87634'],fletcher=['','','#33602a','#4e8a3a'],fortune=['','','#5a2a8a','#8a4ac0'],jeweler=['','','#1a7a86','#3ab8c4'],inn=['','','#9a4a16','#d0782a'],fence=['','','#34303e','#4c4858'],red=['','','#8a2620','#c0402c'])
RM={k:roofmat(k,c) for k,c in RC.items()}
def house(k,W=.40,D_=.30,Hh=.36,tower=0,wood=0,big=0,x=0,y=0,s=1,sign=None):
    R_=RM[k]; wl=WO if wood else PLA; nx=lambda a,b,c:(x+a*s,y+b*s,c*s)
    bxx(*nx(0,0,.03),((2*W+.08)*s,(2*D_+.08)*s,.07*s),RK,bev=.015)
    if tower:
        con(*nx(0,0,.05),W*s,W*.92*s,Hh*s,wl if wood else COB[1],14); 
        for i in range(3): con(*nx(0,0,.05+Hh*(i+1)/3-.02),(W+.012)*s,(W+.012)*s,.03*s,WD2,14)
        n=16; z0=Hh+.03
        for r in range(7):
            for i in range(n):
                a0=(i+(r%2)*.5)/n*6.283; a1=a0+6.283/n*.94; f=lambda t:(W+.10)*(1-t)**1.15+.005; t0,t1=r/7,(r+1.35)/7; t1=min(1,t1); zz=lambda t:z0+.62*t; A=[nx(f(t)*math.cos(a),f(t)*math.sin(a),zz(t)+e) for t,a,e in((t0,a0,.02),(t0,a1,.02),(t1,a1,.0),(t1,a0,.0))]; obj(A,[(0,1,2,3)],R_,g=f'r{r}{i}')
        con(*nx(0,0,z0),(W+.09)*s,.01,.6*s,R_,16); ico(*nx(0,0,z0+.66),.035*s,GOLD,2,0); win(*nx(-.14,-W*.93,Hh*.72),.08*s,.12*s,-.15); win(*nx(.17,-W*.90,Hh*.72),.08*s,.12*s,.2)
    else:
        bxx(*nx(0,0,Hh/2+.05),(2*W*s,2*D_*s,Hh*s),wl,bev=.008)
        for a in(-1,1):
            for b in(-1,1): bxx(*nx(a*W,b*D_,Hh/2+.05),(.05*s,.05*s,Hh*s),WD2 if not wood else BK,bev=.006)
        for zz in(.08,Hh+.03): bxx(*nx(0,-D_-.005,zz),(2*W*s,.04*s,.045*s),WD2 if not wood else BK,bev=.006)
        if not wood: ln(nx(-W+.03,-D_-.012,.10),nx(-W*.45,-D_-.012,Hh),.016*s,WD2); ln(nx(W-.03,-D_-.012,.10),nx(W*.45,-D_-.012,Hh),.016*s,WD2)
        e=.09; h0=Hh+.03; h1=Hh+.36; y0=-D_-e; A=nx(-W-e,y0,h0-.05); B_=nx(W+e,y0,h0-.05); Cc=nx(W+e,0,h1); Dd=nx(-W-e,0,h1); shingles(A,B_,Cc,Dd,R_,6,9); shingles(nx(W+e,-y0,h0-.05),nx(-W-e,-y0,h0-.05),Dd,Cc,R_,6,9)
        for a in(-1,1): obj([nx(a*W,-D_,h0-.01),nx(a*W,D_,h0-.01),nx(a*W,0,h1-.05)],[(0,1,2)],wl)
        ln(nx(-W-e,0,h1),nx(W+e,0,h1),.028*s,R_); win(*nx(.20,-D_-.012,.25),.11*s,.12*s); (win(*nx(-.24,-D_-.012,.25),.11*s,.12*s) if big or not wood else None)
        bxx(*nx(.22,.10,h1-.02),(.11*s,.11*s,.26*s),COB[1],bev=.008)
        if big: bxx(*nx(-.12,-D_+.02,h1-.10),(.17*s,.2*s,.17*s),wl,bev=.006); win(*nx(-.12,-D_-.085,h1-.09),.08*s,.09*s); shingles(nx(-.25,-D_-.12,h1-.03),nx(-.25,-D_+.14,h1-.03),nx(-.12,-D_+.14,h1+.08),nx(-.12,-D_-.12,h1+.08),R_,3,3,.015); shingles(nx(.01,-D_-.12,h1-.03),nx(.01,-D_+.14,h1-.03),nx(-.12,-D_+.14,h1+.08),nx(-.12,-D_-.12,h1+.08),R_,3,3,.015)
    fy=-(W*.99 if tower else D_)-.012; bxx(*nx(-.02,fy,.15),(.15*s,.035*s,.24*s),WD2,bev=.01); bxx(*nx(-.02,fy-.01,.145),(.115*s,.035*s,.21*s),WO,bev=.01); ico(*nx(.02,fy-.035,.14),.012*s,GOLD,1,0); bxx(*nx(-.02,fy-.05,.03),(.2*s,.1*s,.04*s),RK,bev=.01)
    if sign:
        sx=-(W+.13); ln(nx(sx,fy+.02,0),nx(sx,fy+.02,.46),.02*s,WD2); ln(nx(sx,fy+.02,.43),nx(sx-.14,fy+.02,.43),.014*s,WD2); bxx(*nx(sx-.09,fy+.02,.31),(.17*s,.025*s,.16*s),WO,bev=.012); sign(*nx(sx-.09,fy-.005,.31),s)
def bottle(x,y,z,s,m): ico(x,y,z,.05*s,m,2,0); cyl(x,y,z+.035*s,.017*s,.05*s,SN,10); cyl(x,y,z+.08*s,.02*s,.018*s,WO,10)
def barrel(x,y,z,s=1): con(x,y,z,.085*s,.10*s,.09*s,WO,16); con(x,y,z+.09*s,.10*s,.085*s,.09*s,WO,16); [con(x,y,z+k*s,.1*s,.1*s,.018*s,IRN,16) for k in(.03,.082,.14)]
def crate(x,y,z,s=1,r=.2): bxx(x,y,z+.08*s,(.16*s,.16*s,.16*s),WO,(0,0,r),.006); [bxx(x+dx*s,y-.0,z+.08*s,(.03*s,.175*s,.17*s),WD2,(0,0,r),.004) for dx in(-.07,.07)]
def hay(x,y,z,s=1): cyl(x-.1*s,y,z+.1*s-.1*s,.1*s,.2*s,mk('hay','#c8a040','#e8c868',scale=20,bump=1,bs=60),16,(0,math.pi/2,0))
SG=dict(store=lambda x,y,z,s:(ico(x,y,z,.05*s,GOLD,2,0,(1,.4,1))),spellshop=lambda x,y,z,s:(ico(x,y,z,.05*s,EMB,2,0,(1,.4,1))),enchanter=lambda x,y,z,s:con(x,y,z-.06*s,.045*s,.0,.12*s,EMP,5),alchemist=lambda x,y,z,s:bottle(x,y,z-.03*s,1*s,EMG),stable=lambda x,y,z,s:[ln((x+.045*s*math.cos(a),y,z+.045*s*math.sin(a)),(x+.045*s*math.cos(a+.5),y,z+.045*s*math.sin(a+.5)),.012*s,IRN) for a in[-.6+i*.5 for i in range(9)] if not 4.2<a%6.28<5.2],fletcher=lambda x,y,z,s:(ln((x-.05*s,y,z-.05*s),(x+.05*s,y,z+.05*s),.008*s,WD2),con(x+.045*s,y,z+.03*s,.02*s,0,.04*s,STL,6,(0,.78,0))),fortune=lambda x,y,z,s:ico(x,y,z,.05*s,EMP,3,0),jeweler=lambda x,y,z,s:(con(x,y,z-.05*s,.0,.05*s,.06*s,EMB,6),con(x,y,z+.01*s,.05*s,.025*s,.025*s,EMB,6)),inn=lambda x,y,z,s:(cyl(x,y,z-.05*s,.035*s,.08*s,GOLD),ico(x,y,z+.04*s,.036*s,SN,2,.1,(1,1,.6))),fence=lambda x,y,z,s:ico(x,y,z,.045*s,PURP,2,0,(1,.4,.6)))
def bld(k):
    if k in('spellshop','enchanter','fortune'): house(k,.36,.36,.52,tower=1,sign=SG[k])
    else: house(k,.46 if k=='inn' else .40,.30,.42 if k=='inn' else .34,wood=k in('stable','fletcher'),big=k=='inn',sign=SG[k])
    {'store':lambda:(barrel(.42,-.42,0),crate(.24,-.46,0),crate(.27,-.44,.16,.7,.6)),'spellshop':lambda:[ico(.40+.05*i,-.36-.06*i,.03+.0*i,.05,EMB,2,0) for i in range(2)],'enchanter':lambda:crystal(.44,-.40,0,.32),'alchemist':lambda:(con(.40,-.42,.03,.12,.14,.13,IRN,16),ico(.40,-.42,.16,.115,EMG,3,.1,(1,1,.3)),[bottle(.2+.09*i,-.45,.05,.9,[EMR,EMB][i]) for i in(0,1)]),'stable':lambda:(hay(.42,-.44,0),hay(.38,-.42,.18,.8),[ln((.1+i*.17,-.52,0),(.1+i*.17,-.52,.18),.016,WO) for i in range(4)],ln((.08,-.52,.14),(.64,-.52,.14),.014,WO)),'fletcher':lambda:(con(.42,-.36,.18,.15,.15,.05,mk('hay2','#c8a040','#e8c868',scale=20),20,(math.pi/2-.2,0,0)),con(.42,-.392,.186,.09,.09,.045,CLOTHR,20,(math.pi/2-.2,0,0)),con(.42,-.42,.192,.035,.035,.04,GOLD,14,(math.pi/2-.2,0,0)),ln((.34,-.3,0),(.40,-.3,.34),.014,WD2),ln((.5,-.3,0),(.44,-.3,.34),.014,WD2)),'fortune':lambda:(cyl(.42,-.42,0,.09,.14,CLOTHR,14),ico(.42,-.42,.21,.075,EMP,3,0)),'jeweler':lambda:(crate(.40,-.42,0,1.1,0),[con(.34+.06*i,-.46,.18,.022,0,.06,[EMR,EMB,EMG][i],6) for i in range(3)]),'inn':lambda:(barrel(.54,-.42,0,1.1),barrel(.36,-.46,0,.9),ln((.52,-.12,.5),(.60,-.36,.5),.012,WD2),ico(.60,-.36,.44,.04,EMO,2,0)),'fence':lambda:(crate(.42,-.40,0,1.1,.5),crate(.25,-.44,0,.8,.1),con(.42,-.4,.17,.05,.03,.08,PURP,10))}[k]()
for k in('store','spellshop','enchanter','alchemist','stable','fletcher','fortune','jeweler','inn','fence'): D('bld_'+k,64,66,32,52,lambda k=k:bld(k))
def smith():
    newg(); [bxx(.42,.05,.06+.12*i,((.58-.05*i),(.50-.05*i),.125),COB[i%3],bev=.02) for i in range(4)]; bxx(.42,-.17,.27,(.34,.12,.24),DRK,bev=.02); bxx(.42,-.2,.20,(.30,.14,.06),EMO,bev=.02); [ico(.42+random.uniform(-.13,.13),-.24,.235,.03,EMO if i%2 else EMY,1,.2) for i in range(8)]; [bxx(.42,.12,.56+.13*i,(.24-.02*i,.24-.02*i,.13),COB[(i+1)%3],bev=.015) for i in range(4)]; light(.42,-.36,.3,14,(1,.5,.15),.08)
    con(-.34,-.12,0,.17,.15,.24,BK,14); con(-.34,-.12,.24,.15,.15,.012,WO,14); bxx(-.34,-.12,.29,(.18,.12,.07),IRN,bev=.02); bxx(-.34,-.12,.37,(.40,.16,.09),IRN,bev=.03); con(-.68,-.12,.325,.0,.055,.17,IRN,12,(0,math.pi/2,0)); bxx(-.28,-.14,.455,(.13,.07,.07),STL,(0,0,.4),.012); ln((-.25,-.13,.46),(-.06,-.05,.50),.016,WO); bxx(-.42,-.12,.425,(.2,.04,.018),EMO,(0,0,.2),.004); barrel(-.06,-.42,0,.95); cyl(-.06,-.42,.175,.075,.006,WA,16)
    for a in(-.62,.02): ln((a,.32,0),(a,.32,.66),.025,WD2)
    shingles((-.72,-.02,.62),(.10,-.02,.62),(.10,.42,.82),(-.72,.42,.82),RM['red'],4,7)
D('smith',78,66,38,50,smith)
for k,bi in(('',"m"),('A',"a"),('S',"s")):
    D('tree0'+k,58,66,28,54,lambda bi=bi:(oak if bi!='s' else pine)(bi,0,0,0,1.0 if bi!='s' else 1.12)); D('tree1'+k,58,66,28,54,lambda bi=bi:(oak(bi,-.06,0,0,.92),pine(bi,.34,.10,0,.62)) if bi!='s' else (pine(bi,-.14,0,0,1.0),pine(bi,.26,.1,0,.7)))
    D('tree2'+k,58,66,28,54,lambda bi=bi:pine(bi,0,0,0,1.18)); D('tree3'+k,58,66,28,54,lambda bi=bi:(pine(bi,-.16,0,0,1.08),pine(bi,.26,.08,0,.78)))
    for u in(0,1,2): D(f'bush{u}'+k,36,30,18,22,lambda bi=bi,u=u:bushu(bi,u))
def bushu(bi,u):
    newg(); L=B[bi]['leaf']; P=[]
    for dx,dy,dz,r in((-.18,.05,.15,.21),(.18,.06,.16,.22),(0,-.05,.18,.23),(0,.16,.25,.22)):
        ico(dx,dy,dz,r*.74,L[1],3,.2,g='b')
        for i in range(520): q=V((random.gauss(0,1),random.gauss(0,1),abs(random.gauss(0,1)))).normalized(); P.append((V((dx,dy,dz))+q*r*random.uniform(.8,1.1),q))
    cards(P,L,.032,'b')
    for dx,dz in((-.3,.2),(-.14,.33),(-.05,.14),(.08,.38),(.17,.2),(.3,.28),(-.24,.10),(.02,.27),(.12,.09))[:(0,6,9)[u]]: ico(dx,-.17+dz*.32,dz,.042,BE,2,0)
def pile(n,nug=None,mt=None):
    newg(); m=mt or RK; S=((0,.02,.27,1.1),(-.27,-.06,.19,.95),(.27,-.03,.21,1),(.08,-.2,.13,.8),(-.12,-.22,.11,.8))[:n+2]
    for x,y,r,h in S: ico(x,y,r*.5*h,r,m,3,.36,(1.05,1,h),sm=False)
    if nug:
        for x,y,z in((-.08,-.22,.24),(.12,-.2,.34),(.27,-.22,.18),(-.27,-.22,.18),(.02,-.27,.1),(.16,-.16,.44),(-.14,-.12,.38)): ico(x,y,z,.05,nug,1,.25,sm=False)
for u in(1,2,3): D(f'stones{u}',40,28,20,20,lambda u=u:pile(u)); D(f'stone{u}',40,28,20,20,lambda u=u:pile(u,EMP,OBS))
for u in(1,2): D(f'ore{u}',40,28,20,20,lambda u=u:pile(u+1,IRON))
FLN=mk('fln','#1c1e28','#4a4e60',scale=4,rough=.18,bump=.3,bs=8)
def shards(n,m,s=1,base=True):
    newg()
    for i,(x,y,h,r,t) in enumerate(((0,.04,.62,.11,0),(-.18,0,.40,.085,-.35),(.18,.02,.44,.085,.36),(.06,-.12,.28,.06,.12),(-.09,-.13,.24,.055,-.18))[:n]): con(x*s,y*s,-.02,r*.8*s,r*s,h*.66*s,m,6,(0,t,0),g=f'c{i}'); con((x+math.sin(t)*h*.64)*s,y*s,(h*.64*math.cos(t)-.02)*s,r*s,.004,h*.36*s,m,6,(0,t,0),g=f'c{i}')
    if base: [ico(.24*math.cos(i*.9),.02+.17*math.sin(i*.9),.02,.055,RK,2,.25) for i in range(7)]
for u in(1,2): D(f'flint{u}',36,32,18,24,lambda u=u:shards(2+u,FLN))
CRB=mk('crb','#58c8f0','#b0ecff',scale=3,rough=.1,em=.45,bump=0)
for u in(1,2,3): D(f'crys{u}',38,38,19,28,lambda u=u:shards(1+u if u<3 else 5,CRB,1.15))
D('obelisk',30,58,15,46,lambda:(bxx(0,0,.05,(.40,.32,.10),RK,bev=.02),con(0,0,.10,.155,.10,1.05,OBS,4,(0,0,.78),bev=.012),con(0,0,1.15,.10,0,.16,OBS,4,(0,0,.78)),[bxx(0,-.115+.012*i*.6,.35+.2*i,(.05,.02,.10),EMP,(0,0,0),.004) for i in range(4)],light(0,-.4,.6,5,(.7,.3,1),.1),[ico(.24*math.cos(a),.2*math.sin(a),.02,.05,OBS,2,.3) for a in range(7)]))
def castle():
    newg(); c=[COB[1],COB[0]]
    def tw(x,y,r,h,rf='red'):
        con(x,y,0,r*1.06,r,h,COB[1],16); con(x,y,h,r*1.14,r*1.14,.06,COB[0],16); [bxx(x+r*1.05*math.cos(a),y+r*1.05*math.sin(a),h+.085,(.045,.045,.06),COB[0],(0,0,a),.004) for a in[i/8*6.283 for i in range(8)]]; con(x,y,h+.06,r*1.05,.005,r*2.3,RM[rf],16); ln((x,y,h+.06+r*2.2),(x,y,h+.2+r*2.3),.008,WD2); obj([(x,y,h+.2+r*2.3),(x+.13,y-.01,h+.16+r*2.3),(x,y,h+.12+r*2.3)],[(0,1,2)],GOLD); bxx(x,y-r,h*.62,(.04,.02,.09),DRK,bev=.004)
    bxx(0,.06,.17,(1.02,.46,.34),COB[2],bev=.01); [bxx(-.46+.115*i,-.17,.37,(.065,.05,.07),COB[0],bev=.004) for i in range(9)]; bxx(0,.12,.34,(.52,.34,.5),COB[1],bev=.01); [bxx(-.21+.105*i,-.05,.62,(.06,.05,.07),COB[0],bev=.004) for i in range(5)]; tw(-.52,-.06,.135,.52); tw(.52,-.06,.135,.52); tw(0,.18,.17,.86); bxx(0,-.18,.14,(.24,.05,.28),RK,bev=.02); bxx(0,-.20,.12,(.17,.05,.23),WD2,bev=.02); [win(a,-.052,.45,.05,.09) for a in(-.13,.13)]; [win(a,-.175,.2,.04,.07) for a in(-.3,.3)]
D('castlehex',72,78,36,56,castle)
def town():
    newg(); house('store',.36,.27,.32,x=-.36,y=.24,s=.72); house('spellshop',.30,.30,.5,tower=1,x=.40,y=.26,s=.62); house('inn',.42,.29,.36,big=1,x=.06,y=-.26,s=.72); barrel(-.45,-.18,0,.6); [ln((-.62+.14*i,-.42,0),(-.62+.14*i,-.42,.11),.012,WO) for i in range(3)]; oak('m',-.68,.02,0,.42)
D('townhex',72,62,36,42,town)
D('throne',36,54,18,42,lambda:(bxx(0,0,.05,(.58,.50,.10),CLOTHR,bev=.02),bxx(0,0,.25,(.40,.36,.10),GOLD,bev=.02),bxx(0,-.02,.31,(.33,.32,.05),CLOTHR,bev=.02),bxx(0,.16,.58,(.40,.06,.72),GOLD,bev=.03),bxx(0,.12,.58,(.29,.05,.54),CLOTHR,bev=.02),[bxx(a*.19,-.02,.40,(.05,.32,.05),GOLD,bev=.015) for a in(-1,1)],[bxx(a*.19,-.16,.23,(.05,.05,.32),GOLD,bev=.012) for a in(-1,1)],[ico(a*.19,.16,.98,.045,GOLD,2,0) for a in(-1,1)],ico(0,.13,1.0,.06,EMR,2,0)))
D('banner',22,52,9,44,lambda:(con(0,0,0,.08,.05,.04,IRN,12),ln((0,0,0),(0,0,1.18),.018,GOLD),ln((-.02,0,1.08),(.30,0,1.08),.014,GOLD),obj([(.02+.27*i/6,-.012+.02*math.sin(i*1.6),1.07-j*.62/8-(0 if j<8 else (.0 if i%6 in(0,) else .06*(1-abs(i-3)/3)))) for j in range(9) for i in range(7)],[(j*7+i,j*7+i+1,j*7+i+8,j*7+i+7) for j in range(8) for i in range(6)],PURP,True),ico(.155,-.03,.80,.06,GOLD,2,0,(1,.3,1)),ico(0,0,1.2,.035,GOLD,2,0)))
D('towngate',54,56,27,44,lambda:([(bxx(a*.42,0,.42,(.20,.20,.84),COB[1],bev=.02),bxx(a*.42,0,.86,(.25,.25,.06),COB[0],bev=.015),con(a*.42,0,.89,.15,.0,.20,RM['red'],4,(0,0,.78)),ln((a*.42,-.12,.62),(a*.42,-.2,.66),.012,IRN),ico(a*.42,-.21,.60,.045,EMO,2,0),[bxx(a*.42+random.uniform(-.06,.06),-.103,.1+.12*i,(.08,.012,.05),COB[2],bev=.006) for i in range(6)]) for a in(-1,1)],bxx(0,0,.76,(.68,.10,.10),WO,bev=.015),bxx(0,0,.88,(.68,.08,.06),WO,bev=.015),bxx(0,-.06,.72,(.30,.04,.15),GOLD,bev=.015),[ln((a*.27,-.06,.78),(a*.12,-.06,.78),.008,IRN) for a in(-1,1)]))
D('lamp',18,40,9,34,lambda:(con(0,0,0,.075,.04,.06,IRN,10),ln((0,0,0),(0,0,.74),.02,IRN),con(0,0,.72,.03,.075,.04,IRN,8),con(0,0,.76,.06,.07,.13,EMY,8),con(0,0,.89,.095,.01,.08,IRN,8)))
def chestc(op,wd=None,tr=None,s=.92,x=0):
    newg(); wd=wd or WO; tr=tr or GOLD
    bxx(x,0,.17*s,(.6*s,.38*s,.3*s),wd,bev=.012); [bxx(x,-.195*s,.08*s+.1*i*s,(.58*s,.01,.012),WD2,bev=.002) for i in range(3)]
    for dx in(-.25,.25): bxx(x+dx*s,0,.165*s,(.06*s,.41*s,.32*s),tr,bev=.008); [ico(x+dx*s,-.21*s,(.06+.1*i)*s,.012*s,tr,1,0) for i in range(3)]
    if op:
        bxx(x,0,.325*s,(.52*s,.32*s,.03),DRK,bev=.002); [ico(x+random.uniform(-.22,.22)*s,random.uniform(-.13,.13)*s,.34*s+random.uniform(0,.05),.04*s,GOLD,1,.1,(1,1,.4)) for i in range(26)]; ico(x+.1*s,-.04,.40*s,.04,EMR,1,0); ico(x-.12*s,.02,.40*s,.036,EMB,1,0)
        bpy.ops.mesh.primitive_cylinder_add(vertices=24,radius=.2*s,depth=.6*s,location=(x,.25*s,.46*s),rotation=(0,math.pi/2,0)); o=reg(bpy.context.object,wd,'lid'); o.scale=(1.1,.35,1); [bxx(x+dx*s,.20*s,.46*s,(.06*s,.10*s,.44*s),tr,(-.12,0,0),.01) for dx in(-.25,.25)]; light(x,-.2,.6,2.5,(1,.8,.4),.1)
    else:
        for m,r,d,xs in((wd,.2,.61,(0,)),(tr,.215,.06,(-.25,.25))):
            for dx in xs: bpy.ops.mesh.primitive_cylinder_add(vertices=28,radius=r*s,depth=d*s,location=(x+dx*s,0,.32*s),rotation=(0,math.pi/2,0)); q=reg(bpy.context.object,m,f'l{m.name}'); [setattr(p,'use_smooth',len(p.vertices)==4) for p in q.data.polygons]
        bxx(x,-.21*s,.31*s,(.12*s,.04*s,.14*s),tr,bev=.01); ico(x,-.235*s,.30*s,.018*s,DRK,1,0)
D('chest',32,30,16,21,lambda:chestc(0)); D('chestO',32,36,16,26,lambda:chestc(1)); D('stash',32,30,16,21,lambda:chestc(0,PURP,STL)); D('mimicx',2,2,1,1,lambda:None)
RS=mk('rs','#5a5c78','#8a8ca8',scale=4,rough=.9,bump=.8,bs=12)
D('rune',28,42,14,33,lambda:(newg(),[ico(.2*math.cos(a),.15*math.sin(a),.02,.06,RK,2,.25) for a in range(7)],bxx(0,0,.42,(.32,.16,.80),RS,(.03,.04,0),.06),bxx(0,-.085,.50,(.05,.012,.30),EMP,bev=.003),bxx(0,-.085,.56,(.20,.012,.035),EMP,bev=.003),bxx(-.07,-.085,.40,(.035,.012,.10),EMP,bev=.003),bxx(.07,-.085,.40,(.035,.012,.10),EMP,bev=.003)))
D('shrine',38,46,19,35,lambda:(newg(),[con(0,0,.09*i,(.42,.32)[i],(.40,.30)[i],.09,LAV,6,bev=.015,g=f's{i}') for i in(0,1)],con(0,0,.18,.125,.09,.52,LAV,6,bev=.01),con(0,0,.69,.17,.15,.08,LAV,6,bev=.01),con(0,0,.77,.15,.17,.03,GOLD,6,bev=.005),[bxx(0,-.105,.3+.12*i,(.03,.012,.06),EMB,bev=.002) for i in range(3)]))
for st,m in(('on',EMB),('used',LAV),('off',EMO)): D('SG_'+st,16,22,8,19,lambda m=m:(con(0,0,.02,.005,.095,.15,m,6),con(0,0,.17,.095,.005,.24,m,6)))
def wallb():
    newg(); r=0
    for row,(n,z) in enumerate(((5,.09),(4,.25),(5,.41),(3,.57))):
        for i in range(n): bxx((i-(n-1)/2)*.23+random.uniform(-.01,.01),random.uniform(-.02,.02),z,(.215,.26,.15),random.choice(COB),(0,0,random.uniform(-.06,.06)),.022)
    [ico(random.uniform(-.6,.6),-.2+random.uniform(-.08,.05),.03,random.uniform(.04,.08),RK,2,.25) for _ in range(7)]
D('wall',46,40,23,30,wallb)
def vault(op):
    newg(); bxx(0,.05,.36,(.86,.42,.72),COB[2],bev=.04); bxx(0,.05,.75,(.94,.5,.09),COB[0],bev=.02); [bxx(a*.36,-.17,.36,(.12,.06,.72),COB[1],bev=.02) for a in(-1,1)]
    if op: bxx(0,-.17,.32,(.50,.06,.60),DRK,bev=.02); [bxx(0,-.21-.05*i,.12-.05*i,(.46,.07,.05),RK,bev=.01) for i in range(3)]; light(0,-.32,.3,2.5,(1,.7,.3),.05); bxx(.36,-.30,.33,(.05,.34,.58),GOLD,(0,0,.3),.012)
    else: bxx(0,-.17,.33,(.52,.08,.60),IRN,bev=.02); bxx(0,-.20,.33,(.44,.06,.52),GOLD,bev=.02); con(0,-.24,.33,.11,.11,.03,IRN,20,(math.pi/2,0,0)); [ln((0,-.26,.345),(.13*math.cos(a),-.26,.345+.13*math.sin(a)),.012,STL) for a in(0,1.57,3.14,4.71)]; [ico(a*.19,-.235,b,.02,IRN,1,0) for a in(-1,1) for b in(.12,.33,.54)]
D('vault',44,44,22,32,lambda:vault(0)); D('vaultO',44,44,22,32,lambda:vault(1))
IB=mk('icb','#7ab8dc','#d0eefa',scale=2,rough=.06,bump=.2,bs=5,em=.08)
D('ice',42,42,21,30,lambda:(newg(),ico(0,.02,.32,.36,IB,1,.16,(1,.9,1.05),sm=False),ico(.27,-.1,.12,.16,IB,1,.2,sm=False),ico(-.28,-.08,.1,.14,IB,1,.2,sm=False),bxx(.02,.0,.3,(.05,.05,.3),IRN,(0,.5,0),.01),[ico(random.uniform(-.4,.4),-.2+random.uniform(-.05,.1),.02,.08,SN,3,.2,(1.3,1,.4)) for _ in range(6)]))
D('boulder',44,42,22,30,lambda:(newg(),ico(0,.02,.33,.40,RK,3,.24,(1.05,.95,.92),sm=False),ico(.33,-.14,.10,.14,RK,2,.3,sm=False),ico(-.30,-.17,.07,.1,RK,2,.3,sm=False),[ico(-.1+random.uniform(-.2,.2),.05,.64+random.uniform(-.03,.0),.08,GMOSS,2,.3,(1.4,1.2,.35)) for _ in range(4)]))
def cavem(lit,done=0):
    newg(); 
    for x,y,z,r in((-.40,.02,.20,.27),(.40,.02,.20,.28),(-.26,.08,.48,.24),(.27,.08,.48,.25),(0,.12,.60,.27),(-.52,-.08,.10,.14),(.54,-.1,.1,.13),(0,.3,.35,.4)): ico(x,y,z,r,RK,3,.32,sm=False)
    if done: [ico(random.uniform(-.24,.24),-.12+random.uniform(-.08,.05),random.uniform(.06,.36),random.uniform(.10,.17),RK,2,.3,sm=False) for _ in range(12)]
    else: con(0,-.12,.22,.235,.235,.10,DRK,20,(math.pi/2,0,0)); bxx(0,-.135,.08,(.45,.10,.2),DRK,bev=.01); [ln((a*.24,-.2,0),(a*.22,-.2,.44),.028,WO) for a in(-1,1)]; ln((-.29,-.2,.45),(.29,-.2,.45),.03,WO)
    [ico(random.uniform(-.4,.4),.04,.72+random.uniform(-.12,.06),.09,GMOSS,2,.3,(1.4,1,.4)) for _ in range(5)]
    if lit: [(ln((a*.36,-.24,.16),(a*.40,-.30,.34),.018,WO),fire(a*.40,-.30,.34,.42)) for a in(-1,1)]
D('cave',58,48,29,34,lambda:cavem(0)); D('cavelit',58,48,29,34,lambda:cavem(1)); D('cavedone',58,48,29,34,lambda:cavem(0,1))
def tent():
    newg(); n=9; apex=V((0,.02,.80)); 
    P=[V((.52*math.cos(a),.40*math.sin(a),.0)) for a in[i/12*6.283 for i in range(12)]]
    for i in range(12):
        a,b=P[i],P[(i+1)%12]
        if i in(8,): continue
        A=[a.lerp(apex,.0),b.lerp(apex,.0),b.lerp(apex,.5)*1.0+V((0,0,-.05)),a.lerp(apex,.5)+V((0,0,-.05)),apex]; obj(A,[(0,1,2,3),(3,2,4)],CLOTHR if i%2 else SAN[1],g=f't{i%2}')
    ico(0,.04,.25,.17,DRK,2,0,(1.1,.8,1.5)); ln((0,.02,.75),(0,.02,.98),.016,WD2); obj([(0,.02,.97),(.18,.01,.92),(0,.02,.86)],[(0,1,2)],GOLD); [ln(p*1.0+V((0,0,.02)),p*1.22,.007,ROPE) for p in P[::2]]
    bxx(.42,-.40,.10,(.34,.16,.05),WO,bev=.01); [ln((.42+a*.14,-.40,0),(.42+a*.14,-.40,.09),.016,WD2) for a in(-1,1)]; [bottle(.32+.09*i,-.42,.165,.9,[EMR,EMB,EMG][i]) for i in range(3)]; crate(-.36,-.42,0,.9,.3); barrel(-.16,-.46,0,.7)
D('tent',56,52,26,38,tent)
D('brazier',28,34,14,26,lambda:([ln((.15*math.cos(a),.13*math.sin(a),0),(.05*math.cos(a),.05*math.sin(a),.36),.018,IRN) for a in(.5,2.6,4.7)],con(0,0,.30,.09,.19,.13,IRN,18),con(0,0,.43,.20,.20,.025,GOLD,18),con(0,0,.42,.16,.16,.03,DRK,18),[ico(random.uniform(-.1,.1),random.uniform(-.1,.1),.455,.04,BK,1,.2) for _ in range(9)]))
D('gemvein',42,38,21,27,lambda:(pile(2,None,CAV),[con(x,y,z,.05,.055,h,PU,6,(0,t,0)) or con(x+math.sin(t)*h*.98,y,z+h*math.cos(t)*.98,.055,0,.09,PU,6,(0,t,0)) for x,y,z,h,t in((-.12,-.05,.24,.22,-.35),(.10,-.04,.30,.22,.3),(0,-.16,.18,.18,0),(.25,-.12,.14,.14,.55),(-.27,-.1,.12,.13,-.5))]))
def stal(v):
    newg()
    for x,y,r,h in ([(-.32,.04,.12,.46),(-.1,-.1,.09,.28),(.2,.05,.15,.66),(.40,-.1,.07,.22)] if v else [(.3,.04,.13,.58),(.05,-.12,.08,.26),(-.18,.06,.14,.48),(-.40,-.08,.07,.2)]): con(x,y,-.02,r,r*.12,h,CAV,9,(random.uniform(-.05,.05),random.uniform(-.05,.05),0)); ico(x,y,0,r*1.15,CAV,2,.25,(1,1,.35))
for v in(0,1): D(f'stalag{v}',46,44,23,33,lambda v=v:stal(v))
GCAP=mk('gcap','#1a9a90','#60e8d8',scale=6,rough=.35,em=.7,bump=0)
for u in(1,2): D(f'shroom{u}',38,32,19,23,lambda u=u:(newg(),[(ln((x,y,0),(x+t*.05,y,h),r*.32,BONE,r*.24),ico(x+t*.05,y,h,r,GCAP,3,.05,(1,1,.62)),[ico(x+t*.05+r*.6*math.cos(a),y-r*.5,h+r*.3*math.sin(a*2)+.02,r*.12,BONE,1,0) for a in(.8,1.6,2.4)]) for x,y,h,r,t in((-.20,.02,.24,.13,-1),(.10,-.06,.32,.16,1),(-.03,.12,.18,.09,0),(.30,.03,.16,.09,1))[:u+2]]))
def cdoor(op):
    newg(); [(bxx(a*.36,0,.42,(.20,.24,.84),COB[2],bev=.03),con(a*.36,-.14,.0,.07,.0,.24,PU,6,(0,a*.2,0))) for a in(-1,1)]; bxx(0,0,.92,(.98,.28,.18),COB[0],bev=.03); con(0,-.12,.94,.0,.06,.05,EMB,6); con(0,-.12,.99,.06,.0,.08,EMB,6)
    if op: bxx(0,.02,.42,(.52,.02,.82),mk('por','#8ae0ff','#e8fbff',scale=3,em=2.2,bump=0),bev=.002); light(0,-.4,.4,6,(.6,.9,1),.1)
    else: shards(5,CRB,1.35,False)
D('cdoor',50,52,25,40,lambda:cdoor(0)); D('cdoorO',50,52,25,40,lambda:cdoor(1))
def lair(op):
    newg()
    for x,y,h,r,t in((-.44,0,.92,.16,.16),(.44,0,.92,.16,-.16),(0,.16,1.2,.2,0),(-.62,-.08,.5,.10,.3),(.62,-.08,.5,.10,-.3),(-.24,.12,1.0,.14,.08),(.25,.12,1.0,.14,-.08)): con(x,y,-.03,r,r*.08,h,OBS,5,(0,-t,0))
    [ico(.62*math.cos(a),.3*math.sin(a),.02,random.uniform(.05,.12),OBS,1,.3,sm=False) for a in[i*.6 for i in range(11)]]; [ico(a*.23,-.14,.52,.045,BONE,2,.1) for a in(-1,1)]
    con(0,-.13,.26,.24,.24,.06,DRK if not op else EMR,20,(math.pi/2,0,0)); bxx(0,-.13,.1,(.46,.06,.24),DRK if not op else EMR,bev=.01)
    if op: light(0,-.45,.3,16,(1,.25,.1),.1); [ico(random.uniform(-.18,.18),-.2,.03,.04,EMO,1,.2) for _ in range(6)]
    else: con(0,-.17,.28,.15,.15,.02,EMP,20,(math.pi/2,0,0)); con(0,-.185,.28,.12,.12,.02,OBS,20,(math.pi/2,0,0))
D('lair0',56,62,28,46,lambda:lair(0)); D('lair1',56,62,28,46,lambda:lair(1))
D('grave',30,32,15,23,lambda:(newg(),ico(0,-.05,.0,.26,SOILT,3,.15,(1,.8,.3)),bxx(0,.08,.22,(.26,.09,.34),RK,(.05,.04,0),.02),con(0,.035,.385,.13,.13,.09,RK,18,(math.pi/2+.05,0,0)),bxx(0,.025,.30,(.03,.02,.16),COB[2],bev=.004),bxx(0,.025,.33,(.11,.02,.03),COB[2],bev=.004),[ico(-.18+.06*i,-.16,.08,.025,FL[i%3],1,0) for i in range(3)]))
D('stump',26,20,13,14,lambda:(con(0,0,0,.14,.115,.17,BK,12),con(0,0,.17,.11,.11,.012,mk('cut','#c89a5c','#e0bc84',scale=14,rough=.9),14),[con(.12*math.cos(a),.12*math.sin(a),-.02,.05,.01,.1,BK,6) for a in(0,1.3,2.6,4,5.2)]))
def cliff(v):
    newg(); [ico(x,y,z,r,RK,3,.26,(1,1,1.15),sm=False) for x,y,z,r in((0,.05,.32,.46),(-.30,-.05,.22,.30),(.30,-.03,.24,.31),(.05*(1 if v else -1),-.22,.16,.28),(-.2,.1,.62,.30),(.2,.1,.62,.30),(0,-.02,.66,.33))]; ico(0,.05,.86,.44,B['m']['top'],3,.1,(1.02,.86,.22)); P=[(.40*math.cos(a)*u,.05+.33*math.sin(a)*u,.93) for a,u in((random.random()*6.28,random.random()**.5) for _ in range(330))]; blades('m',P,.10); [ico(random.uniform(-.45,.45),-.32,.03,random.uniform(.05,.1),RK,2,.3,sm=False) for _ in range(6)]
for v in(0,1): D(f'cliff{v}',58,70,29,46,lambda v=v:cliff(v))
def sigil(lit):
    newg(); con(0,0,0,.50,.46,.07,COB[2],26,bev=.01); con(0,0,.07,.34,.32,.05,COB[1],26,bev=.01)
    for i in range(6): a=i/6*6.283+.3; bxx(.42*math.cos(a),.36*math.sin(a),.22,(.10,.10,.34),RS,(random.uniform(-.06,.06),random.uniform(-.06,.06),a),.02); bxx(.42*math.cos(a),.36*math.sin(a)-.055,.25,(.03,.012,.12),EMP if lit else CAV,(0,0,0),.002)
    bxx(0,0,.125,(.05,.30,.012),EMP if lit else CAV,bev=.002); bxx(0,.02,.125,(.26,.05,.012),EMP if lit else CAV,bev=.002); lit and light(0,-.1,.4,5,(.75,.35,1),.1)
D('sigil',46,36,23,24,lambda:sigil(0)); D('sigilL',46,36,23,24,lambda:sigil(1))
def skull(x,y,z,s,m=None):
    m=m or BONE; ico(x,y,z+.09*s,.10*s,m,3,.05,(1,1.05,.95)); bxx(x,y-.06*s,z+.03*s,(.11*s,.09*s,.07*s),m,bev=.02*s); [ico(x+a*.038*s,y-.088*s,z+.085*s,.027*s,DRK,2,0) for a in(-1,1)]; ico(x,y-.105*s,z+.055*s,.012*s,DRK,1,0); [bxx(x-.036*s+.024*s*i,y-.105*s,z+.012*s,(.016*s,.012*s,.028*s),m,bev=.002) for i in range(4)]
def bonel(a,b,s): ln(a,b,.017*s,BONE); [ico(p[0],p[1]+d*s,p[2],.028*s,BONE,2,0) for p in(a,b) for d in(-.018,.018)]
D('bones',44,28,22,18,lambda:(newg(),skull(-.08,-.02,0,1.35),bonel((-.46,.02,.03),(-.2,-.12,.03),1),bonel((.14,-.12,.03),(.46,.0,.04),1),[ln((.16+.07*i,.10,0),(.20+.07*i,.03,.17),.014,BONE,.008) for i in range(4)],bonel((.05,.12,.03),(.3,.16,.03),.9),crate(.38,.1,0,.6,.5)))
def den():
    newg(); con(0,0,.0,.52,.46,.02,DRK,26); [(ln((.48*math.cos(a),.36*math.sin(a),0),(.42*math.cos(a),.32*math.sin(a),.28),.03,BONE,.006)) for a in[i/14*6.283 for i in range(14)]]; [ico(.52*math.cos(a),.40*math.sin(a),.02,random.uniform(.05,.1),CAV,2,.3) for a in[i/16*6.283 for i in range(16)]]; skull(.30,-.22,.0,1.2); bonel((-.3,-.25,.03),(-.05,-.34,.04),1)
D('den',52,36,26,22,den)
def bridgeo():
    newg(); [bxx(-.66+.095*i,0,.02-.035*math.sin(math.pi*i/14),(.082,.40,.035),WO,(0,random.uniform(-.05,.05),random.uniform(-.04,.04)),.008) for i in range(15)]
    for y in(-.19,.19):
        [ln((a*.70,y,-.08),(a*.70,y,.34),.03,WD2) for a in(-1,1)]; pt=[V((-.70+1.4*i/10,y,.31-.12*math.sin(math.pi*i/10))) for i in range(11)]; [ln(pt[i],pt[i+1],.012,ROPE) for i in range(10)]; [ln(pt[i],pt[i]*1+V((0,0,-.2)),.006,ROPE) for i in(2,4,6,8)]
D('bridge',62,38,31,22,bridgeo)
D('ladder',26,54,13,40,lambda:([ln((a*.14,-.02,0),(a*.12,.30,1.05),.026,WO) for a in(-1,1)],[ln((-.14,.01+.045*i,.10+.15*i),(.14,.01+.045*i,.10+.15*i),.018,WO) for i in range(7)]))
for v in(0,1): D(f'lily{v}',46,28,23,15,lambda v=v:(newg(),[(con(x,y,-.08,.13*s_,.13*s_,.012,B['m']['leaf'][1],18),[ (ico(x+.03*math.cos(a),y+.03*math.sin(a),-.03,.035,FL[2 if v else 0],2,0,(1,1,1.4))) for a in(0,1.6,3.1,4.7)] if i==v else 0) for i,(x,y,s_) in enumerate(((-.34,.06,1),(.28,-.16,.9),(-.06,-.24,.75),(.36,.18,.6)))]))
D('raft',42,44,21,28,lambda:([con(-.32,-.21+.105*i,.0,.055,.055,.64,WO,12,(0,math.pi/2,0)) if 0 else ln((-.32,-.21+.105*i,.0),(.32,-.21+.105*i,.0),.054,WO) for i in range(5)],[ln((a*.2,-.26,.05),(a*.2,.26,.05),.02,ROPE) for a in(-1,1)],ln((0,.02,0),(0,.02,.78),.022,WD2),ln((-.2,.02,.70),(.22,.02,.70),.014,WD2),obj([(-.18+.4*i/5,.0-.06*math.sin(math.pi*i/5),.69-.46*j/4) for j in range(5) for i in range(6)],[(j*6+i,j*6+i+1,j*6+i+7,j*6+i+6) for j in range(4) for i in range(5)],PLA,True)))
D('ropeup',26,66,13,56,lambda:(con(0,0,-.005,.24,.22,.02,DRK,20),[ico(.24*math.cos(a),.2*math.sin(a),.01,.05,CAV,2,.3) for a in[i/10*6.283 for i in range(10)]],ln((-.07,0,0),(-.07,0,1.8),.014,ROPE),ln((.07,0,0),(.07,0,1.8),.014,ROPE),[ln((-.09,0,.1+.16*i),(.09,0,.1+.16*i),.017,WO) for i in range(11)]))
D('spikes',42,28,21,19,lambda:[(con(x,y,0,.045,.0,.30,STL,8),con(x,y,-.01,.06,.05,.03,IRN,10)) for x in(-.36,-.18,0,.18,.36) for y in(-.1,.1)])
def vines(u):
    newg(); [ln((a*.28,0,0),(a*.27,0,.72),.03,BK) for a in(-1,1)]; ln((-.34,0,.72),(.34,0,.72),.028,BK); P=[]
    for q in range(u*4+2):
        x=-.25+.5*q/(u*4+1); L=random.uniform(.32,.6); pt=[V((x+.03*math.sin(i*1.3+q),-.02-.02*math.sin(i+q),.72-L*i/6)) for i in range(7)]; [ln(pt[i],pt[i+1],.012,B['m']['leaf'][0]) for i in range(6)]; P+=[(p+V((random.uniform(-.03,.03),-.02,random.uniform(-.03,.03))),V((random.uniform(-.5,.5),-1,.4))) for p in pt for _ in range(5)]
    P+=[(V((random.uniform(-.34,.34),random.uniform(-.05,.05),.75+random.uniform(-.03,.05))),V((0,-.3,1))) for _ in range(130)]; cards(P,B['m']['leaf'],.034,'v')
for u in(1,2): D(f'vines{u}',36,42,18,33,lambda u=u:vines(u))
D('rubble',40,24,20,15,lambda:(newg(),[ico(*inh(.42,1),random.uniform(.0,.05),random.uniform(.04,.12),random.choice((RK,SOILT,COB[2])),2,.32,sm=False) for _ in range(20)]))
def arch(op):
    newg(); [bxx(a*.31,0,.16+.29*i,(.22,.24,.28),COB[i%3],(0,0,random.uniform(-.04,.04)),.025) for a in(-1,1) for i in range(3)]; bxx(0,0,.97,(.92,.28,.17),RS,bev=.03); [bxx(-.27+.18*i,-.145,.97,(.045,.01,.08),EMP,bev=.002) for i in range(4)]
    if not op:
        bxx(0,.02,.44,(.42,.10,.86),RS,bev=.015); [(bxx(-.09+.18*(i%2),-.035,.28+.3*(i//2),(.11,.02,.17),CAV,bev=.01),bxx(-.09+.18*(i%2),-.047,.28+.3*(i//2),(.03,.01,.10),EMP,bev=.002)) for i in range(4)]
D('runedoor',46,52,23,40,lambda:arch(0)); D('runeopen',46,52,23,40,lambda:arch(1))
def rstone(r): newg(); ico(0,0,0,.2,GMOSS,3,.2,(1.2,.9,.3)); bxx(0,.02,.27,(.32,.15,.54),RS,(.06,.03,0),.07); con(0,-.055,.32,.11,.11,.012,EMP if r else CAV,20,(math.pi/2+.06,0,0)); con(0,-.062,.32,.085,.085,.012,RS,20,(math.pi/2+.06,0,0))
D('runestone',30,36,15,26,lambda:rstone(0)); D('runestoneR',30,36,15,26,lambda:rstone(1))
for pr in(0,1): D(f'plate{pr}',36,26,18,14,lambda pr=pr:(con(0,0,0,.40,.38,.05,COB[2],6,bev=.01),con(0,0,.01 if pr else .05,.31,.29,.045,GOLD if pr else LAV,6,bev=.01),con(0,0,.056 if pr else .096,.12,.12,.006,EMY if pr else COB[0],18)))
def pgate(op):
    newg(); [(bxx(a*.38,0,.46,(.15,.20,.92),COB[1],bev=.02),con(a*.38,0,.92,.11,.0,.14,COB[0],4,(0,0,.78))) for a in(-1,1)]; bxx(0,0,.93,(.66,.16,.11),COB[0],bev=.02); z=.80 if op else .42; h=.14 if op else .82
    [ln((-.26+.13*i,0,z-h/2),(-.26+.13*i,0,z+h/2),.018,IRN) for i in range(5)]; [ln((-.3,0,z+k*h),(.3,0,z+k*h),.013,IRN) for k in(-.3,.3)]; [con(-.26+.13*i,0,z-h/2-.05,.0,.02,.05,IRN,6) for i in range(5)]
D('pgate',46,52,23,40,lambda:pgate(0)); D('pgateopen',46,52,23,40,lambda:pgate(1))
def scales(ok):
    newg(); con(0,0,0,.2,.16,.07,GOLD,20,bev=.01); ln((0,0,.05),(0,0,.80),.026,GOLD); ico(0,0,.83,.04,GOLD,2,0); t=0 if ok else .07
    ln((-.36,0,.74+t),(.36,0,.74-t),.018,GOLD)
    for a in(-1,1):
        z=.74-a*t; [ln((a*.36,0,z),(a*.36+.12*math.cos(b),.12*math.sin(b),z-.34),.005,IRN) for b in(.5,2.6,4.7)]; con(a*.36,0,z-.37,.08,.14,.04,GOLD,20)
    bxx(-.36,0,.74+t-.27,(.12,.10,.10),RK,bev=.02); ok and bxx(.36,0,.74-t-.27,(.12,.10,.10),IRN,bev=.02)
D('scales',44,46,22,35,lambda:scales(0)); D('scalesdone',44,46,22,35,lambda:scales(1))
D('altar',46,36,23,25,lambda:(newg(),bxx(0,0,.05,(.80,.44,.10),COB[2],bev=.02),bxx(0,0,.22,(.64,.32,.26),RS,bev=.02),bxx(0,0,.37,(.76,.40,.07),LAV,bev=.02),[(con(-.26+.26*i,0,.40,.04,.075,.07,IRN,14),con(-.26+.26*i,0,.465,.06,.06,.01,DRK,14)) for i in range(3)],[bxx(-.2+.2*i,-.165,.22,(.05,.012,.10),EMP,bev=.002) for i in range(3)]))
MIR=mk('mir','#d8ecf4','#ffffff',rough=.02,metal=1,bump=0)
D('mirrors',44,42,22,30,lambda:(newg(),[(con(x,y,0,.10,.07,.05,IRN,12),ln((x,y,.04),(x,y,.34),.018,IRN),con(x,y-.0,.50,.155,.155,.03,GOLD,8,(math.pi/2,0,rz)),con(x-.02*math.sin(-rz),y-.022,.50,.125,.125,.02,MIR,8,(math.pi/2,0,rz))) for x,y,rz in((-.34,.04,.5),(0,.14,0),(.34,.02,-.5))]))
TW=[BK,WD2,WO]
def nestd(egg):
    newg(); [ln((r*math.cos(a),r*.86*math.sin(a),z),(r*math.cos(a+s_),r*.86*math.sin(a+s_),z+random.uniform(-.03,.05)),random.uniform(.014,.026),random.choice(TW)) for a,s_,z,r in((random.random()*6.28,random.uniform(.35,.8),random.uniform(.02,.17),random.uniform(.38,.55)) for _ in range(150))]; con(0,0,0,.42,.40,.05,SOILT,20); skull(.42,-.34,0,.8); bonel((-.5,-.32,.03),(-.28,-.42,.03),.9)
    if egg: em_=mk('egg','#1f6a48','#4ab880',scale=9,rough=.3,bump=.8,bs=20); ico(0,-.02,.24,.17,em_,4,0,(1,1,1.35)); [ico(.17*math.cos(a)*math.cos(b),-.02+.17*math.sin(a)*math.cos(b),.24+.23*math.sin(b),.02,EMG,1,0) for a,b in((-1.5,.3),(-1.1,-.2),(-2,.0),(-1.7,.7),(-.8,.4),(-2.3,.5))]
D('dnest',52,38,26,23,lambda:nestd(0)); D('dnestE',52,44,26,29,lambda:nestd(1))
FLSH=mk('flsh','#5a2040','#96406e',scale=5,rough=.25,bump=.6,bs=10,sss=.2)
def nestm(done): newg(); [ico(.36*math.cos(a),.26*math.sin(a),.05,random.uniform(.12,.2),FLSH if not done else CAV,3,.3,(1,1,.75)) for a in[i/9*6.283 for i in range(9)]]; con(0,0,.0,.32,.30,.05,DRK,20); (not done) and ([ico(.19*math.cos(a),.13*math.sin(a),.12,.09,BONE,3,.05,(1,1,1.3)) for a in(0,1.3,2.6,3.9,5.1)],[ln((.40*math.cos(a),.3*math.sin(a),.1),(.34*math.cos(a),.24*math.sin(a),.44),.035,FLSH,.006) for a in(.4,1.5,2.6,3.7,5.8)],light(0,-.2,.4,4,(.9,.3,.8),.1))
D('nest',50,40,25,25,lambda:nestm(0)); D('nestdone',50,30,25,17,lambda:nestm(1))
for dn in(0,1): D(f'lever{dn}',32,36,16,26,lambda dn=dn:(newg(),bxx(0,0,.06,(.36,.24,.12),COB[2],bev=.02),bxx(0,0,.13,(.22,.10,.05),IRN,bev=.01),ln((0,0,.12),((.24 if dn else -.24),0,.50),.02,IRN),ico((.24 if dn else -.24),0,.52,.05,EMG if dn else CLOTHR,2,0)))
for dn in(0,1): D(f'pit{dn}',42,34,21,22,lambda dn=dn:(newg(),[ico(.32*math.cos(a),.26*math.sin(a),.04,.09,RK,2,.28) for a in[i/11*6.283 for i in range(11)]],con(0,0,0,.27,.25,.03,DRK,20),[ln((.2*math.cos(a),.16*math.sin(a),.02),(-.02*math.cos(a),-.02*math.sin(a),.16),.03,BK) for a in(0,1.3,2.5,3.8,5)],dn and light(0,-.1,.3,7,(1,.5,.15),.1)))
D('campfire',34,26,17,16,lambda:(newg(),[ico(.25*math.cos(a),.21*math.sin(a),.03,.06,RK,2,.28) for a in[i/10*6.283 for i in range(10)]],[ln((.17*math.cos(a),.14*math.sin(a),.02),(-.10*math.cos(a),-.08*math.sin(a),.12),.034,BK) for a in(.2,1.5,2.8,4.1,5.3)],[ico(random.uniform(-.09,.09),random.uniform(-.08,.08),.04,.03,EMO,1,.2) for _ in range(9)]))
D('lavap',58,38,29,20,lambda:(newg(),con(0,0,.005,.58,.58,.02,LAVA,30),[ico(.60*math.cos(a),.52*math.sin(a),.02,random.uniform(.06,.13),BUR,2,.32,sm=False) for a in[i/22*6.283 for i in range(22)]],[ico(*inh(.4,1),.03,random.uniform(.05,.1),BUR,2,.3,(1.3,1,.3)) for _ in range(5)]))
if __name__=='__main__':
    only=ARGV[1:]; t0=time.time(); n=0
    for i,(k,(w_,h_,ax,ay,f)) in enumerate(O.items()):
        if k=='mimicx' or (only and not any(k.startswith(o) for o in only)): continue
        random.seed(i*17+3); clear(); catcher(not k.startswith('SG_') and not k.startswith('lily') and k!='bridge')
        try: f()
        except Exception as e: log_(f'OBJERR {k} {e!r}'); import traceback; traceback.print_exc(); continue
        view(w_,h_,ax,ay,PX); shoot('O_'+k,40); n+=1
    log_(f'OBJS {n} {time.time()-t0:.0f}s')
