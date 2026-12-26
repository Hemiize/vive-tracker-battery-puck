# Loads an exported case or lid into the tracker's own axes: screw hole at 0,0 and pin toward +y, however the exporter turned it.
from pathlib import Path; ROOT=Path(__file__).resolve().parents[1].as_posix()+'/'
import numpy as np, trimesh
P=__import__('os').environ.get('PUCK_PRINT',ROOT+'print/')
def placed(name,z=0.,mid=float(__import__('os').environ.get('PUCK_MID',-5.65))):
    for k in (0,-90,90,180):
        m=trimesh.load(P+name); m.apply_transform(trimesh.transformations.rotation_matrix(np.radians(k),[0,0,1])); b=m.bounds
        m.apply_translation([-(b[0][0]+b[1][0])/2,mid-(b[0][1]+b[1][1])/2,-b[0][2]])
        for e in m.section([0,0,1],[0,0,1.3]).discrete:
            lo,hi=e[:,:2].min(0),e[:,:2].max(0)
            if abs(lo+hi).max()<.1 and 6<(hi-lo)[0]<7.5: m.apply_translation([0,0,z]); return m
    raise SystemExit(name+': no screw hole at 0,0 in any direction')
