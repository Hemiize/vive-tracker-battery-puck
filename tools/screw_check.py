# Runs the screw-on path on the exported STLs: lid closing over the standing screw, key through the nut, thread left for the tracker.
from pathlib import Path; ROOT=Path(__file__).resolve().parents[1].as_posix()+'/'
import sys; sys.path.insert(0,str(__import__('pathlib').Path(__file__).parent)); from placed import placed
import trimesh, numpy as np
P=__import__('os').environ.get('PUCK_PRINT',ROOT+'print/'); tf=trimesh.transformations; ok=True
def load(n,z=0): return placed(n,z)
def cyl(r,z0,z1,x=0,y=0,n=64):
    c=trimesh.creation.cylinder(radius=r,height=z1-z0,sections=n); c.apply_translation([x,y,(z0+z1)/2]); return c
def vol(*m): return float(trimesh.boolean.intersection(list(m),engine='manifold').volume)
def say(t,good,x=''):
    global ok; ok&=bool(good); print('ok  ' if good else 'FAIL',t,x)
case,lid=load('case.stl'),load('lid.stl',0)
HALF=case.extents[0]/2; MID=float(__import__('os').environ.get('PUCK_MID',-5.65)); BACK=HALF-MID; FRONT=HALF+MID  # how far the middle of the square is from the screw
H=13.4; T=2.6; HEAD=3.35; LEN=7.94; NUT0=1.6; NUT1=7.16
# 1. lid tips over the cell-side edge, over a screw that stands on the nut (tip at 18.45)
tip=NUT1+HEAD+LEN
SCREWS=[cyl(3.175,NUT1+HEAD,tip-.6,0,d) for d in (0,.12,-.12)]
piv=np.array([0,1.1-BACK,0]); worst=0
for a in (9,8,7,6.5,6,5.5,5,4,3,2,1,0):
    best=9e9
    for dy in (0,.1,.2,.4,.7,1.1,1.6):
        for dz in (.02,.1,.3):
            m=lid.copy(); m.apply_translation(-piv); m.apply_transform(tf.rotation_matrix(np.radians(a),[1,0,0])); m.apply_translation(piv+[0,dy,H+dz])
            v=vol(case,m)
            if v<best:
                sv=min(vol(m,q) for q in SCREWS)
                best=min(best,v+sv)
            if best<.01: break
        if best<.01: break
    print('     %.1f deg: overlap %.3f mm3'%(a,best)); worst=max(worst,best)
say('lid tips down over hook and standing screw',worst<.05,f'worst overlap {worst:.3f} mm3')
# 2. 5/32 and 4 mm keys: corner size against the smallest 1/4-20 nut bore, and the free path from below
for n,af in (('5/32 in',3.969),('4 mm',4.0)): say(f'{n} key passes the nut', af/np.cos(np.pi/6)<4.98, f'{af/np.cos(np.pi/6):.2f} mm across corners, bore 4.98 mm')
say('way from below is open',vol(case,cyl(2.49,-1,H))<1e-3)
say('strap screw way is open',vol(case,cyl(3.175,-1,NUT0+.01))<1e-3)
# 3. room for screw head and nut
say('screw head turns freely',vol(case,cyl(5.55,NUT1,H))<1e-3)
nut=trimesh.creation.cylinder(radius=11.11/2/np.cos(np.pi/6),height=5.56,sections=6)
def nutat(ang,z): n=nut.copy(); n.apply_transform(tf.rotation_matrix(np.radians(ang),[0,0,1])); n.apply_translation([0,0,z+2.78+.01]); return n
fit=[a for a in range(0,60,5) if vol(case,nutat(a,NUT0))<1e-3]; blocked=[a for a in range(0,60,5) if vol(case,nutat(a,NUT0))>1]
say('nut drops in',len(fit)>0); say('nut cannot turn',len(blocked)>0)
say('nut stays held when a strap screw lifts it',min(vol(case,nutat(a+20,10.05-5.56-.02)) for a in fit)>1)
# 4. threads
ex=LEN-T; say('thread into the tracker, mm',4.5<=ex<=6.0,f'{ex:.2f} = {ex/1.27:.1f} turns (Jelly V2: about 6 mm)')
print('     longest strap screw above the strap plate before it meets the tracker screw: %.1f mm'%(H-HEAD))
print('     pin %.1f mm engaged when the screw tip first touches the tracker'%(4.7-(tip-H-T)))
# 5. M3 screws: heads flush, bite
case_s=(10.6,3.5),(round(HALF-4.85,2),round(FRONT-5.1,2)),(-5.4,round(FRONT-5.1,2))
for x,y in case_s:
    say(f'lid screw at {x},{y}: hole through lid, 5.4 mm bite in the post', vol(lid,cyl(1.55,-.1,T+.1,x,y))<1e-3 and vol(case,cyl(1.3,H-7.9,H,x,y))<1e-3 and vol(case,cyl(1.5,H-5.4,H,x,y))>1)
print('SCREW PATH OK' if ok else 'PROBLEM')
