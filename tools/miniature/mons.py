import json
from core import *
exec(src[src.index('# ---------- primitives'):src.index('from poses import ANIM')]); import poses
CM={}
def cm(c,kind='skin',c2=None):
    k=(c,kind,c2)
    if k not in CM:
        a=dict(skin=dict(scale=7,rough=.6,bump=.55,bs=26,sss=.10),fur=dict(scale=5,rough=.9,bump=0),bone=dict(scale=9,rough=.6,bump=.4,bs=22),stone=dict(scale=3,rough=.92,bump=.9,bs=9),cloth=dict(scale=6,rough=.95,bump=.5,bs=40),metal=dict(scale=6,rough=.3,metal=.95,bump=.1),slime=dict(scale=2,rough=.06,bump=.1,bs=4,sss=.5),crys=dict(scale=2,rough=.08,bump=.1,bs=4,em=.25),scale=dict(scale=6,rough=.45,bump=1,bs=34,sss=.05),glow=dict(em=5,bump=0),wing=dict(scale=4,rough=.7,bump=.5,bs=14,sss=.25))[kind]; CM[k]=mk(f'm{len(CM)}',c,c2 or shade(c,.22),**a)
    return CM[k]
def shade(h,f):
    v=[int(h[i:i+2],16) for i in(1,3,5)]; v=[max(0,min(255,round(x+(255-x)*f if f>0 else x*(1+f)))) for x in v]; return '#%02x%02x%02x'%tuple(v)
class Fig:   # a figure in its own space: x forward, y left, z up; drawn facing left
    def __init__(s,T,vx=1): s.T=T; s.g={}; s.vx=vx; s.o={}
    def q(s,n,m,vx=.022):
        if n not in s.g: s.g[n]=(m,G(),vx)
        return s.g[n][1]
    def done(s):
        for n,(m,g,v) in s.g.items():
            if not g.v: continue
            me=bpy.data.meshes.new(n); me.from_pydata([s.T@p for p in g.v],[],g.f); bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free(); o=bpy.data.objects.new(n,me); sc.collection.objects.link(o); reg(o,m,n); s.o[n]=o
            sf='_f' not in n
            if v: r=o.modifiers.new('r','REMESH'); r.mode='VOXEL'; r.voxel_size=v*s.vx; r.use_smooth_shade=sf; k=o.modifiers.new('s','SMOOTH'); k.factor=.5; k.iterations=6 if sf else 2
            else:
                for f in me.polygons: f.use_smooth=sf
    def fur(s,n,cnt,L,ms,back=(-1,0,-.35),lay=.72,w=.12,keep=None): R=s.T.to_3x3(); k=s.T.median_scale; iv=s.T.inverted(); fur(s.o[n],cnt,L*k,ms,back=(R@V(back)).normalized(),lay=lay,w=w,g='fur'+n,keep=(lambda p,nn:keep(iv@p)) if keep else (lambda p,nn:True))
def hornc(g,pts,r0,r1=.006):
    for i in range(len(pts)-1): a,b=V(pts[i]),V(pts[i+1]); t0,t1=i/(len(pts)-1),(i+1)/(len(pts)-1); cap(g,a,b,r0+(r1-r0)*t0,r0+(r1-r0)*t1)
def sheetm(f,n,m,rows):   # membrane from rows of points
    R=len(rows); C_=len(rows[0]); g=f.q(n,m,0); g.add([V(p) for r in rows for p in r],[(j*C_+i,j*C_+i+1,j*C_+C_+i+1,j*C_+C_+i) for j in range(R-1) for i in range(C_-1)])
def eyes(f,pts,r,m=None,pup=True,look=(1,0,0)):
    for p in pts:
        sph(f.q('eyeb',m or cm('#f4efe0','bone'),0),V(p),r); d=V(look).normalized()
        if pup: sph(f.q('pup',DRK,0),V(p)+d*r*.62,r*.55)
def swordg(f,ha,d,L,m,w=.05,gm=None):
    d=V(d).normalized(); ha=V(ha); TIP.append((f.T@(ha+d*(L+.10)),f.T@(ha+d*L*.4))); n=d.cross(V((0,1,0))); n=n.normalized() if n.length>.1 else V((0,0,1)); s=n; k=d.cross(s); cap(f.q('grip',cm('#4a2c1a','cloth'),0),ha-d*.10,ha+d*.09,.026); sph(f.q('gd',gm or GOLD,0),ha-d*.12,.038); cap(f.q('gd',gm or GOLD,0),ha+d*.10-s*.12,ha+d*.10+s*.12,.024); o=ha+d*.12; vs=[]
    for z,wd in((0,w),(L*.8,w*.85),(L,.002)): vs+=[o+d*z+s*wd,o+d*z+k*.014,o+d*z-s*wd,o+d*z-k*.014]
    f.q('bld_f',m,0).add(vs,[(a+i,a+(i+1)%4,a+4+(i+1)%4,a+4+i) for a in(0,4) for i in range(4)])
def crown(f,c,r,h=.12,n=7,m=None):
    m=m or GOLD; c=V(c); cone(f.q('crn',m,0),c,c+V((0,0,h*.4)),r,r*1.04,24)
    for i in range(n): a=i/n*6.283; p=c+V((r*math.cos(a),r*math.sin(a),h*.35)); cone(f.q('crn',m,0),p,p+V((.02*math.cos(a),.02*math.sin(a),h*.75)),.035,.004,8); sph(f.q('crg',EMR,0),c+V((r*1.03*math.cos(a+.4),r*1.03*math.sin(a+.4),h*.2)),.018)
A0=lambda a:max(0,a)
PH='b'; TIP=[]; AV=dict(m=0,b=0,w=-.8,n=.45,a=1,r=.45,x=0,y=0)
def KF(i,w,s,fo=None,arc=(0,0,0)):   # a value for each part of a blow: ready, drawn back, on the way, landed, following through
    i,w,s=V(i),V(w),V(s); return {'w':w,'n':w.lerp(s,.5)+V(arc),'a':s,'r':V(fo) if fo is not None else s.lerp(i,.5)}.get(PH,i)
# ---------- monsters: a = attack amount 0..1; c,b = colours
def slime(f,c,b,a,big=0):
    m=cm(c,'slime'); g=f.q('body',m,.03); x=.18*a if a>=0 else -.05; q=.06 if PH=='w' else 0; st=.05 if PH=='n' else 0; sph(g,V((x,0,.30-.03*A0(a)-q)),(.46+.06*A0(a)+q*.9,.44+q*.9-st,.32-q+st)); sph(g,V((x+.05*a,0,.50-q*2+st)),(.30+q,.30+q,.24)); sph(g,V((-.10,0,.10)),(.52,.50,.12)); sph(g,V((.05+x,-.02,.70-.04*a)),(.10,.10,.12))
    for i in range(7): t=i*.9+.3; sph(g,V((.46*math.cos(t),.44*math.sin(t),.06)),(.14,.12,.07))
    x+=q*1.15; eyes(f,[(.39+x,-.17,.42-q),(.39+x,.17,.42-q)],.085); cap(f.q('mth',DRK,0),V((.46+x,-.12,.24-.02*a)),V((.46+x,.12,.24-.02*a)),.03+.04*A0(a)); [cone(f.q('tth',BONE,0),V((.50+x,y,.27+.02*a)),V((.51+x,y,.20-.01*a)),.02,.002,7) for y in(-.08,.0,.08)]
    for p in((-.2,-.34,.5),(.1,-.40,.22),(-.28,-.2,.62),(.16,-.3,.62)): sph(f.q('bub',cm(shade(c,.45),'slime'),0),V(p),.045)
    if big: crown(f,(x*.6,0,.80),.14); [sph(g,V((-.5+.3*i,-.52+.05*i,.1)),(.15,.14,.13)) for i in range(4)]
    f.done()
