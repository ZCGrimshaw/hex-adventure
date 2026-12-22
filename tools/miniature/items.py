exec(open('hero.py').read().split("\nif __name__=='__main__':")[0]); _H=dict(globals()); 
_s=open('objs.py').read().split("if __name__=='__main__':")[0]; exec(_s)
cap=_H['cap']
def fit(px=128,pitch=.5,pad=1.10):
    bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); fw=V((0,math.cos(pitch),-math.sin(pitch))); up=V((0,math.sin(pitch),math.cos(pitch))); xs,ys=[],[]
    for o in sc.objects:
        if o.type!='MESH' or o.hide_render or not o.visible_camera or o.name.startswith('catch'): continue
        e=o.evaluated_get(dg); me=e.to_mesh(); 
        for v in me.vertices: p=o.matrix_world@v.co; xs.append(p.x); ys.append(p.dot(up))
        e.to_mesh_clear()
    cx,cy=(min(xs)+max(xs))/2,(min(ys)+max(ys))/2; s=max(max(xs)-min(xs),max(ys)-min(ys))*pad; sc.render.resolution_x=sc.render.resolution_y=px; cam.data.ortho_scale=s; cam.rotation_euler=(math.pi/2-pitch,0,0); cam.location=-fw*40+up*cy+V((cx,0,0))
