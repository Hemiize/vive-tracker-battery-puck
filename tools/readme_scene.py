# One movable 3D scene for the README animations: every part keeps its own actors, so frames only move them.
from pathlib import Path; ROOT=Path(__file__).resolve().parents[1].as_posix()+'/'
import sys, numpy as np, vtk; sys.path.insert(0,ROOT+'tools')
from vtk.util.numpy_support import vtk_to_numpy
from PIL import Image, ImageDraw, ImageFilter
import render as g
THEME=dict(
 light=dict(bg='#efe9dd',ink='#1b1f26',soft='#5d584c',line='#f08a00',hot='#a65300',chip='#e2d9c6',model=dict(case='#3f4550',lid='#4c535f',tracker='#2c3038',ls0='#a9b1bc',ls1='#a9b1bc',ls2='#a9b1bc')),
 dark=dict(bg='#1b1e24',ink='#f4eee2',soft='#aaa598',line='#ff9d1f',hot='#ffb555',chip='#2b2f37',model=dict(case='#646d7c',lid='#788292',tracker='#4a515d',ls0='#c3cad4',ls1='#c3cad4',ls2='#c3cad4')))
PARTS=['case','nut','board','switch','cell','screw','lid','cminus','cplus','ls0','ls1','ls2']
LED=[(-29.8,26.9+y,10.2) for y in (-16.3,-17.7,-19.1,-20.5)]
class Stage:
    def __init__(s,theme,view,size,parts=PARTS,tracker=True):
        t=THEME[theme]; g.C.update(t['model']); g.C['#39ff6a']='#244a33'; s.t=t; s.size=size; s.sc=g.Scene('x',view,size=size,bg=t['bg']); s.act={}
        for n in parts: s.act[n]=s._new(lambda: s.sc.part(n))
        if tracker: s.act['tracker']=s._new(lambda: g.tracker(s.sc,dz=0))
        s.pos={n:(0,0,0) for n in s.act}
        if tracker: s.move('tracker',18.5)
        f=-s.sc.view/np.linalg.norm(s.sc.view); rt=np.cross(f,(0,0,1)); s.rt=rt/np.linalg.norm(rt); s.f=f; s.up=np.cross(s.rt,f); s.w=None
    def _list(s): a=s.sc.r.GetActors(); a.InitTraversal(); return [a.GetNextActor() for _ in range(a.GetNumberOfItems())]
    def _new(s,fn): b=set(map(id,s._list())); fn(); return [a for a in s._list() if id(a) not in b]
    def move(s,n,z):
        s.pos[n]=(0,0,z)
        for a in s.act[n]: a.SetPosition(0,0,z)
    def fit(s,margin=1.05):
        q=[]
        for n,A in s.act.items():
            for a in A:
                pd=a.GetMapper().GetInput()
                if pd.GetNumberOfPoints(): P=vtk_to_numpy(pd.GetPoints().GetData())+np.array(s.pos[n]); q.append(np.stack([P@s.rt,P@s.up],1))
        q=np.concatenate(q); return q.min(0),q.max(0)
    def camera(s,lo,hi,margin=1.05):
        W,H=s.size; s.c=(lo+hi)/2; s.h=float(max((hi-lo)/2*(H/W,1))*margin); fp=s.rt*s.c[0]+s.up*s.c[1]; cam=s.sc.r.GetActiveCamera(); cam.ParallelProjectionOn(); cam.SetFocalPoint(*fp); cam.SetPosition(*(fp-s.f*400)); cam.SetViewUp(*s.up); cam.SetParallelScale(s.h); cam.SetClippingRange(1,1000); s.sc.r.RemoveAllLights()
        for p,i in (((-.5,.9,1.2),.80),((.9,.2,.7),.40),((0,-.8,.6),.18)):
            l=vtk.vtkLight(); l.SetLightTypeToCameraLight(); l.SetPosition(*p); l.SetFocalPoint(0,0,0); l.SetIntensity(i); s.sc.r.AddLight(l)
    def xy(s,p): W,H=s.size; q=np.array(p,float); return (W/2+(q@s.rt-s.c[0])/s.h*H/2, H/2-(q@s.up-s.c[1])/s.h*H/2)
    def shot(s,leds=(0,0,0,0)):
        W,H=s.size
        if s.w is None: s.w=vtk.vtkRenderWindow(); s.w.SetOffScreenRendering(1); s.w.SetMultiSamples(0); s.w.SetSize(2*W,2*H); s.w.AddRenderer(s.sc.r)
        s.w.Render(); a=vtk.vtkWindowToImageFilter(); a.SetInput(s.w); a.ReadFrontBufferOff(); a.SetInputBufferTypeToRGB(); a.Update(); d=a.GetOutput(); x,y,_=d.GetDimensions()
        im=Image.fromarray(vtk_to_numpy(d.GetPointData().GetScalars()).reshape(y,x,3)[::-1]).resize((W,H),Image.LANCZOS)
        if any(leds):
            k=H/2/s.h; glow=Image.new('RGB',(W,H)); d=ImageDraw.Draw(glow); core=Image.new('RGB',(W,H)); e=ImageDraw.Draw(core)
            for p,v in zip(LED,leds):
                if v: X,Y=s.xy(p); r=1.9*k; d.ellipse((X-r,Y-r,X+r,Y+r),fill=tuple(int(v*c) for c in (30,190,85))); r=.55*k; e.ellipse((X-r,Y-r,X+r,Y+r),fill=tuple(int(v*c) for c in (170,255,190)))
            from PIL import ImageChops
            im=ImageChops.screen(ImageChops.screen(im,glow.filter(ImageFilter.GaussianBlur(1.3*k))),core.filter(ImageFilter.GaussianBlur(.22*k)))
        return im