def beast(f,c,b,a,kind='wolf',boss=0):
    A,Bk=cm(c,'fur'),cm(b,'fur'); rat=kind=='rat'; fox=kind=='fox'; g=f.q('body',A,.02); zb=.34 if rat else .56; r=.15 if rat else .17; L=.30 if rat else .36; up=.10*a if a>0 else .16*a
    cap(g,V((-L,0,zb)),V((L*.9,0,zb+up+.02)),r*1.02,r*1.12); sph(g,V((L*.75,0,zb+.03+up)),(r*1.2,r*1.12,r*1.25)); sph(g,V((-L*.9,0,zb-.01)),(r*1.05,r*1.0,r*1.08))
    hd_=V((L+.24+.12*a,0,zb+(.12 if rat else .24)+up*.6)); cap(g,V((L*.8,0,zb+.08+up)),hd_-V((.05,0,.02)),r*.95,r*.72); hr=.13 if rat else .14; hg=f.q('head',A,.016); sph(hg,hd_,(hr*1.12,hr*1.05,hr*1.04)); sn=hd_+V((.20 if not rat else .19,0,-.045)); cap(hg,hd_+V((.06,0,-.03)),sn,.085,.042 if rat else .055)
    jw=f.q('jaw',Bk,.018); jo=.02+.07*A0(a); cap(jw,hd_+V((.03,0,-.08-jo*.4)),sn+V((-.03,0,-.045-jo)),.05,.028); cap(f.q('mt',cm('#7a2a34','skin'),0),hd_+V((.06,0,-.065)),sn+V((-.02,0,-.03-jo*.6)),.03,.02); sph(f.q('nose',DRK,0),sn+V((.035,0,.018)),.026)
    for s in(-1,1):
        for i in range(3): cone(f.q('tth',BONE,0),sn+V((-.01-.035*i,s*.03,-.02)),sn+V((-.01-.035*i,s*.034,-.062)),.011,.001,6)
        if rat: sph(f.q('ear',cm('#d89a90','skin'),0),hd_+V((-.05,s*.12,.13)),(.03,.075,.085))
        else: e=f.q('ear',A,.012); cone(e,hd_+V((-.04,s*.08,.08)),hd_+V((-.06,s*.115,.27 if fox else .24)),.06,.008,10)
        for fx,ph in((1,0),(-1,1)):
            hx=V((fx*L*.82,s*r*.72,zb-.03+(up if fx>0 else 0))); sw=.05*(1 if (ph^(s>0)) else -1); ft=V((fx*L*.86+sw+(.22*A0(a) if fx>0 else -.06*A0(a)),s*r*.85,.045+(.18*A0(a) if fx>0 and s<0 else 0))); kn=(hx+ft)/2+V((.04 if fx>0 else -.07,0,.02)); lg=f.q('legs',A if not rat else Bk,.018); cap(lg,hx,kn,.085 if fx<0 else .07,.05); cap(lg,kn,ft+V((0,0,.02)),.048,.036); sph(lg,ft+V((.03,0,-.005)),(.065,.05,.04)); [cone(f.q('clw',DRK,0),ft+V((.075,k*.022,-.01)),ft+V((.115,k*.026,-.035)),.011,.001,6) for k in(-1,0,1)]
    if rat: hornc(f.q('tail',cm('#d89a90','skin'),0),[(-L-.1,0,zb),(-L-.3,.03,zb-.12),(-L-.52,-.05,.16),(-L-.72,-.02,.2)],.032)
    else: tl=f.q('tail',A,.02); hornc(tl,[(-L-.1,0,zb+.05),(-L-.26,0,zb+.10+.1*a),(-L-.46,.0,zb-.02+.2*a),(-L-.60,0,zb-.12+.25*a)] if not fox else [(-L-.08,0,zb+.04),(-L-.24,0,zb+.16),(-L-.44,0,zb+.22),(-L-.60,0,zb+.16)],.075 if not fox else .11,.03)
    ec=cm('#ffcf3a','glow') if not fox else DRK; eyes(f,[hd_+V((.115,-.085,.05)),hd_+V((.115,.085,.05))],.032,ec if not rat else DRK,pup=not rat and not fox)
    f.done(); n=1 if not boss else 1.3
    ms=[cm(c,'fur'),cm(shade(c,.25),'fur'),cm(shade(c,-.25),'fur'),cm(b,'fur')]; f.fur('body',int((5200 if not rat else 3600)*n),.105 if not rat else .06,ms); f.fur('head',1500,.045 if not rat else .03,ms,back=(-1,0,.1),keep=lambda p:(p-hd_-V((.115,0,.05))).length>.105 or abs(p.y)<.045); f.fur('tail',1800,.12,ms,lay=.8) if not rat else None; f.fur('legs',1500,.045,ms[:3],back=(0,0,-1))
    if not rat: f.fur('ear',300,.04,ms[:2],back=(0,0,1)); f.fur('body',1600,.17,[ms[2],ms[3]] if not fox else ms[:2],back=(-1,0,.15),lay=.55,keep=lambda p:p.x>-.05 and p.x<L+.08 and p.z>zb+.05)
    if fox or kind=='wolf': f.fur('body',1100,.10,[cm('#efe8da','fur')],keep=lambda p:p.x>L*.7 and p.z<zb+.10+up and p.x<L+.2)
    if boss:
        g=Fig(f.T); [cone(g.q('ice_f',cm('#a8e4ff','crys'),0),V((x,y,z)),V((x-.12,y*1.6,z+h)),.05,.004,6) for x,y,z,h in((.3,0,.86,.34),(.12,-.08,.80,.36),(.10,.08,.8,.3),(-.08,0,.76,.36),(-.26,-.06,.72,.28),(-.25,.07,.72,.24),(.24,-.14,.76,.22))]; g.done()
