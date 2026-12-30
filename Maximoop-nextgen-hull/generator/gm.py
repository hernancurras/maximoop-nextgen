import trimesh,numpy as np,json
ot=trimesh.load('outer.stl'); 
def hyd(m,rho=1.025):
    lo,hi=-60.,60.
    def cut(w): return trimesh.intersections.slice_mesh_plane(ot,[0,0,-1],[0,0,w],cap=True)
    for _ in range(18):
        w=(lo+hi)/2; c=cut(w); d=c.volume/1e6*rho; lo,hi=(w,hi) if d<m else (lo,w)
    s=ot.section(plane_origin=[0,0,w],plane_normal=[0,0,1]); P,T=s.to_2D(); p=max(P.polygons_full,key=lambda q:q.area)
    x=np.array(p.exterior.coords); A=0;I=0
    # inertia about centreline in the global frame
    x3=(T@np.c_[x,np.zeros(len(x)),np.ones(len(x))].T).T; X,Y=x3[:,0],x3[:,1]; cr=X[:-1]*Y[1:]-X[1:]*Y[:-1]; I=abs((cr*(Y[:-1]**2+Y[:-1]*Y[1:]+Y[1:]**2)).sum()/12)
    return w,c.center_mass,I/c.volume
base=[('lead',10.5,682,-411),('wing',1.37,480,591),('mast parts',.36,480,40),('hull lam',1.8,636,-75),('deck',.7,670,149),('B5 box doublers',.4,500,0),('hatch',.25,675,160),('solar',.7,830,160),('batt',1.0,650,-70),('elec',.6,675,20),('wiring',.4,700,0),('rudder',.3,1205,-110),('servo',.12,1150,150),('post',.4,1150,350)]
def run(t,L):
    L=np.array([l[1:] for l in L],float); m=L[:,0].sum(); G=(L[:,0]@L[:,1:])/m; w,B,BM=hyd(m); print(t,'m %.2f WL %.1f LCG %.0f LCB %.0f KG %.0f KB %.0f BM %.0f GM %.0f trimarm %.0f'%(m,w,G[0],B[0],G[1],B[2],BM,B[2]+BM-G[1],G[0]-B[0])); return m
run('schedule',base)
J=json.load(open('lead.json')); cg=J['cg']; HW=('studs strip nuts',.32,660,-360)
g=1.27
def pr(fs): 
    M=[trimesh.load(f) for f in fs]; v=np.array([m.volume for m in M]); c=np.array([m.center_mass for m in M]); return v,c
import glob
hv,hc=pr(sorted(glob.glob('hull/asm/hull_*.stl'))); fv,fc=pr(['hull/asm/fin_upper_fwd.stl','hull/asm/fin_upper_aft.stl'])
W=lambda v,c,m:(m,)+tuple((v@c/v.sum())[[0,2]])
hull_m=2.671   # sliced grams of the ten hull pieces
rest=[b for b in base if b[0] not in('lead',)]
o1=[b for b in rest if b[0]!='B5 box doublers']+[('doublers',.2,560,120),('print hull',)+W(hv,hc,hull_m),('print fin',)+W(fv,fc,.573)]
fh=trimesh.load('hull/asm/fin_floor_hull.stl'); print('hull floor kg',fh.volume/1e6*g)
run('opt1 previous (lead inside section)',[('lead',10.5,664,-385)]+[b for b in o1 if b[0]!='print fin']+[('fin',.824,640,-265)])
run('opt1 now',[('lead',10.5,cg[0],cg[2]),HW,('floor',fh.volume/1e6*g,fh.center_mass[0],fh.center_mass[2])]+o1)
f=trimesh.load('mould/asm/fin_floor_mould.stl'); print('floor kg',f.volume/1e6*g)
run('mould now',[('lead',10.5,cg[0],cg[2]),HW,('floor',f.volume/1e6*g,f.center_mass[0],f.center_mass[2])]+rest)
