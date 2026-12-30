import numpy as np,trimesh,glob,os,json
V=os.environ.get('VAR','long'); W='/home/claude/v4/hull/'
def R(rows): return np.array(rows,float)
A={}
aft_down=lambda c:(R([[0,0,1],[0,-1,0],[-1,0,0]]))  # zp=-u ; xp=z ; yp=-y
D=R([[0,0,1],[0,1,0],[-1,0,0]]); U=R([[0,0,1],[0,1,0],[1,0,0]]) ; U=R([[0,0,-1],[0,1,0],[1,0,0]]); K=R([[1,0,0],[0,-1,0],[0,0,-1]])
for M in(D,U,K): assert abs(np.linalg.det(M)-1)<1e-9
res={}
for f in sorted(glob.glob(W+'asm/*.stl')):
    n=os.path.basename(f)[:-4]; m=trimesh.load(f); small=n.startswith('zzz')
    if n[:4]=='hull' and m.bounds[1][0]<1180: r=D if m.bounds[1][0]<498 else U
    elif n[:4]=='hull':
        t=m.triangles_center; k=(m.face_normals[:,0]>.95)&(t[:,2]>15)&(t[:,2]<105)&(np.abs(t[:,1])<115)&(t[:,0]>1170)
        q=t[k]; w=m.area_faces[k]; c=np.average(q,axis=0,weights=w); nn=np.linalg.svd((q-c)*np.sqrt(w)[:,None],full_matrices=False)[2][2]; nn*=np.sign(nn[0])
        print(n,'transom normal',nn.round(4),'flat within',np.ptp((q-c)@nn).round(3),'rake',np.degrees(np.arctan2(-nn[2],nn[0])).round(2))
        nn[1]=0; nn/=np.linalg.norm(nn); ex=np.cross([0,1,0],-nn); r=R([np.cross([0,1,0],-nn),[0,1,0],-nn])
        assert abs(np.linalg.det(r)-1)<1e-6
    elif n.startswith('fin_upper') or n.startswith('fin_floor') or n=='stud_template': r=np.eye(3)
    else: r=K
    v=m.vertices@r.T; lim=200. if small else 300.
    h=trimesh.convex.convex_hull(v[:,:2]) if 0 else None
    from scipy.spatial import ConvexHull
    H=v[ConvexHull(v[:,:2]).vertices,:2]; best=min(((max(np.ptp(H@[np.cos(a),np.sin(a)]),np.ptp(H@[-np.sin(a),np.cos(a)])),abs(a),a) for a in np.radians(np.arange(-90,90.1,1))))
    a0=np.ptp(H,axis=0).max(); a=0. if a0<=lim-10 else best[2]
    rz=R([[np.cos(a),np.sin(a),0],[-np.sin(a),np.cos(a),0],[0,0,1]]); r=rz@r
    p=m.copy(); p.vertices=m.vertices@r.T; b=p.bounds; tr=-np.array([b[:,0].mean(),b[:,1].mean(),b[0,2]]); p.vertices+=tr
    ext=np.ptp(p.vertices,axis=0); zmax=200. if small else 250.
    fn=p.face_normals; tc=p.triangles_center; ov=(fn[:,2]<-np.cos(np.radians(40)))&(tc[:,2]>.3); ov2=(fn[:,2]<-np.cos(np.radians(25)))&(tc[:,2]>.3)
    bed=p.area_faces[(fn[:,2]<-.99)&(tc[:,2]<.3)].sum()
    ok=ext[0]<=lim and ext[1]<=lim and ext[2]<=zmax+1e-3
    p.export(W+'print/%s.stl'%n)
    res[n]=dict(printer='200x200x200' if small else 'large_300x300x250',size=ext.round(1).tolist(),R=r.tolist(),t=tr.tolist(),angle=round(np.degrees(a)),watertight=bool(p.is_watertight),fits=bool(ok),vol=p.volume/1e3)
    print(n,ext.round(1),'fits',ok,'ang',round(np.degrees(a)),'bed cm2',round(bed/100,1),'overhang>50deg cm2',round(p.area_faces[ov].sum()/100,1),'>65deg',round(p.area_faces[ov2].sum()/100,1))
json.dump(res,open(W+'pieces.json','w'),indent=1)
