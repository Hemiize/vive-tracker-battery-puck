# Mounts the exported lid and case on the real Tracker 3.0 STEP model and measures every place where they meet.
from pathlib import Path; ROOT=Path(__file__).resolve().parents[1].as_posix()+'/'
import sys; sys.path.insert(0,str(__import__('pathlib').Path(__file__).parent)); from placed import placed
import numpy as np, trimesh, os, time
from scipy import ndimage
from OCP.BRepTools import BRepTools
from OCP.BRep import BRep_Builder
from OCP.TopoDS import TopoDS_Shape
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.StlAPI import StlAPI_Writer
R=ROOT+'reference/tracker3-model/'; P=os.environ.get('PUCK_PRINT',ROOT+'print/')
if not os.path.exists(R+'t3.stl') and not os.path.exists(R+'t3.brep'):
    raise SystemExit('Needs HTC\'s own 3D model of the Tracker 3.0, which is not in this repository.\nGet it from HTC, export the STEP file as STL in mm, unturned, and save it as reference/tracker3-model/t3.stl')
if not os.path.exists(R+'t3.stl'):
    s=TopoDS_Shape(); BRepTools.Read_s(s,R+'t3.brep',BRep_Builder()); BRepMesh_IncrementalMesh(s,.02,False,.2,True)
    w=StlAPI_Writer(); w.ASCIIMode=False; w.Write(s,R+'t3.stl')
t=trimesh.load(R+'t3.stl'); print('tracker mesh',len(t.faces),'watertight',t.is_watertight,t.bounds.round(2).tolist())
v=t.vertices
SEAT=-2.0
def load(n,z): return placed(n,z)
# lid top (2.6 above its underside) meets the tracker's seat
lid=load('lid.stl',SEAT-2.6); case=load('case.stl',SEAT-2.6-13.4)
tr=trimesh.triangles
inside=(abs(v[:,0])<31)&(v[:,1]>-45.2)&(v[:,1]<31)
# --- height map: lowest tracker surface against highest puck surface, straight up, 0.1 mm grid
S=.1; X0,Y0,NX,NY=-40,-46,801,781
def hmap(m,low):
    H=np.full((NX,NY),np.inf if low else -np.inf); T=m.triangles
    for a,b,c in T:
        lo=np.minimum(np.minimum(a,b),c); hi=np.maximum(np.maximum(a,b),c)
        i0,i1=max(0,int(np.ceil((lo[0]-X0)/S))),min(NX-1,int((hi[0]-X0)/S)); j0,j1=max(0,int(np.ceil((lo[1]-Y0)/S))),min(NY-1,int((hi[1]-Y0)/S))
        if i1<i0 or j1<j0: continue
        d=(b[0]-a[0])*(c[1]-a[1])-(c[0]-a[0])*(b[1]-a[1])
        if abs(d)<1e-9: continue
        x=(X0+S*np.arange(i0,i1+1))[:,None]; y=(Y0+S*np.arange(j0,j1+1))[None,:]
        u=((x-a[0])*(c[1]-a[1])-(c[0]-a[0])*(y-a[1]))/d; w=((b[0]-a[0])*(y-a[1])-(x-a[0])*(b[1]-a[1]))/d
        k=(u>=-1e-6)&(w>=-1e-6)&(u+w<=1+1e-6); z=a[2]+u*(b[2]-a[2])+w*(c[2]-a[2]); V=H[i0:i1+1,j0:j1+1]
        if low: V[k]=np.minimum(V,z)[k]
        else: V[k]=np.maximum(V,z)[k]
    return H
near=t.triangles[:,:,2].min(1)<8; tt=trimesh.Trimesh(t.vertices,t.faces[near],process=False)
t0=time.time(); A=hmap(tt,True); B=hmap(lid,False); print('maps %.0f s'%(time.time()-t0)); np.savez('hm.npz',A=A,B=B)

# --- pass or fail. The rubber-like friction pad stands 0.5 mm below the metal ring (z -2.0), so everything is judged squeezed flat and not squeezed.
ok=True
def say(n,good,x=''):
    global ok; ok&=bool(good); print('ok  ' if good else 'FAIL',n,x)
ax=lambda x:int(round((x-X0)/S)); ay=lambda y:int(round((y-Y0)/S))
def sec(z,x0,x1,y0,y1):
    out=[]
    for e in t.section([0,0,1],[0,0,z]).discrete:
        lo,hi=e[:,:2].min(0),e[:,:2].max(0)
        if lo[0]>x0 and hi[0]<x1 and lo[1]>y0 and hi[1]<y1: out.append((lo,hi))
    return max(out,key=lambda q:(q[1]-q[0]).prod())
