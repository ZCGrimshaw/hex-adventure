import sys,os,math,random,time
BAT='/home/claude/battle'; sys.path.insert(0,BAT); ARGV=sys.argv[:]; HERE='/home/claude/mini'; os.chdir(BAT)
sys.argv=['x','mini','map']; _s=open(BAT+'/styles.py').read(); exec(_s[:_s.index('\nSCL=1')]); sys.argv=ARGV; os.chdir(HERE); os.makedirs('raw',exist_ok=True); SCL=.7
# ---- extra materials
def mk(n,c,c2=None,**k): return mat(n,c,c2,**k)
GOLD=GO; EMO=mk('emo','#ff8a2a',em=6,bump=0); EMY=mk('emy','#ffc860',em=4,bump=0); EMR=mk('emr','#ff3a1a',em=5,bump=0); EMP=mk('emp','#b060ff',em=4,bump=0); EMB=mk('emb','#50c0ff',em=4,bump=0); EMG=mk('emg','#50e8c0',em=2.2,bump=0)
IRN=mk('irn','#5a5e66','#8a9098',scale=6,rough=.4,metal=.9); STL=mk('stl','#b8bec6','#d8dde2',scale=6,rough=.28,metal=1); BONE=mk('bone','#cfc0a0','#efe6cc',scale=8,rough=.6,sss=.1); PLA=mk('pla','#c9b28c','#e6d6b4',scale=5,rough=.95,bump=.6); OBS=mk('obs','#1c1428','#4a3468',scale=3,rough=.12,bump=.3,bs=8); ROPE=mk('ropem','#9a7a44','#c8a868',scale=20,rough=.95,bump=.8,bs=60); PURP=mk('purp','#4a2a78','#6e44a8',scale=5,rough=.7); CLOTHR=mk('clr','#8a1e26','#b8323a',scale=6,rough=.95,bump=.4,bs=40); DRK=mk('drk','#0a0708',bump=0,rough=1)
MUD=mk('mud','#33301c','#565228',scale=3,rough=.35,bump=.6,bs=8); BOGW=mk('bogw','#2c3a14','#5a6a24',scale=2,rough=.08,bump=.15,bs=6); COB=[mk(f'cob{i}',a,b,scale=4,rough=.9,bump=.7,bs=12) for i,(a,b) in enumerate((('#6e6455','#978a74'),('#7e7464','#aa9c84'),('#5e564c','#887c6a')))]
SLA=[mk(f'sla{i}',a,b,scale=4,rough=.85,bump=.7,bs=12) for i,(a,b) in enumerate((('#454c54','#6a737d'),('#525a63','#7c8690'),('#3c434a','#5e666f')))]; SAN=[mk(f'san{i}',a,b,scale=4,rough=.95,bump=.6,bs=14) for i,(a,b) in enumerate((('#a07c4c','#c8a46c'),('#b08a56','#d4b27c'),('#8f6e44','#b69260')))]
MAR=[mk(f'mar{i}',a,b,scale=3,rough=.25,bump=.08) for i,(a,b) in enumerate((('#a9a2b8','#d8d4e2'),('#938bac','#c2bcd4')))]; CAV=mk('cav','#22242c','#464a56',scale=3,rough=.9,bump=1,bs=9); CRYM=[mk(f'crm{i}',a,b,scale=3,rough=.12,bump=.1,em=.12) for i,(a,b) in enumerate((('#4a3a86','#7a62c0'),('#5c4a9c','#9680d8'),('#3a2e6e','#6450a8')))]
BUR=mk('bur','#1c1614','#3a2c26',scale=4,rough=.95,bump=1,bs=12); EMB2=mk('embr','#ff5a1a',em=3,bump=0); GMOSS=mk('gmoss','#4f6a2a','#7a923e',scale=8,rough=.95,bump=.9,bs=40); SOILT=mk('soil','#5a3e28','#86603e',scale=3,rough=.95,bump=.9,bs=12)
LAVA=mk('lava','#ff5a12','#ffb030',scale=2.5,em=5,bump=0)
def lavm():
    n=LAVA.node_tree; p=n.nodes['Principled BSDF']; r=[x for x in n.nodes if x.type=='VALTORGB'][0]; n.links.new(r.outputs[0],p.inputs['Emission Color'])
