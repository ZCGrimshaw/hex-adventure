from core import *
CLD=mk('cld','#e8eef4','#ffffff',scale=2,rough=1,bump=.35,bs=9,sss=.5)
for i in range(3):
    random.seed(70+i); clear(); catcher(False); newg()
    n=9+i*3
    for j in range(n): t=(j+.5)/n*2-1; r=(.30-.19*abs(t)**1.6)*random.uniform(.85,1.2); ico(t*1.35,random.uniform(-.12,.12),r*.75+random.uniform(0,.22)*(1-abs(t)),r,CLD,4,.16,(1.25,1,.86))
    [ico(random.uniform(-1.1,1.1),0,.06,.16,CLD,3,.1,(2,1,.45)) for _ in range(5)]
    view(120,46,60,34,3.4,.25); shoot('S_cloud%d'%i,40)
