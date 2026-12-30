import numpy as np,trimesh,glob,os,json
R=lambda r:np.array(r,float)
D=R([[0,0,1],[0,1,0],[-1,0,0]]); U=R([[0,0,-1],[0,1,0],[1,0,0]]); K=R([[1,0,0],[0,-1,0],[0,0,-1]]); Y=R([[0,0,1],[1,0,0],[0,1,0]]); Ym=R([[0,0,1],[-1,0,0],[0,-1,0]])
from scipy.spatial import ConvexHull
nn=np.array([.992469,0,-.122493]); nn/=np.linalg.norm(nn); TR=R([np.cross([0,1,0],-nn),[0,1,0],-nn])
res={}
for f in sorted(glob.glob('mould/asm/*.stl')):
    n=os.path.basename(f)[:-4]; m=trimesh.load(f)
    r={'fin':np.eye(3),'fin_floor':np.eye(3),'mould_hull_01':D,'mould_hull_02':D,'mould_hull_03':D,'mould_hull_04':U,'mould_hull_05':TR,'mould_transom':Y if 'stbd' in n else Ym,'mould_fin_upper_fwd':K,'mould_fin_upper_aft':K}[n.rsplit('_',1)[0]]
    assert abs(np.linalg.det(r)-1)<1e-9,n
    if n.startswith('fin_floor'): a=np.radians(45); r=np.array([[np.cos(a),np.sin(a),0],[-np.sin(a),np.cos(a),0],[0,0,1]])
    small='transom' in n; lim=200. if small else 300.; zmax=200. if small else 250.
    p=m.copy(); p.vertices=m.vertices@r.T; b=p.bounds; tr=-np.array([b[:,0].mean(),b[:,1].mean(),b[0,2]]); p.vertices+=tr; e=np.ptp(p.vertices,axis=0)
    fn=p.face_normals;tc=p.triangles_center; ov=lambda d:p.area_faces[(fn[:,2]<-np.cos(np.radians(d)))&(tc[:,2]>.3)].sum()/100
    p.export('mould/print/%s.stl'%n); res[n]=dict(printer='200x200x200' if small else 'large_300x300x250',size=e.round(1).tolist(),R=r.tolist(),t=tr.tolist(),watertight=bool(p.is_watertight),bodies=int(p.body_count),fits=bool(e[0]<=lim and e[1]<=lim and e[2]<=zmax))
    print(n,e.round(1),res[n]['watertight'],res[n]['bodies'],res[n]['fits'],'bed',(p.area_faces[(fn[:,2]<-.99)&(tc[:,2]<.3)].sum()/100).round(1),'ov>50',ov(40).round(1),'>65',ov(25).round(1))
json.dump(res,open('mould/pieces.json','w'),indent=1)