lavm()
# ---- scene
def sun(d,s,c,a=4): l=bpy.data.lights.new('s','SUN'); l.energy=s; l.color=c; l.angle=math.radians(a); o=bpy.data.objects.new('s',l); sc.collection.objects.link(o); o.rotation_euler=V(d).to_track_quat('-Z','Y').to_euler(); return o
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; bgn=w.node_tree.nodes['Background']
sun((.8,.35,-.62),4.6,(1,.88,.70),5); sun((-.7,-.6,-.35),.7,(.62,.72,1),20)
bgn.inputs[0].default_value=(.60,.74,1,1); bgn.inputs[1].default_value=.85
cam=bpy.data.objects.new('c',bpy.data.cameras.new('c')); sc.collection.objects.link(cam); sc.camera=cam; cam.data.type='ORTHO'; cam.data.clip_end=300
sc.view_settings.view_transform='AgX'; sc.render.image_settings.color_depth='8'; sc.cycles.filter_width=1.3; sc.render.use_persistent_data=False
GU=34.0      # game units per blender unit
def view(w,h,ax,ay,px,pitch=math.asin(.56),k=1.0):
    """sprite of w x h game units whose ground point sits at (ax,ay); px = pixels per game unit; k = extra zoom of the model"""
    W_,H_=round(w*px),round(h*px); sc.render.resolution_x,sc.render.resolution_y=W_,H_; u=GU*k; cam.data.ortho_scale=max(w,h)/u; cam.rotation_euler=(math.pi/2-pitch,0,0)
    fw=V((0,math.cos(pitch),-math.sin(pitch))); up=V((0,math.sin(pitch),math.cos(pitch))); cam.location=-fw*40+up*((ay-h/2)/u)+V(((w/2-ax)/u,0,0))
def clear():
    global ALL
    for o in list(ALL):
        me=o.data; bpy.data.objects.remove(o)
        if me and me.users==0: bpy.data.meshes.remove(me)
    ALL.clear(); GID.clear()
    for o in [o for o in bpy.data.objects if o.type=='LIGHT' and o.data.type=='POINT']: bpy.data.objects.remove(o)
CATCH=None
def catcher(on=True,r=1.25):
    global CATCH
    if CATCH: bpy.data.objects.remove(CATCH); CATCH=None
    if on:
        me=bpy.data.meshes.new('k'); me.from_pydata([(r*math.cos(a*math.pi/12),r*math.sin(a*math.pi/12),0) for a in range(24)],[],[tuple(range(24))]); CATCH=bpy.data.objects.new('k',me); sc.collection.objects.link(CATCH); CATCH.is_shadow_catcher=True
def shoot(name,n=40):
    sc.cycles.samples=n; sc.render.filepath=os.path.abspath(f'raw/{name}.png'); bpy.ops.render.render(write_still=True)
def surf(o): dg=bpy.context.evaluated_depsgraph_get(); e=o.evaluated_get(dg); me=e.to_mesh(); r=[(o.matrix_world@p.center,(o.matrix_world.to_3x3()@p.normal).normalized(),p.area) for p in me.polygons]; e.to_mesh_clear(); return r
def fur(o,n,L,ms,back=V((0,0,-1)),lay=.75,w=.13,g='fur',keep=lambda p,nn:True):
    S=[s for s in surf(o) if keep(s[0],s[1])]
    if not S: return
    pick_=random.choices(S,[s[2] for s in S],k=n); buf=[([],[]) for _ in ms]
    for p,nn,_ in pick_:
        v,f=buf[random.randrange(len(ms))]; j=V((random.uniform(-1,1),random.uniform(-1,1),random.uniform(-1,1))); t=(back-nn*back.dot(nn)); t=(t.normalized() if t.length>1e-3 else j); d=(nn*(1-lay)+t*lay+j*.22).normalized(); l=L*random.uniform(.6,1.25); s=d.cross(nn); s=(s.normalized() if s.length>1e-3 else V((1,0,0)))*L*w; p=p+j*L*.12-nn*L*.05; m_=p+d*l*.55+nn*l*.06; e=p+d*l-nn*l*.04; k=len(v); v+=[p-s,p+s,m_+s*.8,m_-s*.8,e]; f+=[(k,k+1,k+2,k+3),(k+3,k+2,k+4)]
    for (v,f),m in zip(buf,ms): f and obj(v,f,m,g=g)
def poly(pts,z,m,th=.03,g=None):   # a raised flat slab
    n=len(pts); a=[(x,y,z) for x,y in pts]; b=[(x,y,z-th) for x,y in pts]; o=obj(a+b,[tuple(range(n))]+[(i,n+i,n+(i+1)%n,(i+1)%n) for i in range(n)],m,g=g); q=o.modifiers.new('b','BEVEL'); q.width=min(.018,th*.45); q.segments=2; return o
def log_(s): sys.stderr.write(s+'\n')
