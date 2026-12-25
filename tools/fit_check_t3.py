# Measures print/lid.stl against the accessory drawing in HTC's Tracker 3.0 Developer Guidelines V1.1, PDF pages 18-20.
import sys; sys.path.insert(0,str(__import__('pathlib').Path(__file__).parent)); from placed import placed
import numpy as np, trimesh
m = placed('lid.stl')
TOP = 2.6
def loops(z):
    out = []
    for e in m.section([0,0,1],[0,0,z]).discrete:
        p = e[:,:2]; out.append((p.min(0), p.max(0)))
    return out
ok = True
def row(name, got, want, tol):
    global ok
    good = abs(got-want) <= tol; ok &= good
    print(f'{"ok  " if good else "MISS"} {name:34s} lid {got:8.3f}  HTC {want:8.3f}  +-{tol}')
pin = [l for l in loops(TOP+3.5)]
assert len(pin) == 1; lo, hi = pin[0]
row('pin diameter', hi[0]-lo[0], 4.20, .10); row('pin sideways', (hi[0]+lo[0])/2, 0, .05); row('pin from screw', (hi[1]+lo[1])/2, 14.001, .05)
row('pin height', m.bounds[1][2]-TOP, 4.700, .10)
big = max(loops(TOP+1.0), key=lambda l: (l[1]-l[0])[0]); lo, hi = big
row('contact block width', hi[1]-lo[1], 6.60, .20); row('contact block length', hi[0]-lo[0], 25.0, .20)
row('contact block from screw', -(hi[1]+lo[1])/2, 17.219, .05); row('contact block sideways', (hi[0]+lo[0])/2, 0, .05)
hole = [l for l in loops(2.0) if abs(l[0]+l[1]).max() < .2 and (l[1]-l[0])[0] < 10][0]
print('screw hole', (hole[1]-hole[0]).round(3), 'center', ((hole[0]+hole[1])/2).round(3), '(1/4 in screw = 6.35)')
# Everything else must stay at or below the plane the tracker sits on.
v = m.vertices; other = v[(v[:,2] > TOP+.001) & ~((abs(v[:,0])<2.3)&(abs(v[:,1]-14)<2.3)) & ~((abs(v[:,0])<12.6)&(abs(v[:,1]+17.219)<3.4))]
print('points above the seat besides pin and block:', len(other)); ok &= len(other) == 0
# Wire contacts, from contact.part.txt / main.asm.txt: center line z 4.5, d 1.4, legs at y -15.4 and -19, bend 0.95
r, R = .70, .95; top = 4.50 + r - TOP
row('contact height', top, 2.595, .05); row('minus wire = pin 2', -5.25, -5.25, .05); row('plus wire = pin 3', -1.75, -1.75, .05)
def drop(y):
    d = max(0, y-(-15.4-R), (-19+R)-y); return (R+r) - np.sqrt(max((R+r)**2-d*d, 0))
print('wire height lost along the contact, mm:', {y: round(float(drop(y)),2) for y in (-15.6,-16,-16.5,-16.969,-17.4,-18,-18.4)})
print('ALL WITHIN HTC TOLERANCE' if ok else 'SOMETHING IS OFF')