def bat(f,c,b,a,boss=0):
    A=cm(c,'fur'); W=cm(b,'wing',shade(b,.35)); z=.62; g=f.q('body',A,.018); sph(g,V((0,0,z)),(.15,.15,.19)); sph(g,V((.07,0,z+.23)),(.13,.13,.125)); cap(g,V((.14,0,z+.21)),V((.20,0,z+.19)),.05,.035)
    fl={'x':-.04,'y':-.30,'w':.30,'n':.02,'a':-.26,'r':-.10}.get(PH,.18)
    for s in(-1,1):
        cone(f.q('ear',A,.012),V((.03,s*.07,z+.31)),V((.0,s*.13,z+.52)),.062,.008,10); sh=V((0,s*.11,z+.10)); w=V((-.05,s*.40,z+.26+fl)); tip=V((-.02,s*.86,z+.10+fl*1.3)); f1=V((-.10,s*.70,z-.20+fl*.7)); f2=V((-.12,s*.44,z-.26+fl*.4)); f3=V((-.10,s*.15,z-.14)); bn=f.q('wbn',cm(shade(b,-.3),'skin'),0)
        for p,q_ in((sh,w),(w,tip),(w,f1),(w,f2)): cap(bn,p,q_,.022,.010)
        cone(f.q('clw',BONE,0),w,w+V((.06,0,.07)),.014,.001,6); dip=lambda p,q_:(p+q_)/2+(w-(p+q_)/2)*.28; ed=[tip,dip(tip,f1),f1,dip(f1,f2),f2,dip(f2,f3),f3,sh]; gm=f.q('wing',W,0); gm.add([w]+ed+[w+V((.012,0,0))]+[e+V((.012,0,0)) for e in ed],[(0,i,i+1) for i in range(1,len(ed))]+[(len(ed)+1,len(ed)+2+i,len(ed)+1+i) for i in range(1,len(ed))])
        cap(f.q('ft',cm(shade(b,-.2),'skin'),0),V((.02,s*.06,z-.17)),V((.05,s*.07,z-.27)),.02,.014)
        cone(f.q('tth',BONE,0),V((.20,s*.025,z+.175)),V((.21,s*.025,z+.10)),.014,.001,7)
    eyes(f,[(.165,-.06,z+.27),(.165,.06,z+.27)],.03,cm('#ff4a3a','glow'),pup=False); sph(f.q('nose',DRK,0),V((.235,0,z+.20)),.018)
    f.done(); f.fur('body',3600,.055,[A,cm(shade(c,.3),'fur'),cm(shade(c,-.3),'fur')],back=(-.2,0,-1)); f.fur('body',700,.09,[cm(shade(c,.45),'fur')],back=(0,0,-1),keep=lambda p:p.x>.05 and p.z<z+.14)
    if boss: g=Fig(f.T); crown(g,(.04,0,z+.34),.085,.1); g.done()
def biped(f,c,b,a,kind,boss=0):   # goblin and orc
    gob=kind=='goblin'; S=cm(c,'skin'); lea=cm('#5a3a24','cloth'); k=.78 if gob else 1; g=f.q('body',S,.024); lean=.10+.16*a
    pel=V((0,0,.50*k)); ch=V((lean,0,.90*k)); hd_=V((lean+.17+.05*a,0,1.16*k+(.05 if gob else .04))); br=1 if not gob else .62
    cap(g,pel+V((0,0,.05)),ch,.18*br+.03,.24*br+.02); sph(g,ch+V((0,-.17*br,.05)),(.17*br+.03,.16*br,.15*br+.02)); sph(g,ch+V((0,.17*br,.05)),(.17*br+.03,.16*br,.15*br+.02)); cap(g,ch,hd_,.13*br+.02,.10)
    hh=f.q('head',S,.018); hr=.165 if gob else .17; sph(hh,hd_,(hr,hr*(1.0 if gob else 1.02),hr)); cap(hh,hd_+V((.09,-.06,.05)),hd_+V((.09,.06,.05)),.05); (cap(hh,hd_+V((.13,0,.0)),hd_+V((.29,0,-.06)),.042,.018) if gob else sph(hh,hd_+V((.17,0,-.01)),(.05,.055,.04))); sph(hh,hd_+V((.06,0,-.10)),(.13,.125 if not gob else .10,.085))
    cap(f.q('mth',DRK,0),hd_+V((.165,-.06,-.085)),hd_+V((.165,.06,-.085)),.014+.012*A0(a))
    for s in(-1,1):
        er=f.q('ear',S,.014); cap(er,hd_+V((-.02,s*.13,.02)),hd_+V((-.10,s*(.40 if gob else .27),.10)),.055,.010); cap(hh,hd_+V((.125,s*.115,.105)),hd_+V((.165,s*.02,.058)),.030,.030); eyes(f,[hd_+V((.132,s*.066,.030))],.029,cm('#ffd23a','glow') if not gob else cm('#fff0a0','bone'),True)
        cone(f.q('tsk',BONE,0),hd_+V((.155,s*.065,-.11)),hd_+V((.185,s*.085,-.01 if not gob else -.06)),.024 if not gob else .013,.003,9)
        hip=pel+V((0,s*.11*k,-.03)); ft=V((.06*s*-1+.02+(.18*A0(a) if s>0 else -.14*A0(a)),s*.15*k,.06)); kn,ft2=ik(hip,ft,.27*k,.25*k,V((1,s*.3,0))); lg=f.q('legs',cm(b,'cloth'),.022); cap(lg,hip,kn,.115*br+.02,.085*br+.01); cap(f.q('shin',S,.02),kn,ft2,.075*br+.01,.055); bt=f.q('boot',lea,.02); cap(bt,kn*.4+ft2*.6,ft2,.082,.078); sph(bt,ft2+V((.06,0,-.01)),(.12,.075,.055))
    # near arm holds the weapon
    sr=ch+V((0,-.27*br-.02,.08)); hr_=KF((.20,-.44*br-.08,.66*k),(-.16,-.40*br-.10,1.24*k),(.72,-.10,.86*k),(.56,.10,.52*k),(.10,-.04,.16)); el,h1=ik(sr,hr_,.27*k+.02,.26*k+.02,V((-.5,-.6,-.3))); ar=f.q('armR',S,.02); cap(ar,sr,el,.10*br+.015,.075*br+.01); cap(ar,el,h1,.08*br+.012,.055); sph(ar,h1,.072); cone(f.q('wrp',lea,0),el*.4+h1*.6,el*.12+h1*.88,.078*br+.022,.07,14)
    sl=ch+V((0,.27*br+.02,.08)); el2,h2=ik(sl,V((.34-.2*A0(a)+.10*A0(-a),.38*br+.08,.74*k+.16*A0(-a))),.27*k+.02,.26*k+.02,V((-.4,.7,-.3))); al=f.q('armL',S,.02); cap(al,sl,el2,.10*br+.015,.075*br+.01); cap(al,el2,h2,.08*br+.012,.055); sph(al,h2,.072)
    vst=f.q('vest',lea if gob else cm(b,'cloth'),.024); cap(vst,pel+V((.0,0,.12)),ch+V((0,0,-.02)),.205*br+.045,.255*br+.035); cone(vst,pel+V((0,0,.14)),pel+V((0,0,-.12)),.20*br+.04,.26*br+.05); bt_=f.q('belt',WD2,0); cone(bt_,pel+V((0,0,.12)),pel+V((0,0,.05)),.232*br+.05,.236*br+.05,22); sph(f.q('bkl',GOLD if boss else IRN,0),pel+V((.23*br+.045,0,.085)),(.02,.05,.045))
    if gob: hd2=f.q('hood',cm('#7a3a24','cloth'),.018); sph(hd2,hd_+V((-.045,0,.05)),(.165,.172,.165)); hornc(hd2,[hd_+V((-.12,0,.15)),hd_+V((-.24,0,.17)),hd_+V((-.33,.0,.05))],.07,.02); swordg(f,h1,KF((.55,-.05,.72),(-.62,-.15,.76),(1,.1,.05),(.72,.42,-.55),(.25,0,.1)),.36,STL,.042,IRN); cone(f.q('shd',WO,0),h2+V((.05,0,0)),h2+V((.08,0,0)),.17,.16,20); cone(f.q('shr',IRN,0),h2+V((.045,0,0)),h2+V((.07,0,0)),.185,.185,20); sph(f.q('shb',IRN,0),h2+V((.09,0,0)),.045)
    else:
        for s in(-1,1):
            p=ch+V((-.01,s*.31,.17)); sph(f.q('pad',IRN,0),p,(.16,.14,.11)); [cone(f.q('spk',BONE,0),p+V((dx,s*.05,.08)),p+V((dx*1.4,s*.10,.20)),.03,.003,8) for dx in(-.07,.05)]
        hr0=f.q('hair',cm('#1c1618','fur'),.016); hornc(hr0,[hd_+V((-.05,0,.15)),hd_+V((-.14,0,.26)),hd_+V((-.26,0,.20)),hd_+V((-.34,0,.02))],.05,.02); d=KF((.35,-.10,.93),(-.66,-.12,.74),(.93,.1,-.12),(.66,.40,-.62),(.25,0,.1)); d.normalize(); TIP.append((f.T@(h1+d*.66),f.T@(h1+d*.34))); cap(f.q('haft',WO,0),h1-d*.22,h1+d*.62,.026); up_=d.cross(V((0,1,0))).normalized()
        for sg in(1,-1):   # double axe head
            o=h1+d*.50; vs=[]; 
            for t in(-1,-.5,0,.5,1): vs+=[o+up_*sg*(.24-.05*t*t)+d*(.17*t*1.0),]
            vs+=[o+up_*sg*.03+d*.07,o+up_*sg*.03-d*.07]; n_=V((0,1,0)); gg=f.q('bld_f',STL,0); lo=[v+n_*.004 for v in vs[:5]]+[v+n_*.03 for v in vs[5:]]; hi=[v-n_*.004 for v in vs[:5]]+[v-n_*.03 for v in vs[5:]]; gg.add(lo+hi,[(6,0,1,2,3,4,5),(12,11,10,9,8,7,13)]+[(i,i+1,8+i,7+i) for i in range(4)]+[(4,5,12,11),(6,0,7,13)])
        sph(f.q('nring',GOLD,0),hd_+V((.215,0,-.035)),(.012,.03,.03))
    f.done()
