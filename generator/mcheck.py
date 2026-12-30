import os; os.environ['INSET']='0'
from geo import *
import glob,json
ms={os.path.basename(f)[:-4]:trimesh.load(f) for f in sorted(glob.glob('mould/asm/mould_*_stbd.stl'))}
M={n:Mf(m) for n,m in ms.items()}
N=list(M); print('bodies',{n:m.body_count for n,m in ms.items()})
print('overlaps',[(a,b,round((M[a]^M[b]).volume(),1)) for i,a in enumerate(N) for b in N[i+1:] if (M[a]^M[b]).volume()>1])
U=m3.Manifold.batch_boolean(list(M.values()),m3.OpType.Add); print('hull intrusion mm3',round((U^outer).volume(),1))
# coverage: step .5 mm out of the skin and ask if inside the mould
np.random.seed(1); p,fi=trimesh.sample.sample_surface(ot,60000); n=ot.face_normals[fi]; k=(p[:,1]>.6)&(p[:,2]<zd(np.clip(p[:,0],0,1190))-.6); p=p[k]+n[k]*.4
u=T(U); s2=o3d.t.geometry.RaycastingScene(); s2.add_triangles(o3d.core.Tensor(np.asarray(u.vertices,np.float32)),o3d.core.Tensor(np.asarray(u.faces,np.uint32)))
ins=s2.compute_occupancy(o3d.core.Tensor(p.astype(np.float32))).numpy()>.5; q=p[~ins]; print('uncovered',len(q),'of',len(p)); print(q[:60].round(1).tolist())
# pull each piece straight out sideways off the hull
for n,m in M.items(): print(n,'pull +y overlap',[round((m.translate([0,k,0])^outer).volume(),1) for k in(.5,2,10)])
F=(U+U.mirror([0,1,0])); print('halves clash',round((U^U.mirror([0,1,0])).volume(),1))
B=json.load(open('mould/bolts.json')); AX=[np.array([1.,0,0]),np.array([0,1.,0]),np.array([0,0,1.]),None]
bad=[]
for p,a,k in B:
    if a==3: continue
    p=np.array(p);n=AX[a]; R=cyl(p+n*.2,p+n*4.8,4.4,24)-cyl(p-n,p+n*8,2.2,24); v=(R^U).volume()/R.volume(); 
    R2=cyl(p-n*4.8,p-n*.2,4.4,24)-cyl(p-n*8,p+n,2.2,24); w=1 if a==1 else (R2^U).volume()/R2.volume()
    if min(v,w)<.9: bad.append((k,p.round().tolist(),round(v,2),round(w,2)))
print('bolt seats short of material',bad)