def GM(n,c,c2=None,**k): return mk('it'+n,c,c2 or shade(c,.3),**k)
glass=GM('gl','#cfe4ee','#f4fbff',rough=.05,bump=0)
def pot(liq,em=0,s=1): m=GM('pq'+liq,liq,shade(liq,.35),rough=.06,bump=0,em=em); ico(0,0,.30,.29,m,4,0,(1,1,.92)); con(0,0,.53,.10,.085,.20,glass,24); con(0,0,.70,.125,.125,.04,glass,24); con(0,0,.72,.085,.10,.15,WO,18); con(0,0,.50,.115,.115,.035,ROPE,20); ico(-.11,-.23,.40,.035,SN,2,0,(1,.5,1.6))
def bombm(m,band,fz): ico(0,0,.32,.32,m,4,0); con(0,0,.60,.11,.11,.10,band,20); pts=[V((0,0,.68)),V((.04,0,.80)),V((.14,0,.88)),V((.25,0,.90))]; [ln(pts[i],pts[i+1],.022,ROPE) for i in range(3)]; ico(.28,0,.91,.07,fz,1,.35)
def fishm(m,b): newg(); [ico(x,0,z,r,m,4,.02,(1.15,.55,1)) for x,z,r in((-.24,0,.17),(-.12,.01,.23),(.02,.01,.24),(.16,.0,.18),(.28,0,.11),(.38,0,.07))]; obj([(.38,0,.0),(.72,0,.26),(.62,0,0),(.72,0,-.26)],[(0,1,2),(0,2,3)],b); obj([(-.10,0,.23),(.22,0,.20),(.20,0,.40)],[(0,1,2)],b); ico(-.30,-.09,.05,.045,EYEW,2,0); ico(-.31,-.125,.05,.024,DRK,2,0); [con(.0+.0*i-.12+.0,-.13,.02,.0,.0,.0,m,6) for i in range(0)]
def arrowm(hd_,glow=0): d=V((.62,0,.62)); a=V((-.55,0,-.55)); ln(a,a+d*1.55,.024,WO); t=a+d*1.55; con(t.x,t.y,t.z,.085,.002,.26,hd_,6,(0,math.pi/4,0)); [obj([a+d*(.04)+V((0,0,0)),a+d*.34,a+d*.24+n_*.13,a-d*.06+n_*.13],[(0,1,2,3)],CLOTHR if i%2 else SN) for i,n_ in enumerate((V((.7,0,-.7)),V((-.7,0,.7)),V((0,-1,0))))]
def headm(h): pass
def tool(h,L=1.0): ln((-.30,0,-.35),(.30,0,.45),.045,WO)
def bk(m,x=0,z=0): bxx(x,0,z+.14,(.66,.32,.28),m,(0,0,.35),.03)
IT=dict(berries=lambda:([ico(x,y,z,.17,BE,3,0) for x,y,z in((-.15,0,.17),(.17,.03,.18),(.02,-.16,.38))],[ln((x*.7,0,z+.12),(.02,.05,.72),.012,BK) for x,z in((-.15,.17),(.17,.18),(.02,.38))],cards([(V((.02+.05*i,0,.70)),V((.3*i,-1,.6))) for i in(-2,-1,0,1,2)]*2,B['m']['leaf'],.11,'v')),
 meat=lambda:(ico(-.08,0,.34,.30,GM('mt','#7a2e1c','#b85a34',rough=.35,bump=.5,bs=9),3,.12,(1.1,.9,1)),ln((.12,0,.16),(.42,0,-.10),.05,BONE),ico(.46,0,-.08,.065,BONE,2,0),ico(.41,0,-.15,.065,BONE,2,0)),fish=lambda:fishm(GM('fi','#5a86a8','#a8cce0',rough=.18,metal=.4,bump=.4,bs=22),GM('ff','#3a6a90')),cooked=lambda:(fishm(GM('fc','#8a4a1c','#d08a3c',rough=.4,bump=.5,bs=14),GM('fd','#6a3410')),[ln((-.12+.14*i,-.14,.15),(-.06+.14*i,-.14,-.12),.014,DRK) for i in range(3)]),
 water=lambda:(GM('wt','#2a8ac8','#8ad4f4',rough=.04,bump=0),con(0,0,.34,.265,.0,.52,CM_WT,28),ico(0,0,.28,.285,CM_WT,4,0),ico(-.12,-.22,.36,.04,SN,2,0,(1,.5,1.7))),wood=lambda:[logm(y,z) for y,z in((-.15,.13),(.15,.13),(0,.38))],stone=lambda:(ico(0,0,.28,.36,RK,2,.28,(1.1,1,.85),sm=False),ico(.34,-.2,.10,.13,RK,2,.3,sm=False)),
 hpot=lambda:pot('#c01a2a'),mpot=lambda:pot('#1a48d0'),rebirth=lambda:(pot('#e0a820',.5),[con(.29*math.cos(a),.29*math.sin(a),.30,.02,.0,.1,GOLD,6) for a in(4,5,5.6)]),frost=lambda:(pot('#6ac8f0',.2),),bomb=lambda:bombm(GM('bb','#16181e','#30343e',rough=.25,metal=.5,bump=.1),IRN,EMY),crbomb=lambda:(bombm(GM('cb','#1a4a88','#3a80c8',rough=.15,metal=.4,bump=.1),STL,CRB),[con(.14*x,-.27,.30+.1*y,.045,.0,.14,CRB,6,(1.2,0,0)) for x,y in((-1,0),(1,.4),(0,-1.2))]),smoke=lambda:(ico(0,0,.28,.28,GM('sm','#4a4e58','#7a808c',rough=.6),3,0),con(0,0,.52,.09,.09,.08,IRN,18),[ico(x,.02,z,r,GM('sk','#c8ccd4','#f0f2f6',rough=1),3,.12) for x,z,r in((-.12,.76,.13),(.10,.82,.15),(-.02,.98,.12))]),
 stew=lambda:(con(0,0,.0,.20,.40,.30,WO,30),con(0,0,.28,.42,.42,.05,WD2,30),con(0,0,.32,.37,.37,.02,GM('st','#9a4a14','#d07a2c',rough=.2),30),[ico(.2*math.cos(a),.2*math.sin(a),.35,.07,m,2,.2) for a,m in((.4,CLOTHR),(2,GM('ca','#e07a1a')),(3.6,GMOSS),(5,GM('po','#e0c88a')))]),bow=lambda:([ln(p,q,r,WO) for p,q,r in ((lambda P:[(P[i],P[i+1],.045-.0045*abs(i-6)) for i in range(12)])([V((.34-.42*math.cos(t)*1.0,0,.72*math.sin(t))) for t in[-1.45+2.9*i/12 for i in range(13)]]))],ln((.29,0,-.715),(.29,0,.715),.010,PLA),con(-.08,0,-.09,.06,.06,.18,LTH,16)),
 seestone=lambda:(con(0,0,0,.24,.18,.12,GOLD,24),ico(0,0,.36,.29,GM('ss','#3a2a8a','#a88af8',rough=.03,em=.5,scale=2,bump=0),4,0),ico(-.1,-.22,.46,.05,SN,2,0)),arrow=lambda:arrowm(STL),farrow=lambda:arrowm(EMO),iarrow=lambda:arrowm(CRB),parrow=lambda:arrowm(EMG),torch=lambda:(ln((-.1,0,-.5),(.08,0,.32),.05,WO),ico(.10,0,.40,.12,GM('tr','#5a4630','#8a6e4c',rough=1,bump=1),3,.1,(1,1,1.2))),ttorch=lambda:(ln((-.1,0,-.5),(.08,0,.30),.05,WO),ico(.10,0,.38,.11,DRK,3,.1),fire(.11,0,.38,1.5)),
 trophy=lambda:(con(0,0,0,.24,.20,.10,WD2,24),con(0,0,.10,.05,.06,.18,GOLD,18),con(0,0,.26,.10,.28,.36,GOLD,30),con(0,0,.61,.29,.29,.03,GOLD,30),[[ln(P[i],P[i+1],.025,GOLD) for i in range(6)] for P in[[V((s*(.25+.17*math.sin(t)),0,.44+.13*math.cos(t))) for t in[i/6*3.14 for i in range(7)]] for s in(-1,1)]],ico(0,-.24,.45,.06,EMR,2,0,(1,.4,1))),
 key=lambda:keym(GOLD,EMR),ckey=lambda:keym(CRB,CRB),vine=lambda:coil(B['m']['leaf'][1],1),rope=lambda:coil(ROPE,0),flint=lambda:(ico(-.08,0,.2,.28,FLN,1,.3,(1.1,.6,1.1),sm=False),ico(.3,-.15,.1,.13,FLN,1,.3,sm=False)),iron=lambda:[bxx(x,y,z,(.46,.22,.15),GM('ir','#6a7480','#a8b4c0',rough=.35,metal=.85,bump=.2),(0,0,r),.03) for x,y,z,r in((-.14,-.10,.08,.3),(.20,.14,.08,.3),(.04,.02,.24,-.5))],crystal=lambda:shards(5,CRB,1.0,False),
 pickaxe=lambda:(ln((-.36,0,-.40),(.26,0,.36),.045,WO),[[ln(P[i],P[i+1],.055-.007*i,IRON2,.055-.007*(i+1)) for i in range(5)] for P in[[V((.22,0,.32))+V((.76,0,-.64))*(s*.10*i)+V((-.64,0,-.76))*(.018*i*i) for i in range(6)] for s in(-1,1)]]),setrec=lambda:(bxx(0,0,.0,(.60,.04,.72),PLA,(.0,.0,.0),.01),[ln((-.33,0,z),(.33,0,z),.05,WO) for z in(.38,-.38)],[ln((-.18,-.03,.2-.13*i),(.18-.08*(i%2),-.03,.2-.13*i),.012,PURP) for i in range(4)],ico(.15,-.04,-.26,.06,CLOTHR,2,0,(1,.4,1))),antidote=lambda:pot('#2a9a3a'),
 degg=lambda:(ico(0,0,.36,.27,mk('egg2','#1f6a48','#4ab880',scale=9,rough=.3,bump=.8,bs=20),4,0,(1,1,1.32)),[ico(.27*math.cos(a)*math.cos(b),.27*math.sin(a)*math.cos(b),.36+.355*math.sin(b),.035,EMG,1,0) for a,b in((-1.5,.3),(-1.0,-.2),(-2,.0),(-1.7,.8),(-.8,.4),(-2.3,.5),(-1.4,-.6))]),clasp=lambda:(con(0,0,0,.33,.33,.07,GOLD,30,(math.pi/2,0,0)),con(0,-.06,0,.22,.22,.06,DRK,30,(math.pi/2,0,0)),ico(0,-.12,0,.14,EMR,2,0),[ico(.28*math.cos(a),-.08,.28*math.sin(a),.035,EMB,1,0) for a in[i/6*6.283 for i in range(6)]]),
 shovel=lambda:(ln((-.36,0,.48),(.10,0,-.12),.04,WO),ln((-.46,0,.41),(-.27,0,.56),.04,WO),obj([(.02,-.02,-.16),(.22,-.02,.0),(.46,-.02,-.30),(.42,0,-.52),(.20,-.02,-.44),(.05,.03,-.18),(.22,.03,-.02)],[(0,1,2,3,4)],STL)),obsidian=lambda:(ico(0,0,.28,.34,OBS,1,.3,(1,.8,1.1),sm=False),ico(.32,-.18,.10,.14,OBS,1,.3,sm=False)),potato=lambda:(ico(-.05,0,.2,.26,GM('pt','#9a6e38','#c89a5c',rough=.8,bump=.6,bs=14),4,.10,(1.35,.95,.85)),ico(.28,-.2,.12,.15,GM('pt2','#8a6030','#b88a50',rough=.8,bump=.6),3,.1,(1.3,1,.9))),ladder=lambda:O['ladder'][4](),raft=lambda:O['raft'][4](),
 beacon=lambda:(con(0,0,0,.24,.18,.12,LAV,6),con(0,0,.12,.09,.07,.30,LAV,6),con(0,0,.42,.02,.17,.16,CRB,6),con(0,0,.58,.17,.0,.34,CRB,6)),shroom=lambda:(ln((-.02,0,0),(0,0,.34),.10,BONE,.08),ico(0,0,.36,.30,GCAP,4,.04,(1,1,.62)),[ico(.18*math.cos(a),-.22,.44+.05*math.sin(a*3),.04,BONE,1,0) for a in(.6,1.5,2.4)]),hide=lambda:poly_hide(),bridge=lambda:([bxx(-.45+.15*i,0,0,(.13,.5,.05),WO,(0,0,random.uniform(-.05,.05)),.01) for i in range(7)],[ln((-.52,s*.18,.05),(.52,s*.18,.05),.025,ROPE) for s in(-1,1)]),
 brick=lambda:(bk(GM('br','#8a8478','#b4aea0',scale=5,bump=.6)),bk(GM('br','#8a8478','#b4aea0',scale=5,bump=.6),.12,.30)),sbrick=lambda:(bk(LAV),bxx(0,-.16,.15,(.30,.03,.12),EMP,(0,0,.35),.01)),pack=lambda:(ico(0,0,.36,.34,LTH,4,.05,(1,.75,1.05)),ico(0,-.24,.24,.18,GM('pk','#7a4e2a','#a06c3c',rough=.7,bump=.6),3,.05,(1.1,.6,.9)),ico(0,-.03,.58,.28,GM('pk2','#5a3620','#7e5230',rough=.7,bump=.6),3,.05,(1.1,.9,.45)),ln((-.30,0,.80),(.30,0,.80),.10,CLOTHR),[bxx(a*.12,-.31,.40,(.045,.05,.30),WD2,bev=.01) for a in(-1,1)],[bxx(a*.12,-.35,.34,(.06,.03,.05),GOLD,bev=.008) for a in(-1,1)]))