def skeleton(f,c,b,a,boss=0):
    m=cm(c,'bone'); g=f.q('bones',m,0); L=lambda p,q_,r=.022:(cap(g,V(p),V(q_),r),sph(g,V(p),r*1.55),sph(g,V(q_),r*1.55)); lean=.03+.14*a; pz=.56; ch=V((lean,0,.92)); hd_=V((lean+.07,0,1.22))
    sph(g,V((0,0,pz)),(.07,.13,.07)); [sph(g,V((.02,s*.08,pz+.02)),(.05,.07,.085)) for s in(-1,1)]; n=7; [sph(g,V((lean*i/n-.02,0,pz+.05+i*(1.12-pz)/n)),(.036,.034,.028)) for i in range(n+1)]
    for i,(z,w,d) in enumerate(((1.02,.135,.11),(.965,.16,.13),(.91,.165,.135),(.855,.155,.125),(.80,.13,.11))):
        P=[V((ch.x-.03+d*math.cos(t),w*math.sin(t),z-.03*math.cos(t))) for t in[-2.7+5.4*j/14 for j in range(15)]]; [cap(g,P[j],P[j+1],.0135) for j in range(14)]
    cap(g,V((ch.x+.095,0,1.02)),V((ch.x+.09,0,.82)),.02); [L((ch.x-.02,0,1.08),(ch.x-.02,s*.20,1.07),.016) for s in(-1,1)]
    k=f.q('skull',m,.014); sph(k,hd_+V((0,0,.03)),(.135,.118,.125)); sph(k,hd_+V((.06,0,-.05)),(.08,.085,.07)); j=f.q('jaw',m,.012); cap(j,hd_+V((.03,-.05,-.12-.03*a)),hd_+V((.11,-.03,-.125-.05*a)),.028); cap(j,hd_+V((.03,.05,-.12-.03*a)),hd_+V((.11,.03,-.125-.05*a)),.028); cap(j,hd_+V((.115,-.035,-.125-.05*a)),hd_+V((.115,.035,-.125-.05*a)),.028)
    for s in(-1,1): sph(f.q('sock',DRK,0),hd_+V((.105,s*.050,.015)),(.034,.036,.040)); sph(f.q('eyg',cm('#ff5a3a' if not boss else '#7affc0','glow'),0),hd_+V((.128,s*.050,.015)),.014)
    sph(f.q('sock',DRK,0),hd_+V((.137,0,-.035)),(.014,.014,.022)); [cap(g,hd_+V((.128,-.042+.021*i,-.085)),hd_+V((.128,-.042+.021*i,-.108)),.0095) for i in range(5)]
    for s in(-1,1):
        hip=V((.0,s*.095,pz-.03)); ft=V((-.05*s+(.2*A0(a) if s>0 else -.16*A0(a)),s*.12,.05)); kn,f2=ik(hip,ft,.26,.25,V((1,0,0))); L(hip,kn,.024); L(kn,f2,.02); cap(g,f2,f2+V((.13,0,-.025)),.026,.018)
    sr=V((ch.x-.02,-.21,1.06)); h1=KF((.24,-.36,.80),(-.14,-.34,1.34),(.66,-.12,.98),(.50,.08,.66),(.10,0,.14)); el,h1=ik(sr,h1,.26,.25,V((-.5,-.6,-.4))); L(sr,el); L(el,h1,.018); sph(g,h1,.04); sl=V((ch.x-.02,.21,1.06)); el2,h2=ik(sl,V((.32-.2*a,.30,.88)),.26,.25,V((-.4,.6,-.4))); L(sl,el2); L(el2,h2,.018); sph(g,h2,.04)
    swordg(f,h1,KF((.30,-.1,.95),(-.66,-.12,.74),(.98,.1,.1),(.70,.42,-.55),(.25,0,.1)),.56 if not boss else .72,cm('#8a8478','metal') if not boss else STL,.045 if not boss else .07,IRN if not boss else GOLD)
    cl=cm(b if not boss else '#5a1a3a','cloth'); rows=[[(.10*math.cos(t)*(1+.35*j),.17*math.sin(t)*(1+.18*j),pz+.05-.11*j-(.05*(i%2) if j==3 else 0)) for i,t in enumerate([-2.6+5.2*q_/12 for q_ in range(13)])] for j in range(4)]; sheetm(f,'cloth',cl,rows)
    if boss: rows=[[(ch.x-.12-.05*j,-.26-.02*j+(.52+.04*j)*i/8,1.10-.16*j-(.06*(i%2) if j==6 else 0)+.02*math.sin(i*1.7)) for i in range(9)] for j in range(7)]; sheetm(f,'cape',cl,rows); crown(f,hd_+V((0,0,.10)),.118,.13); [sph(f.q('pad',GOLD,0),V((ch.x-.02,s*.23,1.09)),(.10,.09,.07)) for s in(-1,1)]
    else: cone(f.q('shd',WO,0),h2+V((.03,0,0)),h2+V((.055,0,0)),.17,.165,20); cone(f.q('shr',IRN,0),h2+V((.02,0,0)),h2+V((.045,0,0)),.185,.18,20)
    f.done()
