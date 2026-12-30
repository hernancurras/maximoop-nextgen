# female mould of the bare hull + fin, two halves parted on y=0, true IGES outer surface
import os; os.environ['INSET']='0'
from geo import *
import time,json,sys
T0=3.0; W1=16.; TF=6.; TT=5.; LIP=4.; h=1.25   # wall, flange width, flange thickness (centreline / joints)
UM=[225.,466.,707.,948.]; ZM=-118.; ZL=-350.; UA=622.; UB=675.; HB=10.
cc=np.array([1184.4526,0,69.834]); nn=np.array([.992469,0,-.122493]); nn/=np.linalg.norm(nn)
dist=lambda P: -depth(P)            # + outside
TRP=.9                              # transom joint plane sits this far inside the mean transom plane
def tr(P): return (P-cc)@nn+TRP     # >0 = aft of the transom joint
def halfspace_aft():                # solid aft of the transom joint
    ex=np.array([-nn[2],0,nn[0]]); R=np.c_[ex,[0,1,0],-nn] if np.linalg.det(np.c_[ex,[0,1,0],-nn])>0 else np.c_[ex,[0,-1,0],-nn]
    b=m3.Manifold.cube([900,900,100],True).translate([0,0,-50]); return b.transform(np.c_[R,cc-nn*TRP])
AFT=halfspace_aft()
ramp=lambda d,t=TT: W1-np.clip(d-t,0,None)
panelcol=deckprism(panel,0.05)
def field(P,cuts_u,cuts_z,transom,lid):
    u,y,z=P.T; D=dist(P); f=T0-D
    f=np.maximum(f,np.minimum(W1-D,TF-y))
    for c in cuts_u: f=np.maximum(f,ramp(np.abs(u-c))-D)
    for c in cuts_z: f=np.maximum(f,ramp(np.abs(z-c))-D)
    if transom: f=np.maximum(f,ramp(np.abs(tr(P)))-D)
    if lid: 
        k=zd(np.clip(u,0,1190)); f=np.maximum(f,np.minimum(W1-4-D,z-(k-5))); f=np.minimum(f,k+LIP-z)
    return f
def grid_mc(lo,hi,fn):
    ax=[np.arange(l-4*h,k+4*h+1e-6,h) for l,k in zip(lo,hi)]; G=np.stack(np.meshgrid(*ax,indexing='ij'),-1); sh=G.shape[:3]; P=G.reshape(-1,3).astype(np.float32); f=np.empty(len(P),np.float32)
    for i in range(0,len(P),2000000): f[i:i+2000000]=fn(P[i:i+2000000])
    return mc(f.reshape(sh),ax,h,.06,300)
HO=[]   # bolt holes (p,axis,thick)
def far1(v,L,g): return all(abs(v-c)>g for c in L)
def ring(axis,c):      # curve HB outside the skin in the plane axis=c
    s=section(axis,c).buffer(HB); return s.exterior
