_a0=__import__('sys').argv[:]
exec(open('items.py').read().split("\nif __name__=='__main__':")[0])
WAL=mk('wal','#3c2212','#6e4424',scale=5,rough=.42,bump=.35,bs=16); WAL2=mk('wal2','#2a170c','#4c2e18',scale=6,rough=.5,bump=.4,bs=18); BRS=mk('brs','#a87420','#f0c458',scale=8,rough=.24,metal=.95,bump=.08); FEL=mk('felt','#17302a','#234438',scale=40,rough=1,bump=.6,bs=160); PAR=mk('parch','#d9c090','#f0dfb8',scale=3,rough=.95,bump=.25,bs=30); INK=mk('inkm','#4a2f1a',bump=0,rough=.9)
def top(w,h,px):   # straight down view, w x h units
    sc.render.resolution_x,sc.render.resolution_y=round(w*px),round(h*px); cam.data.ortho_scale=max(w,h); cam.rotation_euler=(0,0,0); cam.location=(0,0,40)
def slabr(w,h,r,z0,z1,m,bev=.05,cut=None,g=None):   # rounded rectangle block, optional hole
    def loop(W_,H_,R_,z): return [(sx*(W_/2-R_)+R_*math.cos(a),sy*(H_/2-R_)+R_*math.sin(a),z) for sx,sy,a0 in((1,1,0),(-1,1,1.5708),(-1,-1,3.1416),(1,-1,4.7124)) for a in[a0+i/8*1.5708 for i in range(9)]]
    n=36; L=[loop(w,h,r,z0),loop(w,h,r,z1-bev)]+[loop(w-2*bev*(1-math.cos(t)),h-2*bev*(1-math.cos(t)),max(.005,r-bev*(1-math.cos(t))),z1-bev+bev*math.sin(t)) for t in(.4,.8,1.2,1.5708)]
    if cut: cw,ch,cr=cut; L+=[loop(cw+2*bev*(1-math.cos(t)),ch+2*bev*(1-math.cos(t)),cr+bev*(1-math.cos(t)),z1-bev+bev*math.sin(t)) for t in(1.5708,1.0,.5,0)]+[loop(cw,ch,cr,z0)]
    vs=[p for l in L for p in l]; fs=[(k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i) for k in range(len(L)-1) for i in range(n)]
    if not cut: fs.append(tuple((len(L)-1)*n+i for i in range(n)))
    return obj(vs,fs,m,True,g)
def cornr(w,h,s=.34,z=.32):
    for sx in(-1,1):
        for sy in(-1,1):
            P=[(0,0),(s,0),(s*.86,-.13),(.15,-.15),(.13,-s*.86),(0,-s)]; vs=[(sx*(w/2+.012-x),sy*(h/2+.012+y),z) for x,y in P]; vs+=[(x,y,z-.1) for x,y,_ in vs]; o=obj(vs,[tuple(range(6))]+[(i,(i+1)%6,6+(i+1)%6,6+i) for i in range(6)],BRS); q=o.modifiers.new('b','BEVEL'); q.width=.02; q.segments=3; [ico(sx*(w/2-a),sy*(h/2-b),z+.0,.034,BRS,2,0) for a,b in((.075,.075),(s-.1,.07),(.07,s-.1))]