def ghost(f,c,b,a,boss=0):
    m=cm(b,'cloth',shade(c,-.15)); g=f.q('robe',m,.02); z=.18; hd_=V((.10+.10*a,0,1.12)); sph(g,V((.03,0,.86)),(.24,.27,.24)); cone(g,V((.02,0,.90)),V((-.10,0,.30)),.24,.30,20); cap(g,V((.03,0,.9)),hd_+V((-.03,0,-.05)),.20,.15)
    for i in range(11): t=i/11*6.283; L=random.uniform(.18,.40); p=V((-.10+.27*math.cos(t),.27*math.sin(t),.34)); cap(g,p,p+V((-.16-.05*math.cos(t),.05*math.sin(t),-L)),.075,.008)
    k=f.q('hood',m,.016); sph(k,hd_,(.18,.175,.19)); hornc(k,[hd_+V((-.08,0,.10)),hd_+V((-.20,0,.10)),hd_+V((-.31,0,-.04))],.10,.02); sph(f.q('face',DRK,0),hd_+V((.075,0,-.01)),(.125,.128,.145)); eyes(f,[hd_+V((.185,s*.05,.015)) for s in(-1,1)],.024,cm('#8ae8ff' if not boss else '#ff7aff','glow'),False)
    for s in(-1,1):
        sh=V((.04,s*.24,.95)); ha=KF((.42,s*.36,.78),(.10,s*.46,1.26),(.70,s*.20,1.02),(.62,s*.10,.70),(.08,0,.12)); el=(sh+ha)/2+V((-.05,s*.08,-.06)); cap(g,sh,el,.10,.09); cap(g,el,ha-V((.05,0,0)),.10,.12); [cap(g,ha+V((-.06,dy,-.05)),ha+V((-.12,dy*1.3,-.24-.05*(i%2))),.045,.006) for i,dy in enumerate((-.06,.0,.06))]; bn=f.q('hand',BONE,0); sph(bn,ha+V((.04,0,0)),.045)
        for j in range(4): d=V((.75,(j-1.5)*.22,-.35+.1*a)); p=ha+V((.06,(j-1.5)*.026,.0)); cap(bn,p,p+d*.10,.013); cone(bn,p+d*.10,p+d*.10+V((.07,0,-.09)),.012,.001,6)
    ico_=cm(c,'glow'); [sph(f.q('wsp',ico_,0),V((-.18-.10*i,(-1)**i*.10,.12+.02*i)),.028-.005*i) for i in range(4)]
    if boss: crown(f,hd_+V((-.02,0,.13)),.135,.16,m=cm('#8a6aa8','metal') if c!='#c080f0' else GOLD); sph(f.q('orb',cm(c,'glow'),0),V((.62,0,.80)),.07); [cone(f.q('spk_f',cm(shade(c,.2),'crys'),0),V((-.02,s*.26,1.02)),V((-.12,s*.42,1.30)),.05,.004,6) for s in(-1,1)]
    f.done()
def golem(f,c,b,a,kind='',boss=0):
    cr=kind=='crystal'; m=cm(c,'crys' if cr else 'stone'); d=cm(b,'crys' if cr else 'stone'); R0=random.getstate(); random.seed(9)
    def rock(p,r,s=(1,1,1),mm=None,j=.3): p=f.T@V(p); k=f.T.median_scale; ico(p.x,p.y,p.z,r*k,mm or m,2 if cr else 3,j,s,g=f'gk{random.random()}',sm=False)
    lean=.05+.10*a; rock((lean,0,.95),.33,(1.0,1.2,.95)); rock((lean+.05,0,.62),.23,(1,1.15,.9),d); rock((lean+.20,0,1.27),.165,(1.05,1.05,.95)); rock((lean+.27,0,1.18),.11,(1,1.25,.6),d); glowm=cm('#ffb03a' if not cr else '#ffffff','glow') if not boss else cm('#ff6a2a','glow')
    for s in(-1,1):
        rock((lean-.02,s*.40,1.14),.21); hx=tuple(KF((.26,s*.52,.80),(-.04,s*.60,1.24) if s<0 else (.30,s*.52,.84),(.44 if s<0 else .1,s*.46,1.02 if s<0 else .8),(.38,-.40,.84) if s<0 else (.14,s*.48,.8),(.06,0,.16) if s<0 else (0,0,0))); rock(hx,.125,(1,1,1.15),d); ha=tuple(KF((.42,s*.52,.50),(.02,-.60,1.58) if s<0 else (.50,.50,.62),(.92,-.26,.86) if s<0 else (.3,.6,.56),(.74,-.14,.46) if s<0 else (.34,.56,.52),(.16,0,.20) if s<0 else (0,0,0))); rock(ha,.20,(1.1,1,.95)); [rock((ha[0]+.13,ha[1]+(i-1)*.10,ha[2]-.09),.065,(1.3,1,1),d) for i in range(3)]; fx=.02+(.2*A0(a) if s>0 else -.12*A0(a)); rock((fx*.5,s*.19,.40),.135,(1,1,1.1),d); rock((fx+.05,s*.21,.14),.18,(1.25,1,.8)); sph(f.q('eg',glowm,0),V((lean+.345,s*.062,1.29)),.028); not cr and [rock((lean-.05+random.uniform(-.1,.08),s*.40+random.uniform(-.1,.1),1.31),.07,(1.5,1.2,.4),GMOSS) for _ in range(3)]
    sph(f.q('eg',glowm,0),V((lean+.32,0,.96)),(.03,.075,.075)); [cap(f.q('eg',glowm,0),V((lean+.32,0,.96)),V((lean+.30,.17*math.cos(t),.96+.17*math.sin(t))),.012,.003) for t in(.5,1.9,3.3,4.4,5.5)]
    if cr or boss: [cone(f.q('sh_f',cm(shade(c,.25),'crys') if cr else OBS,0),V((x,y,z)),V((x-.16,y*1.5,z+h)),.075,.004,6) for x,y,z,h in((-.1,0,1.2,.42),(-.12,-.22,1.18,.34),(-.12,.22,1.18,.32),(-.2,-.1,1.0,.36),(-.05,.42,1.25,.26),(-.05,-.42,1.25,.28))]
    if boss: crown(f,(lean+.19,0,1.38),.15,.17)
    random.setstate(R0); f.done()
def wingpair(f,W,Bn,sh,span,up,back,a,n=4):
    for s in(-1,1):
        o=V((sh[0],s*sh[1],sh[2])); w=o+V((-back*.35,s*span*.42,up)); bn=f.q('wbn',Bn,0); cap(bn,o,w,.045,.032); tips=[]
        for i in range(n): t=i/(n-1); e=w+V((-back*(.25+.75*t),s*span*(.62-.62*t),up*(.18-.95*t)-.12*t-a*.2)); tips.append(e); mid=(w+e)/2+V((0,0,.06*span)); cap(bn,w,mid,.026,.02); cap(bn,mid,e,.02,.006)
        cone(f.q('clw',BONE,0),w,w+V((.05,s*.02,.12)),.024,.002,7); ed=[]
        for i,e in enumerate(tips):
            ed.append(e); q_=tips[i+1] if i+1<n else o+V((-.05,0,-.12)); mm=(e+q_)/2; ed.append(mm+(w-mm)*.25)
        ed.append(o+V((-.05,0,-.12))); ed.append(o); R=5; pts=[[w.lerp(e,t)+V((0,0,.05*math.sin(t*3.14)*span)) for t in[j/R for j in range(R+1)]] for e in ed]; C_=R+1; f.q('wing',W,0).add([p for r in pts for p in r],[(i*C_+j,i*C_+j+1,(i+1)*C_+j+1,(i+1)*C_+j) for i in range(len(ed)-1) for j in range(R)])