def lsec(z,x0,x1,y0,y1):
    out=[]
    for e in lid.section([0,0,1],[0,0,SEAT+z]).discrete:
        lo,hi=e[:,:2].min(0),e[:,:2].max(0)
        if lo[0]>x0 and hi[0]<x1 and lo[1]>y0 and hi[1]<y1: out.append((lo,hi))
    return max(out,key=lambda q:(q[1]-q[0]).prod())
pad=np.isfinite(A)&(A<SEAT-.02); holes=np.zeros_like(pad)
g=A-B; g[~np.isfinite(g)]=np.nan
X,Y=np.meshgrid(X0+S*np.arange(NX),Y0+S*np.arange(NY),indexing='ij')
rec=(abs(X)<13)&(abs(Y+17.22)<3.9)
body=np.isfinite(g)&~ndimage.binary_dilation(pad,iterations=2)&~((abs(X)<14.2)&(abs(Y+17.22)<5.1))&(np.hypot(X,Y)>5.1)&(np.hypot(X,Y-14)>3.75)&~((X<-6.3)&(X>-26.2)&(Y>2.1)&(Y<17.7))  # rings and label recess lie at seat height
say('tracker body clears the lid outside the pad',np.nanmin(np.where(body,g,np.nan))>.3,'%.2f mm at the closest'%np.nanmin(np.where(body,g,np.nan)))
say('metal ring and pad rest on flat lid',abs(np.nanmax(B[(np.hypot(X,Y)>3.7)&(np.hypot(X,Y)<4.7)])-SEAT)<.02)
print('     pad stands %.2f mm below the ring, %.0f mm2 of it on the lid'%(SEAT-A[pad].min(),pad.sum()*S*S))
for d in (.3,2.0,4.0): 
    h,q=sec(SEAT+d,-6,6,9,19),lsec(d,-6,6,9,19); c=min((q[0]-h[0]).min(),(h[1]-q[1]).min()) if d>1.1 else 9
    if d>1.1: say('pin in its hole, %.1f mm up'%d,c>.1,'%.2f mm free on the tightest side'%c)
say('pin does not reach the bottom',A[ax(0),ay(14)]-B[ax(0),ay(14)]>.3,'%.2f mm left'%(A[ax(0),ay(14)]-B[ax(0),ay(14)]))
for d in (1.2,1.5,1.7,1.95):
    h,q=sec(SEAT+d,-16,16,-24,-11),lsec(d,-14,14,-22,-12); c=min((q[0]-h[0]).min(),(h[1]-q[1]).min()); say('contact block in its recess, %.2f mm up'%d,c>.1,'%.2f mm free on the tightest side'%c)
for n,x in (('2 minus',-5.25),('3 plus',-1.75)):
    w=A[ax(x-.7):ax(x+.7)+1,ay(-17.3):ay(-15.7)+1]; tip=w.min(); flush=A[ax(-3.5),ay(-18.5)]
    for m,dz in (('pad squeezed flat',0),('pad not squeezed',-.5)):
        c=SEAT+dz+2.6-tip; say('pin %s, %s'%(n,m),.3<c<flush-tip-.15,'pressed in %.2f of %.2f mm'%(c,flush-tip))
oth=[SEAT+2.0-A[ax(x-.7):ax(x+.7)+1,ay(-17.3):ay(-15.7)+1].min() for x in (-8.75,1.75,5.25,8.75)]
say('the four unused pins press on plastic only',max(oth)<1.4,'%.2f mm'%max(oth))
top=A[ax(0),ay(0)]
for m,dz in (('pad squeezed flat',0),('pad not squeezed',-.5)): say('screw, %s'%m,(5.34+dz)/1.27>3.5 and top-(SEAT+5.34+dz)>.5,'%.2f mm of thread = %.1f turns, %.1f mm left to the bottom'%(5.34+dz,(5.34+dz)/1.27,top-(SEAT+5.34+dz)))
under=v[(v[:,1]>28.2)&(abs(v[:,0]+21.1)<7)][:,2].min(); room=under-(SEAT-2.6-13.4+8.1+1.2+1.6)
say('USB plug passes under the tracker',room>3.6,'%.1f mm from socket middle up to the tracker: plugs up to %.0f mm thick'%(room,2*room-.4))
mid=(v[:,:2].min(0)+v[:,:2].max(0))/2; pm=(case.bounds[0]+case.bounds[1])[:2]/2; e=case.extents
say('tracker body over the middle of the puck',abs(mid-pm).max()<.1,'off by %.2f and %.2f mm'%tuple(mid-pm))
say('puck is an exact square',abs(e[0]-e[1])<.005,'%.2f x %.2f x %.2f mm'%tuple(e))
print('FITS THE REAL TRACKER 3.0' if ok else 'PROBLEM')