def panel(): slabr(3,3,.16,0,.30,WAL,.07,(2.52,2.52,.10)); slabr(2.56,2.56,.1,0,.22,BRS,.02,(2.46,2.46,.08)); cornr(3,3)
def slim(): slabr(2,2,.16,0,.24,WAL,.06,(1.72,1.72,.10)); slabr(1.74,1.74,.1,0,.18,BRS,.015,(1.67,1.67,.08))
def slot(on=0): slabr(1.6,1.6,.2,0,.2,WAL if not on else BRS,.05,(1.34,1.34,.13)); slabr(1.36,1.36,.13,-.2,-.12,WAL2,.02)
BT={k:mk('btn'+k,a,b,scale=3,rough=.32,bump=.12,bs=14) for k,(a,b) in dict(green=('#2f7a34','#4a9e48'),gold=('#b8791c','#dca238'),blue=('#2b6a9c','#478fc0'),purple=('#5e3c96','#7f5cbc'),stone=('#6c675e','#8d877b'),red=('#96302a','#bb4a40')).items()}
def btn(k): slabr(2.4,1.2,.26,0,.16,WAL2,.05); slabr(2.26,1.06,.21,.1,.30,BT[k],.075)
def rnd(on=0):
    con(0,0,0,1.0,1.0,.1,WAL2,64); P=[V((.90*math.cos(i/64*6.283),.90*math.sin(i/64*6.283),.14)) for i in range(65)]; [ln(P[i],P[i+1],.085,BRS if not on else EMY,n=12) for i in range(64)]; con(0,0,.1,.86,.84,.03,WAL,64)