def demon(f,c,b,a,boss=0):
    S=cm(c,'skin',shade(c,.12)); D_=cm(b,'skin'); g=f.q('body',S,.022); lean=.08+.14*a; pel=V((0,0,.66)); ch=V((lean,0,1.10)); hd_=V((lean+.14,0,1.42)); cap(g,pel,ch+V((0,0,-.05)),.15,.22); [sph(g,ch+V((.03,s*.14,.03)),(.17,.17,.14)) for s in(-1,1)]; [sph(g,ch+V((-.01,s*.29,.09)),.135) for s in(-1,1)]; [sph(g,V((lean*.6+.13,s*.055,.80+.09*i)),(.05,.055,.045)) for s in(-1,1) for i in range(3)]; cap(g,ch,hd_,.12,.10)
    k=f.q('head',S,.016); sph(k,hd_,(.145,.135,.15)); cap(k,hd_+V((.10,-.06,.045)),hd_+V((.10,.06,.045)),.035); cap(k,hd_+V((.05,0,-.09)),hd_+V((.15,0,-.13)),.08,.04); cap(f.q('mth',DRK,0),hd_+V((.145,-.045,-.07)),hd_+V((.145,.045,-.07)),.012+.02*A0(a))
    for s in(-1,1):
        hornc(f.q('horn',cm('#2a2224','bone'),0),[hd_+V((.02,s*.10,.09)),hd_+V((.03,s*.20,.17)),hd_+V((.0,s*.24,.30)),hd_+V((-.07,s*.20,.41))],.045,.006); cap(f.q('ear',S,.014),hd_+V((-.02,s*.12,.0)),hd_+V((-.09,s*.25,.06)),.036,.006); eyes(f,[hd_+V((.132,s*.055,.015))],.022,cm('#ffe23a','glow'),False); [cone(f.q('tth',BONE,0),hd_+V((.155,s*y,-.055)),hd_+V((.16,s*y,-.095)),.011,.001,6) for y in(.02,.045)]
        hip=pel+V((0,s*.11,-.02)); fx=(.24*A0(a) if s>0 else -.18*A0(a))+(-.06*s); kn=V((fx+.14,s*.17,.40)); ank=V((fx-.06,s*.17,.18)); lg=f.q('legs',D_,.02); cap(lg,hip,kn,.13,.085); cap(lg,kn,ank,.08,.05); cap(lg,ank,V((fx+.03,s*.17,.06)),.05,.05); cap(f.q('hoof',cm('#1c1618','bone'),0),V((fx+.02,s*.17,.05)),V((fx+.10,s*.17,.035)),.06,.045)
    wingpair(f,cm(shade(b,-.1),'wing',shade(c,-.25)),D_,(lean-.14,.12,1.18),1.0,.42,.42,a); hornc(f.q('tail',S,.016),[(-.1,0,.66),(-.32,.05,.46),(-.52,-.06,.38),(-.72,-.02,.52)],.05,.02); cone(f.q('tl2',D_,0),V((-.70,-.02,.50)),V((-.86,-.02,.68)),.065,.003,5)
    sr=ch+V((-.01,-.33,.08)); h1=KF((.40,-.46,.92),(-.16,-.46,1.52),(.84,-.12,1.06),(.66,.08,.70),(.12,0,.16)); el,h1=ik(sr,h1,.30,.29,V((-.4,-.7,-.3))); ar=f.q('arms',S,.02); cap(ar,sr,el,.10,.075); cap(ar,el,h1,.085,.055); sph(ar,h1,.07); sl=ch+V((-.01,.33,.08)); el2,h2=ik(sl,V((.36,.44,.86)),.30,.29,V((-.4,.7,-.3))); cap(ar,sl,el2,.10,.075); cap(ar,el2,h2,.085,.055); sph(ar,h2,.065); [cone(f.q('clw',DRK,0),h2+V((.05,(i-1)*.03,-.01)),h2+V((.13,(i-1)*.04,.02)),.015,.001,6) for i in range(3)]
    swordg(f,h1,KF((.28,-.12,.95),(-.68,-.14,.72),(.98,.1,.12),(.68,.42,-.58),(.25,0,.1)),.66,cm('#ff7a2a','glow'),.062,cm('#2a2224','metal')); L_=f.T@(h1+V((.2,0,.4))); light(L_.x,L_.y-.1,L_.z,2.2,(1,.45,.15),.08); lc=f.q('loin',cm('#2a1c20','cloth'),.02); cone(lc,pel+V((0,0,.06)),pel+V((0,0,-.16)),.165,.23); cone(f.q('belt',GOLD,0),pel+V((0,0,.07)),pel+V((0,0,.01)),.175,.18,20); f.done()
