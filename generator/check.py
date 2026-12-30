import json,os,sys
d=sys.argv[1]; os.environ['VAR']='long'; os.environ['INSET']='0'
from geo import *
J=json.load(open(d+'/pieces.json')); ms={}
for n,p in J.items():
    m=trimesh.load(d+'/print/%s.stl'%n); R=np.array(p['R']); q=m.copy(); q.vertices=(m.vertices-np.array(p['t']))@R; ms[n]=q
    s=q.sample(20000); dd=depth(s); outer_pts=dd[dd<1.75]
    print(n,'watertight',m.is_watertight,'bodies',m.body_count,np.ptp(m.vertices,axis=0).round(1).tolist(),'min depth',dd.min().round(2),'median skin',np.median(outer_pts).round(3))
N=list(ms); bad=0
for i,a in enumerate(N):
    for b in N[i+1:]:
        A,B=ms[a],ms[b]
        if (A.bounds[0]<=B.bounds[1]+.1).all() and (B.bounds[0]<=A.bounds[1]+.1).all():
            v=(Mf(A)^Mf(B)).volume()
            if v>1: print('overlap',a,b,v); bad+=1
print('overlaps',bad)