IT.update(skull=lambda:skull(0,0,0,3.2),skullD=lambda:skull(0,0,0,3.2,GM('sd','#24262e','#3a3d48',rough=.7)),gem=lambda:(con(0,0,0,.0,.40,.46,mk('gm2','#c030f0','#f09aff',scale=2,rough=.04,em=.35,bump=0),8),con(0,0,.46,.40,.22,.18,mk('gm2','#c030f0','#f09aff',scale=2,rough=.04,em=.35,bump=0),8)))
def logm(y,z):
    a=V((-.40,y-.10,z)); b=V((.40,y+.10,z)); c_=V((-.4,-.1,0)).normalized(); con(*((a+b)/2),.13,.13,.01,BK,16); [ico(*(a+(b-a)*t),.132,BK,2,.06) for t in(.25,.5,.75)]; g=G(); cone(g,a,b,.135,.135,18); obj(g.v,g.f,BK,False); g=G(); cone(g,a,a+(a-b)*.012,.115,.115,18); obj(g.v,g.f,CUT,False); g=G(); cone(g,a,a+(a-b)*.018,.045,.045,12); obj(g.v,g.f,WD2,False)
CM_WT=GM('wt','#2a8ac8','#8ad4f4',rough=.04,bump=0); CUT=mk('cut2','#c89a5c','#e0bc84',scale=14,rough=.9); IRON2=GM('ir2','#6a7480','#b0bcc8',rough=.3,metal=.85,bump=.1)
def ringpts(r,n=18,x=0,z=0): return [V((x+r*math.cos(i/n*6.283),0,z+r*math.sin(i/n*6.283))) for i in range(n+1)]
def keym(m,gm): P=ringpts(.20,18,-.26,.30); [ln(P[i],P[i+1],.05,m) for i in range(18)]; d=V((.7,0,-.72)); o=V((-.12,0,.16)); ln(o,o+d*.75,.045,m); n_=V((.72,0,.7)); [ln(o+d*k,o+d*k+n_*l,.036,m) for k,l in((.55,.17),(.70,.21))]; ico(-.26,-.03,.30,.10,gm,2,0,(1,.6,1))
def coil(m,lf):
    for k in range(4): P=[V((.34*math.cos(t)*(1-.03*k),.34*math.sin(t)*(1-.03*k),.06+.10*k)) for t in[i/28*6.283 for i in range(29)]]; [ln(P[i],P[i+1],.058,m,n=8) for i in range(28)]
    ln((.33,0,.36),(.52,-.25,.05),.052,m); lf and cards([(V((.36*math.cos(a),.36*math.sin(a),.08+.1*(i%4))),V((math.cos(a),math.sin(a),.5))) for i,a in enumerate([j*.35 for j in range(36)])],B['m']['leaf'],.08,'v')
