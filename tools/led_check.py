# From which angles can each charge LED be seen, with the lid on and the real Tracker 3.0 mounted? Traces rays through the exported STLs.
from pathlib import Path; ROOT=Path(__file__).resolve().parents[1].as_posix()+'/'
import sys; sys.path.insert(0,str(__import__('pathlib').Path(__file__).parent)); from placed import placed
import numpy as np, trimesh
import os; T3=ROOT+'reference/tracker3-model/t3.stl'
if not os.path.exists(T3): raise SystemExit('Needs HTC\'s own 3D model of the Tracker 3.0, which is not in this repository. See tracker_fit.py.')
case,lid=placed('case.stl'),placed('lid.stl',13.4); half=case.extents[0]/2; front=case.bounds[1][1]
t=trimesh.load(T3); T=t.triangles+[0,0,18.]
T=T[(T[:,:,0].min(1)<-half+6)&(abs(T[:,:,1]-(front-19.8)).min(1)<45)]
def hit(o,d,tri):
    a,e1,e2=tri[:,0],tri[:,1]-tri[:,0],tri[:,2]-tri[:,0]; p=np.cross(d,e2); q=(e1*p).sum(1); k=abs(q)>1e-12; q=np.where(k,q,1)
    s=o-a; u=(s*p).sum(1)/q; c=np.cross(s,e1); v=(c*d).sum(1)/q; w=(e2*c).sum(1)/q
    return bool((k&(u>=0)&(v>=0)&(u+v<=1)&(w>1e-4)).any())
P=np.concatenate([case.triangles,lid.triangles]); ok=True
for n,b in enumerate((-16.3,-17.7,-19.1,-20.5),1):
    o=np.array([-half+4.05,front-1.3+b,10.0]); r={}
    for az in (-30,0,30):
        for who,tri in (('puck',P),('with tracker',np.concatenate([P,T]))):
            f=[e for e in range(0,90,2) if not hit(o,np.array([-np.cos(np.radians(e))*np.cos(np.radians(az)),np.cos(np.radians(e))*np.sin(np.radians(az)),np.sin(np.radians(e))]),tri)]
            r[az,who]=(min(f),max(f),len(f)==(max(f)-min(f))//2+1) if f else None
    g=r[0,'with tracker']; ok&=bool(g and g[0]<=4 and g[1]>=50)
    print('LED',n,' straight on, tracker mounted:',g,' 30 deg to the sides:',r[-30,'with tracker'],r[30,'with tracker'],' no tracker:',r[0,'puck'])
print('ALL FOUR LEDS CAN BE SEEN' if ok else 'LED HIDDEN')
