# lead tip = the fin itself below ZJ, 1.2 mm inside the skin (same allowance in both options), true shape
from geo import *
import json
KG=10.5; RHO=11.34; h=.8
ax=[np.arange(480,900,h),np.arange(-22,22.01,h),np.arange(-477,-330,h)]
G=np.stack(np.meshgrid(*ax,indexing='ij'),-1); f=(depth(G.reshape(-1,3))).reshape(G.shape[:3])
S=mc(np.pad(f,((0,0),(0,0),(0,4)),mode='edge'),[ax[0],ax[1],np.r_[ax[2],ax[2][-1]+h*np.arange(1,5)]],h,.03,1000)
ST=[586.,660.,734.]; EMB=80.
def studs(top): 
    r=[cyl([u,0,top-EMB],[u,0,top+5],4.0) for u in ST]+[cyl([u,0,top-EMB+4],[u,0,top-EMB+10.5],7.5,6) for u in ST]+[cyl([u,0,top-EMB+10.5],[u,0,top-EMB+12.1],8.0) for u in ST]
    return m3.Manifold.batch_boolean(r,m3.OpType.Add)
def blk(t): return (S^box([400,-40,-500],[950,40,t]))
a,b=-400.,-335.
for _ in range(14):
    c=(a+b)/2; v=(blk(c)-studs(c)).volume()/1e6*RHO; a,b=(c,b) if v<KG else (a,c)
top=round(c,1); M=max(blk(top).decompose(),key=lambda q:q.volume()); N=M-studs(top); t=T(N); full=T(M); full=max(full.split(only_watertight=False),key=lambda q:abs(q.volume))
print('top',top,'height',round(top+474.7,1),'block h',np.ptp(full.vertices,axis=0).round(1),'kg',N.volume()/1e6*RHO,'CG',t.center_mass.round(1),full.is_watertight,full.body_count)
sec=ot.section(plane_origin=[0,0,top],plane_normal=[0,0,1]); print('fin at joint',sec.bounds.round(1).tolist())
for u in ST:
    print(u,'half thickness at',[ (z,round(float(depth(np.array([[u,0,top-z]]))[0]),1)) for z in(0,40,EMB)])
# undercut if pulled straight up from an open mould
n=full.face_normals; tc=full.triangles_center; k=(n[:,2]>.0)&(tc[:,2]<top-.1); print('undercut faces cm2',full.area_faces[k&(n[:,2]>.01)].sum()/100,'worst deg',np.degrees(np.arcsin(n[k,2].max())) if k.any() else 0)
full.export('lead_tip.stl'); json.dump(dict(top=top,ST=ST,EMB=EMB,cg=t.center_mass.tolist(),kg=N.volume()/1e6*RHO),open('lead.json','w'))

# undercut depth: how far a lower level sticks out past the levels above it
g=f[:,:,ax[2]<=top]; ab=np.minimum.accumulate(g[:,:,::-1],axis=2)[:,:,::-1]; q=(g>0)&(ab<0); print('undercut max mm',-(ab[q].min()) if q.any() else 0,'cm3',q.sum()*h**3/1e3)
SHR=1.01; p=full.copy(); p.apply_scale(SHR); q=Mf(p)
for u in(ST[0],ST[2]): q=q-cyl([u*SHR,0,top*SHR-20],[u*SHR,0,top*SHR+5],2.1)
q=q-cyl([ST[1]*SHR,0,top*SHR-2],[ST[1]*SHR,0,top*SHR+5],2.1); q=T(q.simplify(.01)); print('pattern',np.ptp(q.vertices,axis=0).round(1),q.is_watertight,q.body_count,q.volume/1e3); q.export('hull/asm/fin_lead_pattern.stl')
# stud template: same outline as the bearing strip, guides the drill and the bar that holds the studs over the mould
L0,L1,HW=ST[0]-14,ST[2]+14,9.
t=ext(sg.box(L0,-HW,L1,HW).buffer(-3).buffer(3)-unary_union([sg.Point(u,0).buffer(4.25,32) for u in ST])-sg.Polygon([(L0,-1.5),(L0+3,0),(L0,1.5)]),top+27,top+31); T(t).export('hull/asm/stud_template.stl'); print('template',L1-L0,2*HW)
T(M).export('lead_tip_solid.stl'); T(M-studs(top)).export('imp/lead_tip.stl')
T(ext(sg.box(L0,-HW,L1,HW).buffer(-3).buffer(3)-unary_union([sg.Point(u,0).buffer(4.25,32) for u in ST]),0,4)).export('imp/bearing_strip.stl')
for i,e in(('stud_m8',25.),('stud_m8_mould',30.)):   # origin on the lead top; e = floor thickness
    z=1+e+4; T(m3.Manifold.batch_boolean([cyl([0,0,-EMB],[0,0,50],4.),cyl([0,0,-EMB+4],[0,0,-EMB+10.5],7.5,6),cyl([0,0,-EMB+10.5],[0,0,-EMB+12.1],8.),cyl([0,0,z],[0,0,z+1.6],8.),cyl([0,0,z+1.6],[0,0,z+9.6],7.5,6)],m3.OpType.Add)).export('imp/%s.stl'%i)
