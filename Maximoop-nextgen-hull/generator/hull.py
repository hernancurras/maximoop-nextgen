from geo import *
import geo
import time,pickle
from collections import Counter
decktop=deckprism(sg.box(-15,-240,1205,240),TD+INSET); recess=deckprism(panel.buffer(-INSET),TD+INSET); opening=deckprism(panel.buffer(-LEDGE-INSET),TD+TL+3+INSET)
ob=ot.bounds
PIN=5.
def dowels(axis,c,ok,sp):
    s0=section(axis,c).buffer(-INSET); k=[i for i in range(3) if i!=axis]; n=np.zeros(3);n[axis]=1; C=[]
    for off in np.arange(2.4,5.6,.4):
        s=s0.buffer(-off)
        for r in ([s] if s.geom_type=='Polygon' else list(s.geoms)):
            L=r.exterior
            for q in np.arange(0,L.length,6.):
                p=np.zeros(3);a=L.interpolate(q);p[axis]=c;p[k]=[a.x,a.y]
                if ok(p): C.append(p)
    C=np.array(C); d=np.stack([depth(C+n*s) for s in(-PIN,-2.5,0,2.5,PIN)]); m=(d.min(0)>=1.9)&(d[2]<=5.5); C=C[m]; q=d[:,m].max(0)
    keep=[]
    for i in np.argsort(q):
        if all(np.linalg.norm(C[i]-x)>sp for x in keep): keep.append(C[i])
    return [(p-n*(PIN+.3),p+n*(PIN+.3),depth(np.array([p+n*s for s in(-PIN,0,PIN)])).max()>4.4) for p in keep]
def far(p,sk):
    u,y,z=p; ok=z<zd(u)-INSET-TD-TL-4
    if sk!='u' and z>ZR-1: ok&=min(abs(u-c) for c in UC)>10
    if sk!='y' and z>ZR-1: ok&=abs(y)>10
    if sk!='r': ok&=abs(z-ZR)>11
    if sk!='f' and z<ZR: ok&=z>ZF+FH+14
    if sk!='v' and z<ZR+1: ok&=abs(u-UF1)>10
    return ok
D=[]
for c in UC: D+=[('u%g'%c,)+d for d in dowels(0,c,lambda p:far(p,'u'),75)]
D+=[('cl',)+d for d in dowels(1,0.,lambda p:far(p,'y') and p[2]>ZR+10 and not(440<p[0]<510),75)]
D+=[('root',)+d for d in dowels(2,ZR,lambda p:far(p,'r') and not(486<p[0]<511),75)]
D+=[('finv1',)+d for d in dowels(0,UF1,lambda p:far(p,'v') and ZF<p[2]<ZR,50)]
D=[d for d in D if not(d[0][0]=='u' and d[1][2]<ZR)]   # no pin holes inside the fin walls
print('dowels',Counter(d[0] for d in D))
dow=m3.Manifold.batch_boolean([cyl(a,b,1.1,16) for _,a,b,_ in D],m3.OpType.Add)
pickle.dump([(n,a.tolist(),b.tolist()) for n,a,b,_ in D],open(OUTD+'dowels.pkl','wb'))
boss=m3.Manifold.batch_boolean([cyl(a+(a-b)*.12,b+(b-a)*.12,2.9,20) for _,a,b,x in D if x],m3.OpType.Add); print('bosses',sum(d[3] for d in D))
def piece(name,lo,hi,add=None,cut=None):
    if os.environ.get('ONLY','') not in name: return
    t=time.time(); lo=np.array(lo,float);hi=np.array(hi,float); reg=box(lo,hi)
    O,C=bodies(np.maximum(lo,ob[0]-1),np.minimum(hi,ob[1]+1),1.0 if 'fin' in name else 1.25); s=(O^reg)-C-(recess^reg)-(opening^reg)
    if add is not None: s=s+((add^O^reg)-decktop)
    s=s+(boss^O^reg)-dow
    if cut is not None: s=s-cut
    ps=[p for p in s.decompose() if p.volume()>200]; assert len(ps)==1,(name,[p.volume() for p in ps])
    s=ps[0].simplify(0.01); m=T(s); vs=[b for b in m.split(only_watertight=False)]
    if len(vs)>1: print('  internal voids filled',[round(b.volume,1) for b in vs if b.volume<0]); m=max(vs,key=lambda b:abs(b.volume)); s=Mf(m)
    m.export(OUTD+'asm/%s.stl'%name)
    print(name,m.is_watertight,m.bounds.round(1).tolist(),round(s.volume()/1e3),'cm3',len(m.faces),'tris',round(time.time()-t),'s',flush=True)
if __name__=='__main__':
    print('deck flat across, max',g[:,3].max())
    piece('fin_upper_fwd',[340,-30,ZF],[UF1,30,ZR],B5)
    piece('fin_upper_aft',[UF1,-30,ZF],[905,30,ZR])

    # separate solid floor, bolted to the lead first, then slid up into the open fin
    CLR,hh=.6,.8; ax=[np.arange(a,b,hh) for a,b in((485,900),(-24,24),(ZF-4,ZF+FH+4))]; G=np.stack(np.meshgrid(*ax,indexing='ij'),-1); d=depth(G.reshape(-1,3)).reshape(G.shape[:3])
    k=ax[2]>=ZF-.5; g=d.copy(); g[:,:,k]=np.minimum.accumulate(d[:,:,k],axis=2)   # never wider than any level below it
    x1=ot.section(plane_origin=[0,0,ZF+FH],plane_normal=[0,0,1]).bounds[1][0]
    F=mc(g-1.9-CLR,ax,hh,.03,300)^box([506.5,-30,ZF],[x1-24,30,ZF+FH])
    for u in STUD: F=F-cyl([u,0,ZF-5],[u,0,ZF+FH+5],5.5)
    F=max(F.decompose(),key=lambda q:q.volume()); q=T(F.simplify(.01)); q.export(OUTD+'asm/fin_floor_hull.stl'); print('fin_floor_hull',q.bounds.round(1).tolist(),q.is_watertight,q.body_count,round(q.volume/1e3),'cm3')