def poly_hide(): m=GM('hd','#7a5232','#a87a50',rough=.95,bump=.7,bs=30); poly([(-.12,.52),(.12,.52),(.2,.36),(.48,.42),(.42,.18),(.3,.0),(.46,-.30),(.26,-.36),(.10,-.30),(0,-.50),(-.10,-.30),(-.26,-.36),(-.46,-.30),(-.3,.0),(-.42,.18),(-.48,.42),(-.2,.36)],.05,m,.05)
def ringm(): 
    P=[V((.27*math.cos(i/32*6.283),0,.27+.27*math.sin(i/32*6.283))) for i in range(33)]; [ln(P[i],P[i+1],.055,GREY,n=10) for i in range(32)]; con(0,0,.52,.07,.13,.09,GOLD,12); 
def ringg(): con(0,0,.57,.10,.155,.08,mk('rgem','#a0a0a0','#f0f0f0',scale=2,rough=.05,em=.45,bump=0),8); con(0,0,.65,.155,.07,.09,mk('rgem','#a0a0a0','#f0f0f0',scale=2,rough=.05,em=.45,bump=0),8)
if __name__=='__main__':
    only=ARGV[1:]; t0=time.time(); n=0
    for i,(k,f) in enumerate(IT.items()):
        if only and k not in only: continue
        random.seed(i+3); clear(); catcher(False); newg()
        try: f()
        except Exception as e: import traceback; traceback.print_exc(); log_(f'ITERR {k} {e!r}'); continue
        flat=k in('hide',); fit(128,1.2 if flat else .45 if k not in('fish','cooked','arrow','farrow','iarrow','parrow','bow','pickaxe','shovel','key','ckey','clasp','setrec','torch','ttorch') else .08); shoot('I_'+k,32); n+=1
    gp=poses.P(i0,hR=(.12,-.44,.86),wd=(.72,-.72,.92),wn=(1,0,-.6),hL=(.46,.10,1.0),sn=(.75,-.62,.1),fR=(-.02,-.13,.09),fL=(.10,.13,.09))
    for gn in list(GEAR)[2:]+['ring','ringg']:
        if only and gn not in only: continue
        random.seed(5); clear(); catcher(False); T=figH('b',-42)
        if gn=='ring': ringm(); fit(128,.12); shoot('G_ring',32); ringg(); [setattr(o,'hide_render',False) for o in ALL]; shoot('G_ringfull',4); n+=1; continue
        if gn=='ringg': ringm(); 
        if gn=='ringg':
            ob0=list(ALL); fit(128,.12); s_=(cam.data.ortho_scale,cam.location.copy()); [setattr(o,'visible_camera',False) for o in ob0]; ringg(); cam.data.ortho_scale,cam.location=s_; shoot('G_ringg',32); n+=1; continue
        f=Fig(T); GEAR[gn](f,rig(gp)); f.done(); fit(128,.22); shoot('G_'+gn,32); n+=1
    log_(f'ITEMS {n} {time.time()-t0:.0f}s')