def ring_(): P=[V((.90*math.cos(i/64*6.283),.90*math.sin(i/64*6.283),.14)) for i in range(65)]; [ln(P[i],P[i+1],.085,BRS,n=12) for i in range(64)]
def parch(): 
    n=96; rn=[random.uniform(-.022,.022) for _ in range(n)]; W_=1.42
    P=[]
    for i in range(n): t=i/n*4; k=int(t); f=t-k; a=-W_+2*W_*f; x,y=[(a,-W_),(W_,a),(-a,W_),(-W_,-a)][k]; P.append((x+rn[i],y+rn[(i*7)%n]))
    o=obj([(x,y,.06) for x,y in P]+[(x*1.0,y*1.0,0) for x,y in P],[tuple(range(n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],PAR); q=o.modifiers.new('b','BEVEL'); q.width=.02; q.segments=2
def tex(m): obj([(-4,-4,0),(4,-4,0),(4,4,0),(-4,4,0)],[(0,1,2,3)],m)
KIT=dict(panel=(panel,3.1,3.1,64),slim=(slim,2.08,2.08,56),slot=(slot,1.64,1.64,64),slotOn=(lambda:slot(1),1.64,1.64,64),**{'btn_'+k:((lambda k=k:btn(k)),2.44,1.24,70) for k in BT},round=(rnd,2.04,2.04,72),roundOn=(lambda:rnd(1),2.04,2.04,72),ring=(ring_,2.04,2.04,72),parch=(parch,2.96,2.96,64),t_felt=(lambda:tex(FEL),3,3,110),t_wood=(lambda:tex(WAL),3,3,110),t_parch=(lambda:tex(PAR),3,3,110))
# ---- icons
def star5(m,r=.42,d=.14): 
    P=[(rr*math.sin(i*.6283),rr*math.cos(i*.6283)) for i in range(10) for rr in[(r if i%2==0 else r*.45)]]; obj([(x,-.02,z) for x,z in P]+[(0,-d,0),(0,d,0)],[(i,(i+1)%10,10) for i in range(10)]+[((i+1)%10,i,11) for i in range(10)],m)
def heartm(m,s=1,x=0,z=0): 
    P=[(.028*s*16*math.sin(t)**3+x,.028*s*(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))+z) for t in[i/40*6.283 for i in range(40)]]; g=G(); n=40; vs=[]; 
    for k,(sc_,y) in enumerate(((1,0),(.9,-.10),(.65,-.17),(.3,-.20))): vs+=[(x+(a-x)*sc_,y,z+(b-z)*sc_) for a,b in P]
    obj(vs,[(k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i) for k in range(3) for i in range(n)]+[tuple(3*n+i for i in range(n))],m,True)
def flamem(s=1,ms=(EMR,EMO,EMY)):
    for k,(m,h,w,y) in enumerate(((ms[0],1.0,.40,0),(ms[1],.72,.28,-.16),(ms[2],.44,.17,-.27))):
        prof=[(0,0),(.12,.7),(.30,1),(.50,.82),(.72,.42),(.88,.16),(1,0)]; n=20; vs=[(w*s*r*math.cos(a)+.10*s*math.sin(t*3.1)*t,y+w*.6*s*r*math.sin(a),h*s*t) for t,r in prof for a in[i/n*6.283 for i in range(n)]]; obj(vs,[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(6) for i in range(n)],m,True)
def flake(): 
    CRB=S_C
    for i in range(6): a=i*1.0472; d=V((math.cos(a),0,math.sin(a))); ln((0,0,0),d*.46,.035,CRB); [ln(d*k,d*k+V((math.cos(a+s*.9),0,math.sin(a+s*.9)))*.14,.026,CRB) for k in(.22,.33) for s in(-1,1)]
    ico(0,-.02,0,.09,CRB,2,0)
def boltm(): P=[(.10,.52),(-.26,-.02),(-.03,-.02),(-.14,-.52),(.28,.10),(.05,.10),(.26,.52)]; o=obj([(x,-.08,z) for x,z in P]+[(x,.08,z) for x,z in P],[tuple(range(7))]+[(i,(i+1)%7,7+(i+1)%7,7+i) for i in range(7)],S_Y); q=o.modifiers.new('b','BEVEL'); q.width=.02; q.segments=2
def bookm(m): bxx(0,0,0,(.66,.16,.80),m,(0,0,.0),.03); bxx(.03,-.0,0,(.62,.12,.74),PLA,(0,0,0),.01); bxx(0,-.09,0,(.66,.04,.80),m,(0,0,0),.02); ln((-.33,-.02,-.4),(-.33,-.02,.4),.075,m); [bxx(x,-.115,z,(.12,.02,.12),BRS,(0,.78,0),.01) for x,z in((.24,.31),(.24,-.31),(-.18,.31),(-.18,-.31))]; con(0,-.12,0,.13,.13,.03,BRS,20,(math.pi/2,0,0)); ico(0,-.15,0,.07,EMB,2,0)
def anvil(): bxx(0,0,-.32,(.62,.4,.14),IRN,bev=.03); bxx(0,0,-.16,(.30,.28,.24),IRN,bev=.04); bxx(.04,0,.05,(.70,.34,.22),IRN,bev=.03); con(-.30,0,.05,.10,.0,.30,IRN,14,(0,-math.pi/2,0)); ln((.10,-.1,.22),(.46,-.24,.52),.035,WO); bxx(.06,-.08,.26,(.32,.16,.16),STL,(0,-.70,.3),.02)
def scroll(): bxx(0,0,0,(.56,.04,.70),PLA,(0,0,0),.01); [ln((-.34,0,z),(.34,0,z),.065,PLA) for z in(.37,-.37)]; [ico(s*.36,0,z,.06,BRS,2,0) for s in(-1,1) for z in(.37,-.37)]; [ln((-.18,-.03,.2-.12*i),(.18-.07*(i%2),-.03,.2-.12*i),.014,INK) for i in range(4)]
def mapm(): 
    for i in range(3): x=-.40+.27*i; z=.05*(i%2); obj([(x,-.05*(i%2),-.36),(x+.27,-.05*((i+1)%2),-.36),(x+.27,-.05*((i+1)%2),.36),(x,-.05*(i%2),.36)],[(0,1,2,3)],PLA)
    [ico(p,-.07,q,.025,CLOTHR,1,0) for p,q in((-.28,-.2),(-.16,-.12),(-.04,-.16),(.08,-.04),(.16,.06))]; [ln((.24-.07*s,-.07,.10),(.24+.07*s,-.07,.26),.025,CLOTHR) for s in(-1,1)]; obj([(-.30,-.055,.05),(-.14,-.055,.05),(-.10,-.055,.16),(-.20,-.055,.26),(-.32,-.055,.18)],[(0,1,2,3,4)],B['m']['leaf'][1])
def bagm(): IT['pack']()
def menum(): [bxx(0,0,z,(.70,.14,.13),BRS,(0,0,0),.05) for z in(.24,0,-.24)]
def bootm(): 
    g=G(); cap(g,V((-.12,0,.38)),V((-.10,0,-.08)),.17,.15); cap(g,V((-.10,0,-.12)),V((.22,0,-.20)),.16,.12); o=obj(g.v,g.f,LTH,True); con(-.12,0,.34,.20,.20,.10,WO,24); bxx(.05,0,-.35,(.62,.26,.07),DRK,bev=.02); [ln((-.56,0,z),(-.36,0,z),.022,EMY) for z in(.16,-.02,-.2)]
def swords(): [ (ln((s*-.34,-.02*s,-.36),(s*-.26,-.02*s,-.27),.04,LTH),ln((s*-.36,-.02*s,-.14),(s*-.14,-.02*s,-.34),.032,GOLD),obj([(s*-.24+a,-.05*s+y,-.25+b) for a,b,y in((-.045,.045*s,0),(.045,-.045*s,0),(s*.62-.02,.66,0),(0,0,-.03),(0,0,.03))],[(0,3,2),(3,1,2),(1,4,2),(4,0,2)],STL)) for s in(-1,1)]
def shieldm(): 
    P=[(-.36,.40),(0,.46),(.36,.40),(.36,.02),(.24,-.26),(0,-.46),(-.24,-.26),(-.36,.02)]; f=lambda k,y:[(x*k,y,z*k) for x,z in P]; obj(f(1,0)+f(1,-.06),[(i,(i+1)%8,8+(i+1)%8,8+i) for i in range(8)]+[tuple(range(8,16))],BRS); obj(f(.86,-.06)+[(0,-.18,.02)],[(i,(i+1)%8,8) for i in range(8)],BT['blue']); ln((0,-.17,.32),(0,-.14,-.30),.035,GOLD); ln((-.24,-.12,.08),(.24,-.12,.08),.035,GOLD)
def wandm(): ln((-.36,0,-.40),(.16,0,.18),.045,WO); con(.14,0,.16,.06,.075,.08,BRS,14); star5_=[ln(V((.28,-.02,.30)),V((.28+.26*math.cos(a),-.02,.30+.26*math.sin(a))),.03,EMP,.004) for a in[i*.785 for i in range(8)]]; ico(.28,-.02,.30,.10,EMP,2,0)
def cupm(): IT['trophy']()
def gearic(): shieldm(); ln((-.46,-.24,-.46),(-.34,-.24,-.34),.04,LTH); ln((-.44,-.24,-.20),(-.20,-.24,-.44),.032,GOLD); obj([(-.36,-.24,-.26),(-.26,-.24,-.36),(.46,-.24,.46),(-.31,-.29,-.31)],[(0,3,2),(3,1,2),(0,2,1)],STL)
def sat(n,a,b): return mk('sat'+n,a,b,scale=3,rough=.22,em=.28,bump=.05)
S_F=[sat('f0','#d83a10','#f05a18'),sat('f1','#f08a18','#ffa828'),sat('f2','#ffc830','#ffe070')]; S_Y=sat('y','#f0b010','#ffd83a'); S_G=sat('g','#1f9a3a','#4ad060'); S_B=sat('b','#1c78d8','#48a8f8'); S_C=sat('c','#58b8f0','#a8e4ff'); S_R=sat('r','#c01828','#e83a48')
UI=dict(sp_fire=lambda:flamem(1,S_F),sp_heal=lambda:heartm(S_G),sp_frost=flake,sp_bolt=boltm,sp_drain=lambda:(heartm(CLOTHR),[ico(-.1+.12*i,-.24,-.30-.10*(i%2),.06,S_R,2,0,(1,1,1.4)) for i in range(3)]),sp_charm=lambda:(heartm(mk('pnk','#e04a90','#ff90c0',rough=.2,em=.3,bump=0),.8,.05,0),ln((-.5,-.1,-.30),(.5,.1,.32),.03,GOLD),con(.44,.08,.28,.09,.0,.16,GOLD,8,(0,1.0,0))),sp_recall=lambda:([ln(P,Q,.06,S_B) for P,Q in zip(*(lambda p:(p[:-1],p[1:]))([V((.36*math.cos(t),0,.36*math.sin(t))) for t in[.9+i*.18 for i in range(29)]]))],con(.30,0,.24,.13,.0,.22,S_B,10,(0,2.4,0)),con(0,0,-.20,.0,.13,.16,S_C,6),con(0,0,-.04,.13,.0,.26,S_C,6)),
 u_menu=menum,u_craft=anvil,u_skills=lambda:star5(BRS),u_book=lambda:bookm(PURP),u_map=mapm,u_gear=gearic,u_attack=swords,u_defend=shieldm,u_magic=wandm,u_items=bagm,u_run=bootm,u_hall=cupm,u_log=scroll,u_music=lambda:([ico(x,0,-.32+z,.13,BRS,3,0,(1.25,.7,.9)) for x,z in((-.26,0),(.22,.08))],ln((-.14,0,-.30),(-.14,0,.34),.032,BRS),ln((.34,0,-.22),(.34,0,.42),.032,BRS),ln((-.14,0,.34),(.34,0,.42),.07,BRS)))
def title():
    m=BRS; font=bpy.data.fonts.load('/usr/share/fonts/truetype/google-fonts/ofl/bitter/Bitter[wght].ttf') if 0 else None; import glob
    fp=[f for f in glob.glob('/usr/share/fonts/truetype/google-fonts/**/*.ttf',recursive=True) if 'Alfa' in f or 'AlfaSlab' in f] or [f for f in glob.glob('/usr/share/fonts/truetype/google-fonts/**/*.ttf',recursive=True) if 'Poppins-Black' in f or 'Poppins-ExtraBold' in f or 'Poppins-Bold.ttf' in f]
    for t,y,s in(('HEX',.56,1.75),('ADVENTURE',-.62,1.42)):
        cu=bpy.data.curves.new(t,'FONT'); cu.body=t; cu.font=bpy.data.fonts.load(fp[0]); cu.size=s; cu.extrude=.13; cu.bevel_depth=.025; cu.bevel_resolution=3; cu.align_x='CENTER'; cu.align_y='CENTER'; cu.space_character=1.06
        o=bpy.data.objects.new(t,cu); o.location=(0,y,.42); sc.collection.objects.link(o); cu.materials.append(mk('ivo','#e8d8a8','#fff4d4',scale=5,rough=.35,bump=.1)); ALL.append(o); T_.append(o)
    slabr(6.3,2.7,.3,0,.30,WAL2,.08); slabr(6.0,2.4,.22,.2,.34,BRS,.02,(5.92,2.32,.2)); cornr(6.3,2.7,.42,.34)
T_=[]
if __name__=='__main__':
    only=_a0[1:]; t0=time.time()
    for i,(k,(f,w_,h_,px)) in enumerate(KIT.items()):
        if only and k not in only: continue
        random.seed(90+i); clear(); catcher(False); newg(); f(); top(w_,h_,px); shoot('K_'+k,48)
    for i,(k,f) in enumerate(UI.items()):
        if only and k not in only: continue
        random.seed(190+i); clear(); catcher(False); newg(); f(); fit(128,.14 if k not in('u_craft','u_hall') else .3); shoot('I_'+k,40)
    if not only or 'title' in only: clear(); catcher(False); newg(); title(); top(6.5,2.9,150); cam.location=(0,-6,40); cam.rotation_euler=(math.atan2(6,40),0,0); shoot('K_title',64)
    log_(f'UI {time.time()-t0:.0f}s')