def dragon(f,c,b,a,boss=0,baby=0):
    S=cm(c,'scale'); Bl=cm(shade(c,.55),'scale','#e8d8a0'); W=cm(shade(b,-.05),'wing',shade(c,-.1)); H_=BONE if not boss else cm('#2a2020','bone'); g=f.q('body',S,.024); hs=1.55 if baby else 1; z=.52 if not baby else .36; bl=.36 if not baby else .22
    cap(g,V((-bl,0,z)),V((bl*.8,0,z+.10)),.24 if not baby else .20,.25 if not baby else .20); be=f.q('belly',Bl,.022); cap(be,V((-bl*.8,0,z-.045)),V((bl*.9,0,z+.045)),.215 if not baby else .175,.225 if not baby else .18)
    nk=[V((bl*.8,0,z+.18)),V((bl+.18,0,z+.42)),V((bl+.22,0,z+.68)),V((bl+.34+.18*a,0,z+.84-.08*a))] if not baby else [V((bl*.7,0,z+.12)),V((bl+.05,0,z+.24)),V((bl+.10,0,z+.32))]; [cap(g,nk[i],nk[i+1],[.19,.14,.115][i] if not baby else .13,[.14,.115,.10][i] if not baby else .12) for i in range(len(nk)-1)]; [cap(be,nk[i]+V((.045,0,-.03)),nk[i+1]+V((.045,0,-.03)),[.16,.115,.095][i] if not baby else .10,[.115,.095,.08][i] if not baby else .09) for i in range(len(nk)-1)]
    hd_=nk[-1]+V((.05,0,.03)); h=lambda x,y,q_:hd_+V((x*hs,y*hs,q_*hs)); k=f.q('head',S,.018); sph(k,h(0,0,.02),(.13*hs,.12*hs,.115*hs)); cap(k,h(.06,0,.0),h(.28 if not baby else .20,0,-.03),.09*hs,.062*hs); jo=.03+.10*A0(a); cap(f.q('jaw',S,.016),h(.02,0,-.075),h(.25 if not baby else .18,0,-.085-jo),.06*hs,.036*hs); cap(f.q('mth',cm('#8a2430','skin'),0),h(.04,0,-.055),h(.23 if not baby else .16,0,-.06-jo*.6),.042*hs,.028*hs)
    for s in(-1,1):
        [cone(f.q('tth',BONE,0),h(.12+.05*i,s*.05,-.055),h(.125+.05*i,s*.053,-.10),.012,.001,6) for i in range(0 if baby else 4)]; sph(f.q('nst',DRK,0),h(.32 if not baby else .24,s*.028,.0),.013); hornc(f.q('horn',H_,0),[h(-.05,s*.07,.09),h(-.16,s*.12,.17),h(-.30,s*.13,.19),h(-.40,s*.10,.27)] if not baby else [h(-.03,s*.06,.10),h(-.09,s*.08,.17)],.042 if not baby else .035,.005); cap(k,h(.05,s*.075,.075),h(-.03,s*.10,.095),.03*hs,.018*hs); eyes(f,[h(.075,s*.088,.045)],(.030 if not baby else .062),cm('#ffd23a','glow') if not baby else cm('#fff6d8','bone'),True,(.6,s*.75,.1)); [cone(f.q('horn',H_,0),h(-.04-.03*i,s*.115,-.02-.04*i),h(-.14-.03*i,s*.19,-.03-.05*i),.022,.002,7) for i in range(0 if baby else 2)]
        for fx in(1,-1):
            o=V((fx*bl*.78,s*(.19 if not baby else .13),z-.02)); ft=V((fx*bl*.85+.05+(.16*A0(a) if fx>0 and s<0 else 0),s*(.27 if not baby else .16),.06+(.22*A0(a) if fx>0 and s<0 else 0))); kn=(o+ft)/2+V((-.07 if fx<0 else .03,s*.03,.05)); lg=f.q('legs',S,.022); cap(lg,o,kn,.145 if fx<0 else .12,.085); cap(lg,kn,ft,.08,.062); sph(lg,ft+V((.05,0,-.015)),(.12,.085,.055)); [cone(f.q('clw',H_,0),ft+V((.14,(i-1)*.045,-.02)),ft+V((.22,(i-1)*.052,-.045)),.022,.002,7) for i in range(3)]
    tl=[V((-bl,0,z)),V((-bl-.30,.02,z-.16)),V((-bl-.60,-.10,.22)),V((-bl-.88,-.24,.20)),V((-bl-1.02,-.44,.28))] if not baby else [V((-bl,0,z)),V((-bl-.2,.02,z-.12)),V((-bl-.42,-.08,.18))]; hornc(f.q('tail',S,.02),tl,.17 if not baby else .11,.03); cone(f.q('tl2',W,0),tl[-1],tl[-1]+V((-.10,-.12,.14)),.085 if not baby else .06,.004,5)
    sp=f.q('spine',H_ if not baby else W,0); ln_=[V((-bl*.9+.24*i*(1 if not baby else .6),0,z+(.23+.04*i if not baby else .19)))for i in range(4)]+[p+V((-.10,0,.05)) for p in nk[1:]]; [cone(sp,p,p+V((-.07,0,.13 if not baby else .07)),.042,.003,6) for p in ln_]
    wingpair(f,W,S,(.02 if not baby else -.02,.15 if not baby else .10,z+.24 if not baby else z+.16),1.25 if not baby else .55,.50 if not baby else .26,.62 if not baby else .28,a,4 if not baby else 3)
    if a>.8 and not baby: q_=f.T@h(.36,0,-.06); light(q_.x,q_.y-.1,q_.z,4,(1,.5,.15),.08); [sph(f.q('fl',cm('#ff9a2a','glow'),0),h(.36+.09*i,random.uniform(-.03,.03),-.09+random.uniform(-.03,.03)),.045+.018*i) for i in range(4)]
    f.done()
def bear(f,c,b,a,boss=0):
    A=cm(c,'fur'); g=f.q('body',A,.026); up=.12*a; cap(g,V((-.32,0,.48)),V((.28,0,.52+up)),.28,.27); sph(g,V((.16,0,.72+up)),(.22,.22,.13)); hd_=V((.60+.10*a,0,.62+up)); cap(g,V((.3,0,.56+up)),hd_,.22,.17); sph(g,hd_,(.18,.175,.165)); cap(f.q('muz',cm(shade(c,.35),'fur'),.018),hd_+V((.10,0,-.045)),hd_+V((.24,0,-.06)),.082,.06); sph(f.q('nose',DRK,0),hd_+V((.30,0,-.03)),(.03,.04,.028)); jo=.02+.07*A0(a); cap(f.q('jaw',A,.018),hd_+V((.06,0,-.12-jo*.3)),hd_+V((.20,0,-.13-jo)),.05,.035); a>.2 and [cone(f.q('tth',BONE,0),hd_+V((.25,s*.035,-.09)),hd_+V((.255,s*.037,-.14)),.013,.001,6) for s in(-1,1)]
    for s in(-1,1):
        sph(f.q('ear',A,.016),hd_+V((-.05,s*.14,.14)),(.035,.062,.062)); eyes(f,[hd_+V((.145,s*.075,.045))],.022,DRK if not boss else cm('#ffb02a','glow'),False)
        for fx in(1,-1):
            o=V((fx*.29,s*.17,.44)); ft=V((fx*.31+.03+(.26*A0(a) if fx>0 and s<0 else 0),s*.20,.07+(.36*A0(a) if fx>0 and s<0 else 0))); lg=f.q('legs',cm(b,'fur'),.024); cap(lg,o,ft+V((0,0,.05)),.145,.10); sph(lg,ft+V((.06,0,-.01)),(.14,.105,.065)); [cone(f.q('clw',BONE,0),ft+V((.17,(i-1.5)*.045,-.02)),ft+V((.25,(i-1.5)*.05,-.05)),.016,.001,6) for i in range(4)]
    sph(g,V((-.58,0,.52)),.06); f.done(); ms=[A,cm(shade(c,.2),'fur'),cm(shade(c,-.3),'fur'),cm(b,'fur')]; f.fur('body',7500,.095,ms); f.fur('legs',3200,.06,ms[1:],back=(0,0,-1)); f.fur('ear',300,.03,ms[:2],back=(0,0,1)); f.fur('muz',500,.025,[cm(shade(c,.4),'fur')])
    if boss: g2=Fig(f.T); [cone(g2.q('b_f',cm('#3a2a1c','bone'),0),V((x,y,z)),V((x-.10,y*1.8,z+.26)),.045,.003,7) for x,y,z in((.2,-.08,.86),(.18,.08,.86),(.02,0,.8),(-.14,-.07,.76),(-.14,.08,.76),(-.3,0,.74))]; [sph(g2.q('gl',cm('#ffb02a','glow'),0),V((x,y,z)),.022) for x,y,z in((.1,-.27,.55),(-.05,-.285,.46),(-.2,-.27,.58),(.22,-.25,.44))]; g2.done()
