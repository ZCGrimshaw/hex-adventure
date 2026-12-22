# splits the pictures into packs: core ones load before play, the rest arrive when needed
import base64,hashlib,os,glob
THR=('dagger','rapier','spear','halberd')
WK='sword saber dagger rapier gsword club axe baxe mace flail hammer whammer spear halberd scythe staff whip'.split()
def grp(n):
    p=n.split('_'); k=n[0]
    if k=='H':
        if p[1][0]!='b': return 'map-hero'
        if p[2] in WK: return 'weapon-'+p[2]
        return 'hero-swing' if p[1][:2]=='bq' else 'hero-thrust' if p[1][:2]=='bt' else 'hero-more' if p[1] in('bc0','bc1','bc2','bo0','bo1','bv','bk','bd') else 'hero-fight'
    if k=='M': return 'map-monsters' if p[2]=='m' else 'mon-'+p[1].lower()
    if k=='U': return 'fight-'+p[1].lower() if p[2][0]=='b' else 'map-people'
    if k=='B': return 'scene-'+p[1]
    return {'T':'map-tiles','O':'map-objects'}.get(k,'map-bits')
def make(D,out):
    os.makedirs(out+'/art',exist_ok=True); [os.remove(f) for f in glob.glob(out+'/art/*.bin')]
    G={}; b={}; P={}
    for n,v in D['s'].items():
        i=v[0]
        if n[0]=='I': b[i]=D['b'][i]
        elif n[0]!='K' and i not in P: P[i]=None; G.setdefault(grp(n),[]).append(i)
    names=[];size=[];core=[];late=[]
    first=['hero-fight','scene-meadow','hero-swing','weapon-club','weapon-sword','weapon-dagger','mon-slime','mon-rat','mon-bat','mon-goblin','mon-wolf','hero-thrust','hero-more']
    for g in sorted(G,key=lambda g:(not g.startswith('map-'),first.index(g) if g in first else 99,g)):
        buf=b''; k=len(names)
        for i in G[g]: d=base64.b64decode(D['b'][i]); P[i]=[k,len(buf),len(d)]; buf+=d
        f=g+'-'+hashlib.sha256(buf).hexdigest()[:8]+'.bin'; open(out+'/art/'+f,'wb').write(buf); names.append(f); size.append(len(buf)); (core if g.startswith('map-') else late).append(k)
    print(len(names),'packs; before play',sum(size[k] for k in core)//1024,'KB; after',sum(size[k] for k in late)//1024,'KB')
    return {'s':{n:v for n,v in D['s'].items() if n[0]!='K'},'v':D['v'],'b':b,'p':P,'f':names,'z':size,'core':core,'late':late}