def spaced(L,ok,k,axis,c,sp):
    n=int(L.length//2); pts=[]
    for q in np.linspace(0,L.length,n,endpoint=False):
        a=L.interpolate(q); p=np.zeros(3);p[axis]=c;p[k]=[a.x,a.y]; pts.append((q,p,ok(p)))
    runs=[];cur=[]
    for i in list(range(len(pts))):
        if pts[i][2]: cur.append(pts[i][1])
        elif cur: runs.append(cur);cur=[]
    if cur: runs.append(cur)
    if len(runs)>1 and pts[0][2] and pts[-1][2]: runs[0]=runs.pop()+runs[0]
    out=[]
    for r in runs:
        l=2*(len(r)-1); m=max(1,int(np.ceil(l/sp))+1) if l>30 else 1
        out+= [r[len(r)//2]] if m==1 else [r[int(round(j))] for j in np.linspace(0,len(r)-1,m)]
    return out
G1=15.
def okcl(p):
    u,y,z=p
    if z>zd(np.clip(u,0,1190))-12: return False
    if tr(p[None])[0]>-12 : return False
    if z>ZM-1 and not far1(u,UM,G1): return False
    if abs(z-ZM)<G1: return False
    if z<ZL+G1: return False
    if ZL<z<ZM and abs(u-UA)<G1: return False
    if z<ZM and u<353 and z>-140: return False
    return True
for p in spaced(ring(1,0.),okcl,[0,2],1,0.,85): HO.append((p,1,TF,'cl'))
for c in UM:
    for p in spaced(ring(0,c),lambda p:p[1]>TF+8 and ZM+14<p[2]<zd(c)-10,[1,2],0,c,80): HO.append((p,0,TT,'u'))
for c,U,lo,hi in((UA,'UA',ZL,ZM),):
    for p in spaced(ring(0,c),lambda p:p[1]>TF+3 and lo+16<p[2]<hi-16,[1,2],0,c,75): HO.append((p,0,TT,'finu'))
for c in (ZM,):
    for p in spaced(ring(2,c),lambda p:p[1]>TF+8 and far1(p[0],(UM if c==ZM else [])+[UA]+([UB] if c==ZL else []),G1) ,[0,1],2,c,85): HO.append((p,2,TT,'z'))
# transom bolts: along the outline offset, in the raked plane
ex=np.array([-nn[2],0,nn[0]]); o=cc-nn*TRP
s=ot.section(plane_origin=o-nn*1.0,plane_normal=nn); q=max((np.c_[(d-o)@[0,1,0],(d-o)@ex] for d in s.discrete),key=len); TS=sg.Polygon(q).buffer(0); 
for p2 in spaced(TS.buffer(HB).exterior,lambda p:p[0]>TF+8 and (o+ex*p[1])[2]<zd(1180)-10,[0,1],2,0.,70): HO.append((o+np.array([0,1,0])*p2[0]+ex*p2[1],3,TT,'tr'))
from collections import Counter
print('bolts per half',Counter(x[3] for x in HO))
AX={0:np.array([1.,0,0]),1:np.array([0,1.,0]),2:np.array([0,0,1.]),3:nn}
def cutters(lo,hi):
    r=[]
    for p,a,t,_ in HO:
        if (p>np.array(lo)-12).all() and (p<np.array(hi)+12).all():
            n=AX[a]; r+=[cyl(p-n*(t+3),p+n*(t+3),2.2,24)]
            for sgn in((1,) if a==1 else (1,-1)): r.append(cyl(p+n*sgn*t,p+n*sgn*(t+14),4.6,24))
    # keep every hole and washer seat clear of the 3 mm moulding wall
    return m3.Manifold.batch_boolean(r,m3.OpType.Add)-grid_mc(np.maximum(lo,ot.bounds[0]-4),np.minimum(hi,ot.bounds[1]+4),lambda P: 2.9-dist(P))
def piece(name,lo,hi,cu,cz,transom=0,lid=False,aft=0):
    if len(sys.argv)>1 and sys.argv[1] not in name: return
    t0=time.time(); lo=np.array(lo,float);hi=np.array(hi,float); reg=box(lo,hi)
    fn=lambda P: field(P,cu,cz,transom,lid)
    if aft==1:                       # transom half plate: 5 mm face plus centreline flange
        def fn(P):
            D=dist(P); a=tr(P); f=np.minimum(6.-a,W1-dist(P-np.outer(a,nn)-nn*1.0)); return np.minimum(np.maximum(f,np.minimum(W1-a,np.minimum(TF-P[:,1],W1-dist(P-np.outer(a,nn)-nn*1.0)))),zd(1180.)+LIP-P[:,2])
    M=(grid_mc(lo,hi,fn)^reg)-outer-panelcol
    if transom: M=M-AFT
    if aft: M=M^AFT
    C=cutters(lo,hi); M=M-C
    ps=sorted(M.decompose(),key=lambda p:-p.volume()); drop=[round(p.volume()) for p in ps[1:]]; s=ps[0].simplify(.01); m=T(s); vs=m.split(only_watertight=False); m=max(vs,key=lambda b:abs(b.volume))
    for side,sg_ in(('stbd',1),('port',-1)):
        k=m.copy()
        if sg_<0: k=trimesh.Trimesh(m.vertices*[1,-1,1],m.faces[:,::-1],process=False)
        k.export(W+'mould/asm/%s_%s.stl'%(name,side))
    print(name,m.is_watertight,m.bounds.round(1).tolist(),round(m.volume/1e3),'cm3',len(m.faces),'dropped',drop,round(time.time()-t0),'s',flush=True)
if __name__=='__main__':
    c=[-17.]+UM+[1215.]
    for i in range(5):
        cu=[x for x in(c[i],c[i+1]) if x in UM]; lowz=ZM; 
        piece('mould_hull_%02d'%(i+1),[c[i],0,lowz],[c[i+1],200,190],cu,[ZM] if 0<i<4 else [],transom=(i==4),lid=True)
    piece('mould_transom',[1150,0,-40],[1230,160,150],[],[],aft=1)
    piece('mould_fin_upper_fwd',[335,0,ZL],[UA,60,ZM],[UA],[ZM,ZL])
    piece('mould_fin_upper_aft',[UA,0,ZL],[913,60,ZM],[UA],[ZM,ZL])
    json.dump([(p.tolist(),a,k) for p,a,_,k in HO],open('mould/bolts.json','w'))

    # boat part for this option: solid floor that plugs the open end of the laminated fin and carries the studs
    LAM,CLR,FH=1.2,.6,30.; hh=.8; ax=[np.arange(a,b,hh) for a,b in((485,900),(-24,24),(ZL-4,ZL+FH+4))]; G=np.stack(np.meshgrid(*ax,indexing='ij'),-1); d=depth(G.reshape(-1,3)).reshape(G.shape[:3])
    x0,x1=[v[0] for v in ot.section(plane_origin=[0,0,ZL+FH],plane_normal=[0,0,1]).bounds]; x2=ot.section(plane_origin=[0,0,ZL],plane_normal=[0,0,1]).bounds[0][0]
    k=ax[2]>=ZL-.5; d[:,:,k]=np.minimum.accumulate(d[:,:,k],axis=2)   # never wider than any level below it, so it slides in from below
    F=(mc(d-LAM-CLR,ax,hh,.03,300)^box([x2+8,-30,ZL],[x1-22,30,ZL+FH]))
    for u in STUD: F=F-cyl([u,0,ZL-5],[u,0,ZL+FH+5],5.5)
    F=max(F.decompose(),key=lambda q:q.volume()); q=T(F.simplify(.01)); q.export('mould/asm/fin_floor_mould.stl'); print('fin_floor_mould',q.bounds.round(1).tolist(),q.is_watertight,q.body_count,round(q.volume/1e3),'cm3')
