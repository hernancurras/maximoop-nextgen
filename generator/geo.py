import numpy as np, trimesh, manifold3d as m3, open3d as o3d, shapely.geometry as sg, cadquery as cq
from shapely.ops import unary_union, polygonize
from skimage.measure import marching_cubes
from scipy.interpolate import interp1d
W='/home/claude/v4/'
import os
VAR=os.environ.get('VAR','long'); INSET=float(os.environ.get('INSET','1.2')); OUTD=W+'hull/'
def T(M):
    x=M.to_mesh(); return trimesh.Trimesh(x.vert_properties[:,:3],x.tri_verts,process=False)
def Mf(t):
    M=m3.Manifold(m3.Mesh(np.asarray(t.vertices,np.float32),np.asarray(t.faces,np.uint32))); assert M.status()==m3.Error.NoError,M.status(); return M
def box(a,b): a=np.array(a,float);b=np.array(b,float); return m3.Manifold.cube(list(b-a)).translate(list(a))
def ext(poly,z0,z1):
    ps=[poly] if poly.geom_type=='Polygon' else list(poly.geoms); r=[]
    for p in ps:
        p=sg.polygon.orient(p); r+= [np.array(p.exterior.coords)[:-1]]+[np.array(i.coords)[:-1] for i in p.interiors]
    return m3.CrossSection.even_odd(r).extrude(z1-z0).translate([0,0,z0])
def cyl(p,q,r,n=32):
    p=np.array(p,float);q=np.array(q,float);d=q-p;L=np.linalg.norm(d);R=trimesh.geometry.align_vectors([0,0,1],d/L)[:3,:3]
    return m3.Manifold.cylinder(L,r,r,n).transform(np.c_[R,p])
ot=trimesh.load(W+'outer.stl'); outer=Mf(ot)
sc=o3d.t.geometry.RaycastingScene(); sc.add_triangles(o3d.core.Tensor(np.asarray(ot.vertices,np.float32)),o3d.core.Tensor(np.asarray(ot.faces,np.uint32)))
def depth(P): return -INSET-sc.compute_signed_distance(o3d.core.Tensor(np.asarray(P,np.float32))).numpy()
def section(axis,c):
    n=np.zeros(3);n[axis]=1; s=ot.section(plane_origin=n*c,plane_normal=n); k=[i for i in range(3) if i!=axis]
    return max(polygonize(unary_union([sg.LineString(d[:,k]) for d in s.discrete])),key=lambda p:p.area)
from OCP.IGESControl import IGESControl_Reader
r=IGESControl_Reader(); r.ReadFile('/home/claude/src/v3.igs'); r.TransferRoots(); F6=cq.Shape.cast(r.OneShape()).Faces()[6]
v,t=F6.tessellate(0.05,0.05); dk=trimesh.Trimesh([(76.22-p.x,p.y,p.z) for p in v],t)
g=[]
for x in np.arange(20,1179,5):
    s=dk.section(plane_origin=[x,0,0],plane_normal=[1,0,0])
    if s is not None: g.append((x,np.abs(s.vertices[:,1]).max(),s.vertices[:,2].mean(),np.ptp(s.vertices[:,2])))
g=np.array(g)
zd=interp1d(g[:,0],g[:,2],fill_value='extrapolate')
ye=g[-1,1]-(1181.2-g[-1,0])*.13
panel=sg.Polygon([(18.35,0.)]+[(a,b) for a,b in g[:,:2]]+[(1181.2,ye),(1181.2,-ye)]+[(a,-b) for a,b in g[::-1,:2]]).buffer(0)
TD=3.0; TL=4.0; LEDGE=12.0
def deckprism(poly,below):
    a=ext(poly,0,300); xx=np.arange(-20,1212,8.); prof=sg.Polygon(list(zip(xx,zd(xx)-below))+[(xx[-1],300),(-20,300)])
    s=ext(prof,-250,250).transform(np.array([[1,0,0,0],[0,0,-1,0],[0,1,0,0]],float)); return a^s
FW=6.; TC=6.
import os
UC=[248.5,497.,735.,975.] if VAR=='long' else [100.,200.,300.,400.,497.,600.,700.,800.,900.,1000.,1100.]; ZR=-118.; ZF=float(os.environ.get('ZF','-350')); UF1=622.
NORIM=False; FH=30.; STUD=[586.,660.,734.]   # solid floor of the fin over the lead, M8 studs
def tfield(P):
    u,y,z=P.T
    t=np.full(len(u),1.9)
    if NORIM: return t
    col=lambda d: TC-np.clip(np.abs(d)-FW,0,None)
    for c in UC: t=np.maximum(t,np.where(z>ZR,col(u-c),0))
    t=np.maximum(t,np.where(z>ZR,col(y),0)); t=np.maximum(t,col(z-ZR))
    t=np.maximum(t,np.where((z<ZR)&(z>ZF),np.minimum(col(u-UF1),1.9+np.clip(z-(ZF+FH+2),0,None)),0))   # rim fades out at 45 deg so the floor slides in from below
    return np.maximum(t,np.where((u>1165)&(np.abs(y)<25)&(z>0),6.,0))
def mc(f,ax,h,tol,minv):
    f=f.copy(); f[[0,-1]]=-5; f[:,[0,-1]]=-5; f[:,:,[0,-1]]=-5
    if f.max()<=0: return m3.Manifold()
    f[np.abs(f)<1e-4]=1e-4
    V,F,_,_=marching_cubes(f,0.0,spacing=(h,)*3); V=V+np.array([a[0] for a in ax]); M=Mf(trimesh.Trimesh(V,F))
    if M.volume()<0: M=Mf(trimesh.Trimesh(V,F[:,::-1]))
    ps=[c for c in M.simplify(tol).decompose() if c.volume()>minv]
    return m3.Manifold.batch_boolean(ps,m3.OpType.Add) if ps else m3.Manifold()
def bodies(lo,hi,h):
    ax=[np.arange(l-4*h,k+4*h+1e-6,h) for l,k in zip(lo,hi)]
    G=np.stack(np.meshgrid(*ax,indexing='ij'),-1); sh=G.shape[:3]; P=G.reshape(-1,3).astype(np.float32); f=np.empty(len(P),np.float32); o=np.empty(len(P),np.float32)
    for i in range(0,len(P),2000000):
        q=P[i:i+2000000]; d=depth(q); o[i:i+2000000]=d; f[i:i+2000000]=np.minimum(d-tfield(q),zd(np.clip(q[:,0],0,1190))-INSET-TD-TL-q[:,2]); k=q[:,2]<-430; w=f[i:i+2000000]; w[k]=np.minimum(w[k],q[k,2]+474.7-INSET-2.2-.7*np.abs(q[k,1]))
    return (outer if INSET==0 else mc(o.reshape(sh),ax,h,0.03,1000)), mc(f.reshape(sh),ax,h,0.08,300)
def mast():
    o=sg.Polygon([(498,-27),(480,-27),(453,0),(480,27),(498,27)]); i=sg.Polygon([(497,-24),(480.9,-24),(456.9,0),(480.9,24),(497,24)])
    return ext(o,-124,200)-ext(i,-68,210)-ext(i,-130,-80)
B5=box([497,-200,-460],[500,200,200])
B5F=box([499,-6,-460],[507,6,200])