def mimic(f,c,b,a):
    w=cm(c,'cloth'); 
    def bx(n,p,s,m,rot=0): g=f.q(n,m,0); R=M.Rotation(rot,3,'Y'); box(g,V(p),R,(s[0]/2,s[1]/2,s[2]/2))
    bx('b_f',(0,0,.18),(.42,.62,.32),WO); [bx('t_f',(0,y,.18),(.45,.07,.34),GOLD) for y in(-.25,.25)]; op=-.65-.35*a if a>=0 else -.16; R=M.Rotation(op,3,'Y'); hx=V((-.20,0,.34)); P=lambda x,y,z:hx+R@V((x,y,z)); g=f.q('lid',WO,0); n=9
    for y0,y1,m,nm,r in((-.31,.31,WO,'lid',.21),(-.285,-.215,GOLD,'lt',.225),(.215,.285,GOLD,'lt',.225)): vs=[P(.21-r*math.cos(t)*1.0,y,r*math.sin(t)) for y in(y0,y1) for t in[math.pi*i/n for i in range(n+1)]]; f.q(nm,m,0).add(vs,[(i,i+1,n+2+i,n+1+i) for i in range(n)]+[tuple(range(n+1)),tuple(range(n+1,2*n+2)),(0,n,2*n+1,n+1)])
    fl=cm('#7a1a2a','skin'); g=f.q('gum',fl,0); box(g,V((0,0,.335)),M.Identity(3),(.19,.28,.012)); [cone(f.q('tth',BONE,0),V((.19,-.25+.083*i,.335)),V((.205,-.25+.083*i,.335+.10+.03*(i%2))),.032,.002,8) for i in range(7)]; [cone(f.q('tth',BONE,0),P(.40,-.25+.083*i,.0),P(.41,-.25+.083*i,-.10-.02*(i%2)),.032,.002,8) for i in range(7)]
    t=f.q('tong',cm('#c83a50','skin'),.016); hornc(t,[(-.05,0,.36),(.18,-.02,.40),(.36+.2*a,-.06,.24),(.44+.3*a,-.10,.10+.2*a)],.085,.04); [sph(f.q('eyeb',cm('#ffd23a','glow'),0),P(.22,y,.10),.05) for y in(-.11,.11)]; [sph(f.q('pup',DRK,0),P(.255,y,.075),.026) for y in(-.11,.11)]
    for s in(-1,1): [cap(f.q('leg',cm('#4a2c1a','skin'),.016),V((x,s*.27,.08)),V((x+.10,s*.36,.02)),.04,.02) for x in(-.12,.12)]
    f.done()
def trollm(f,c,b,a):
    p={k:v.copy() for k,v in {'w':poses.tw,'n':poses.P(poses.L(poses.tw,poses.ts,.5),hR=(.46,-.56,1.62),wd=(.2,-.1,.97)),'a':poses.ts,'r':poses.tf}.get(PH,poses.t0).items()}; mats=dict(MATS); mats['troll']=cm(c,'skin'); mats['belly']=cm(shade(c,.35),'skin','#a8a888')
    for n,(mt,G_,v) in troll(p).items(): f.g[n]=(mats[mt],G_,v*.75)
    f.done()
# name: (builder, colour, second colour, height in game units on the map, figure height, extra kwargs, sprite half-extents)
MON=dict(Slime=(slime,'#5fd35f','#2f8a3a',20,.82,{}),Rat=(beast,'#9a8a7a','#5a4a3a',19,.62,dict(kind='rat')),Bat=(bat,'#8a62b0','#4a2a6a',29,1.14,{}),Goblin=(biped,'#7ac84a','#6a4a2a',31,1.14,dict(kind='goblin')),Wolf=(beast,'#a8b0b8','#5d6670',28,1.04,dict(kind='wolf')),Skeleton=(skeleton,'#ece8d8','#6a5444',35,1.38,{}),Orc=(biped,'#4a8a3a','#5a3a2a',38,1.40,dict(kind='orc')),Wraith=(ghost,'#a0c8ff','#4a6aa0',38,1.32,{}),Troll=(trollm,'#5a9a8a','#3a4a4a',42,2.05,{}),Golem=(golem,'#8a8a9a','#5a5a6a',40,1.44,{}),Demon=(demon,'#c83a2c','#5a1a18',44,1.84,{}),Dragon=(dragon,'#3a9a62','#1a6a4a',46,1.55,{}),
 Gorgoth=(golem,'#8a8a9e','#4a4a5e',46,1.60,dict(boss=1)),Vexa=(ghost,'#c080f0','#4a1a6a',46,1.45,dict(boss=1)),Ignar=(dragon,'#e0602a','#7a1a0a',50,1.55,dict(boss=1)),Fenrok=(beast,'#d8ecf8','#6a9ac8',40,1.20,dict(kind='wolf',boss=1)),HollowBear=(bear,'#3a281c','#1a0e06',40,1.05,dict(boss=1)),Ooze=(slime,'#7ad84a','#2a6a1a',30,.96,dict(big=1)),Gloom=(bat,'#7a3a9a','#2a0a3a',36,1.2,dict(boss=1)),CrystalGolem=(golem,'#7ae0f0','#2a7a9a',44,1.62,dict(kind='crystal')),BoneTyrant=(skeleton,'#f0ecd8','#8a8470',42,1.50,dict(boss=1)),DeepWraith=(ghost,'#5a8aff','#1a2a6a',42,1.45,dict(boss=1)),
 Mimic=(mimic,'#8a5a2a','#ffd23a',26,.80,{}),pbear=(bear,'#8a5a2a','#5a3a1a',25,.92,{}),pwolf=(beast,'#8a929a','#4a5058',24,1.04,dict(kind='wolf')),pfox=(beast,'#d8762a','#4a2a1c',21,1.04,dict(kind='fox')),pdragon=(dragon,'#3ab87a','#1a6a4a',24,.95,dict(baby=1)))
def figT(gh,fh,yaw=-40): k=gh/GU/fh; return M.Scale(k,4)@M.Diagonal((-1,1,1,1))@M.Rotation(math.radians(yaw),4,'Z')
if __name__=='__main__':
    only=ARGV[1:]; t0=time.time(); n=0
    for i,(k,(fn,c,b,gh,fh,kw)) in enumerate(MON.items()):
        if only and k not in only: continue
        pet=k[0]=='p'; wide=fn in(dragon,demon,beast,bat); hw=(1.35 if fn is dragon else 1.0 if fn in(demon,) else .95 if fn in(beast,bear) else 1.05 if fn in(golem,trollm) else .85 if fn is bat else .72)*gh/fh*1.0; up=gh*1.22+6; dn=gh*.22+5
        want=os.environ.get('TAGS','m,b,a').split(',')
        for tag in want:
            if tag in'xy' and fn is not bat: continue
            pit,px=(math.asin(.56),5) if tag=='m' else (math.radians(13),8); PH=tag; TIP.clear()
            random.seed(i*7+1); clear(); catcher(False)
            try: f=Fig(figT(gh,fh)); fn(f,c,b,AV[tag],**kw)
            except Exception as e: import traceback; traceback.print_exc(); log_(f'MONERR {k} {e!r}'); break
            wd_=tag in 'wnar'; ex=round(gh*.62) if wd_ else 0; bk=round(gh*.3) if tag in 'wn' else 0; u2=up+(gh*.35 if tag in 'wn' else 0); w_=round(2*hw)+4+ex+bk; h_=round(u2+dn); ax_=round(hw)+2+ex; view(w_,h_,ax_,round(u2),px); shoot(f'M_{k}_{tag}',36 if tag=='b' else 30 if tag in 'ma' else 24); n+=1
            if TIP and tag!='m':
                bpy.context.view_layer.update(); iv=cam.matrix_world.inverted(); sx=cam.data.ortho_scale/max(w_,h_); pr=lambda p:[round((iv@p).x/sx+w_/2-ax_,1),round(h_/2-(iv@p).y/sx-round(u2),1)]; open('raw/mtips.txt','a').write(json.dumps([k,tag,pr(TIP[0][0]),pr(TIP[0][1])])+'\n')
            open('raw/mons.txt','a').write(f'{k}_{tag} {w_} {h_} {ax_} {round(u2)} {gh} {px}\n')
    log_(f'MONS {n} {time.time()-t0:.0f}s')
