# Draws the step pictures for the PDF guide from print/assembly.step. Usage: render.py [scene ...]
from pathlib import Path; ROOT=Path(__file__).resolve().parents[1].as_posix()+'/'
import sys, json, os, numpy as np, vtk
from vtk.util.numpy_support import vtk_to_numpy
from OCP.STEPControl import STEPControl_Reader
from OCP.TopExp import TopExp_Explorer
from OCP.TopAbs import TopAbs_SOLID, TopAbs_EDGE, TopAbs_FACE
from OCP.TopoDS import TopoDS
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.StlAPI import StlAPI_Writer
OUT=ROOT+'build/img/'; TMP=OUT+'mesh/'; os.makedirs(TMP,exist_ok=True)
NAMES=['case','lid','cell','board','switch','nut','screw','ls0','ls1','ls2','cminus','cplus','jig']
if not os.path.exists(TMP+'jig.stl') or os.path.getmtime(TMP+'jig.stl')<os.path.getmtime(ROOT+'print/assembly.step'):
    r=STEPControl_Reader(); r.ReadFile(ROOT+'print/assembly.step'); r.TransferRoots(); e=TopExp_Explorer(r.OneShape(),TopAbs_SOLID)
    for n in NAMES:
        s=e.Current(); BRepMesh_IncrementalMesh(s,.03,False,.15,True); w=StlAPI_Writer(); w.ASCIIMode=False; w.Write(s,TMP+n+'.stl'); e.Next()
def stl(p):
    r=vtk.vtkSTLReader(); r.SetFileName(p); r.Update(); return r.GetOutput()
M={n:stl(TMP+n+'.stl') for n in NAMES}
C=dict(case='#aeb6c2',lid='#cfd5dd',cell='#dfe3e8',board='#2f8f5b',switch='#eceff2',nut='#c9a54a',screw='#8d96a3',ls0='#8d96a3',ls1='#8d96a3',ls2='#8d96a3',cminus='#d9803a',cplus='#d9803a',jig='#ee8a2f',tracker='#3c424d',
 red='#d6303a',black='#23262c',foam='#f6d98a',tape='#e3a21a',steel='#9aa3af',amber='#f08a00',white='#f7f7f4',iron='#4b5563')
def rgb(h): h=C.get(h,h).lstrip('#'); return [int(h[i:i+2],16)/255 for i in (0,2,4)]
class Scene:
    def __init__(s,name,view,up=(0,0,1),size=(1200,840),bg=None):
        s.name=name; s.view=np.array(view,float); s.up=up; s.size=size; s.r=vtk.vtkRenderer(); s.r.SetBackground(*(rgb(bg) if bg else (1,1,1))); s.lab={}; s.extra=[]
    def poly(s,pd,color,op=1.,edges=True,angle=28,T=None,lw=3.,spec=.12):
        if T is not None:
            f=vtk.vtkTransformPolyDataFilter(); f.SetTransform(T); f.SetInputData(pd); f.Update(); pd=f.GetOutput()
        c=vtk.vtkCleanPolyData(); c.SetInputData(pd); c.Update(); pd=c.GetOutput()
        n=vtk.vtkPolyDataNormals(); n.SetInputData(pd); n.SetFeatureAngle(32); n.SplittingOn(); n.Update()
        m=vtk.vtkPolyDataMapper(); m.SetInputData(n.GetOutput()); m.ScalarVisibilityOff(); a=vtk.vtkActor(); a.SetMapper(m); p=a.GetProperty(); p.SetColor(rgb(color)); p.SetOpacity(op); p.SetAmbient(.30); p.SetDiffuse(.74); p.SetSpecular(spec); p.SetSpecularPower(25); s.r.AddActor(a)
        m.SetResolveCoincidentTopologyToPolygonOffset()
        if edges:
            f=vtk.vtkFeatureEdges(); f.SetInputData(pd); f.BoundaryEdgesOff(); f.NonManifoldEdgesOff(); f.ManifoldEdgesOff(); f.FeatureEdgesOn(); f.SetFeatureAngle(angle); f.ColoringOff(); f.Update()
            m=vtk.vtkPolyDataMapper(); m.SetInputData(f.GetOutput()); m.ScalarVisibilityOff(); b=vtk.vtkActor(); b.SetMapper(m); q=b.GetProperty(); q.SetColor(rgb('#20242b')); q.SetLineWidth(lw*1.7); q.SetLighting(False); q.SetOpacity(min(1,op+.25)); s.r.AddActor(b)
        return a
    def part(s,n,color=None,op=1.,d=(0,0,0),rot=None,**k):
        if n=='board': dress(s,d[2])
        T=vtk.vtkTransform(); T.Translate(*d)
        if rot: c,ax,deg=rot; T.Translate(*c); T.RotateWXYZ(deg,*ax); T.Translate(*[-v for v in c])
        return s.poly(M[n],color or n,op,T=T,**k)
    def tube(s,pts,d,color,smooth=True,op=1.):
        pts=np.array(pts,float); vp=vtk.vtkPoints()
        if smooth and len(pts)>2:
            sp=vtk.vtkParametricSpline(); q=vtk.vtkPoints(); [q.InsertNextPoint(*p) for p in pts]; sp.SetPoints(q); f=vtk.vtkParametricFunctionSource(); f.SetParametricFunction(sp); f.SetUResolution(160); f.Update(); src=f.GetOutput()
        else:
            [vp.InsertNextPoint(*p) for p in pts]; l=vtk.vtkCellArray(); l.InsertNextCell(len(pts)); [l.InsertCellPoint(i) for i in range(len(pts))]; src=vtk.vtkPolyData(); src.SetPoints(vp); src.SetLines(l)
        t=vtk.vtkTubeFilter(); t.SetInputData(src); t.SetRadius(d/2); t.SetNumberOfSides(28); t.CappingOn(); t.Update(); s.poly(t.GetOutput(),color,op,edges=False,spec=.3)
        if not smooth: 
            for p in pts[1:-1]: s.ball(p,d,color,edges=False)
    def ball(s,p,d,color,edges=False):
        b=vtk.vtkSphereSource(); b.SetCenter(*p); b.SetRadius(d/2); b.SetThetaResolution(28); b.SetPhiResolution(28); b.Update(); s.poly(b.GetOutput(),color,edges=False,spec=.4)
    def box(s,lo,hi,color,op=1.,edges=True,T=None):
        b=vtk.vtkCubeSource(); b.SetBounds(lo[0],hi[0],lo[1],hi[1],lo[2],hi[2]); b.Update(); s.poly(b.GetOutput(),color,op,edges,T=T)
    def cyl(s,a,b,d,color,n=48,edges=True):
        a,b=np.array(a,float),np.array(b,float); l=vtk.vtkLineSource(); l.SetPoint1(*a); l.SetPoint2(*b); t=vtk.vtkTubeFilter(); t.SetInputConnection(l.GetOutputPort()); t.SetRadius(d/2); t.SetNumberOfSides(n); t.CappingOn(); t.Update(); tri=vtk.vtkTriangleFilter(); tri.SetInputData(t.GetOutput()); tri.Update(); s.poly(tri.GetOutput(),color,edges=edges,angle=50)
    def arrow(s,a,b,d=1.6,color='amber'):
        a,b=np.array(a,float),np.array(b,float); L=np.linalg.norm(b-a); u=(b-a)/L; h=d*2.6; s.cyl(a,b-u*h,d,color,edges=False)
        c=vtk.vtkConeSource(); c.SetDirection(*u); c.SetHeight(h); c.SetRadius(d*1.5); c.SetCenter(*(b-u*h/2)); c.SetResolution(40); c.Update(); s.poly(c.GetOutput(),color,edges=False)
    def arc(s,c,r,z,a0,a1,d=1.3,color='amber'):
        A=np.radians(np.linspace(a0,a1,50)); P=[(c[0]+r*np.cos(t),c[1]+r*np.sin(t),z) for t in A]; s.tube(P,d,color); s.arrow(P[-2],np.array(P[-1])+(np.array(P[-1])-P[-2])/np.linalg.norm(np.array(P[-1])-P[-2])*d*3,d,color)
    def label(s,k,p): s.lab[k]=p
    def save(s,zoom=1.,shift=(0,0),focus=None):
        W,H=s.size; w=vtk.vtkRenderWindow(); w.SetOffScreenRendering(1); w.SetMultiSamples(0); w.SetSize(2*W,2*H); w.AddRenderer(s.r); s.r.SetUseDepthPeeling(1); w.SetAlphaBitPlanes(1); s.r.SetMaximumNumberOfPeels(8)
        cam=s.r.GetActiveCamera(); cam.ParallelProjectionOn(); v=s.view/np.linalg.norm(s.view); cam.SetFocalPoint(0,0,0); cam.SetPosition(*(v*400)); cam.SetViewUp(*s.up); s.r.ResetCamera(); 
        # fit to what is really there
        f=np.array(cam.GetDirectionOfProjection()); u=np.array(cam.GetViewUp()); rt=np.cross(f,u); rt/=np.linalg.norm(rt); up=np.cross(rt,f); lo,hi=np.full(2,1e9),np.full(2,-1e9)
        ac=s.r.GetActors(); ac.InitTraversal()
        for _ in range(ac.GetNumberOfItems()):
            a=ac.GetNextActor(); pd=a.GetMapper().GetInput()
            if pd.GetNumberOfPoints()==0: continue
            P=vtk_to_numpy(pd.GetPoints().GetData()); q=np.stack([P@rt,P@up],1); lo=np.minimum(lo,q.min(0)); hi=np.maximum(hi,q.max(0))
        c=(lo+hi)/2; h=max((hi-lo)[1]/2,(hi-lo)[0]/2*H/W)*1.06/zoom; c=c if focus is None else np.array([np.dot(focus,rt),np.dot(focus,up)]); fp=rt*(c[0]+shift[0])+up*(c[1]+shift[1]); cam.SetFocalPoint(*fp); cam.SetPosition(*(fp-f*400)); cam.SetViewUp(*up); cam.SetParallelScale(h); cam.SetClippingRange(1,1000)
        s.r.RemoveAllLights()
        for p,i in (((-.5,.9,1.2),.78),((.9,.2,.7),.34),((0,-.8,.6),.16)):
            l=vtk.vtkLight(); l.SetLightTypeToCameraLight(); l.SetPosition(*p); l.SetFocalPoint(0,0,0); l.SetIntensity(i); s.r.AddLight(l)
        w.Render(); g=vtk.vtkWindowToImageFilter(); g.SetInput(w); g.ReadFrontBufferOff(); g.SetInputBufferTypeToRGB(); g.Update(); o=vtk.vtkPNGWriter(); o.SetFileName(OUT+s.name+'.png'); o.SetInputData(g.GetOutput()); o.Write()
        from PIL import Image; f_=OUT+s.name+'.png'; Image.open(f_).convert('RGB').resize((W,H),Image.LANCZOS).save(f_,optimize=True)
        L={}
        for k,p in s.lab.items():
            q=np.array(p,float)-fp; L[k]=[round(50+50*(q@rt)/(h*W/H),2),round(50-50*(q@up)/h,2)]
        json.dump(L,open(OUT+s.name+'.json','w')); w.Finalize()
ISO=(.62,1.0,1.05); CASE_TOP=13.4; LID=13.4
def tracker(s,dz=18.5,op=1.,d=(0,0)):
    import trimesh
    p=TMP+'tracker.stl'
    if not os.path.exists(ROOT+'reference/tracker3-model/tracker3.stl'): print('(no tracker model, drawn without it)',end=' '); return
    if not os.path.exists(p): trimesh.load(ROOT+'reference/tracker3-model/tracker3.stl').export(p)
    T=vtk.vtkTransform(); T.Translate(d[0],d[1],dz); s.poly(stl(p),'tracker',op,angle=38,T=T,lw=1.6,spec=.25)
def inner(s,*parts,**k):
    s.part('case')
    for p in parts: s.part(p)
FL=lambda z:(lambda x,y:(x,y,z))
S={}
def scene(f): S[f.__name__[1:]]=f; return f

@scene
def _cover():
    s=Scene('cover',(.75,1.0,.62),size=(1600,1300),bg='#efe9dd'); s.part('case','#3a3f49'); s.part('lid','#454b56')
    for p in ('ls0','ls1','ls2','board','switch','screw','cminus','cplus'): s.part(p)
    tracker(s,dz=40); s.arrow((0,34,42),(0,34,24),2.0); s.save()
@scene
def _parts_print():
    s=Scene('parts_print',(.5,1.0,1.1),size=(1500,620)); s.part('lid',d=(-82,0,-13.4)); s.part('case'); s.part('jig',d=(6,-6,0))
    s.label('lid',(-82,28,0)); s.label('case',(0,28.2,0)); s.label('jig',(56,0,0)); s.save()
@scene
def _s1():
    s=Scene('s1',(.35,1.0,1.0)); s.part('jig',d=(-50,0,0))
    for y,z in ((11,.7),(16,.7)): s.cyl((-10,y,z),(10,y,z),1.4,'cplus')
    s.arrow((-10,22,.7),(9.8,22,.7),.9); s.arrow((10,22,.7),(-9.8,22,.7),.9); s.label('len',(0,22,.7)); s.label('jig',(0,0,9)); s.save(.95)
@scene
def _s2():
    yh=6-(3.6-.7); s=Scene('s2',(1.25,.8,.75)); s.part('jig',d=(-50,0,0))
    z=9-.5+.7
    s.tube([(-5,yh,3.2),(-5,yh,z),(-5,6.75,z),(-5,6.75,-2.3)],1.4,'cplus',smooth=False)
    s.tube([(5,yh,3.2),(5,yh,z),(5,16,z)],1.4,'cplus',smooth=False); A=np.radians(np.linspace(82,18,40)); P=[(9.2,6.75+8.5*np.sin(t),z-8.5*np.cos(t)) for t in A]; s.tube(P,.9,'amber'); s.arrow(P[-2],np.array(P[-1])+(np.array(P[-1])-P[-2])*9,.9)
    s.label('hole',(5,yh,9.2)); s.label('edge',(-5,6.8,4)); s.save(.92)
STR={'cminus':-5.25,'cplus':-1.75}
def staple(s,x,dz=0,down=8.5,fold=False,short=3.2):
    t=LID+2.6+2.6-.7+dz; s.tube([(x,-15.4,t-down-.0),(x,-15.4,t),(x,-19,t),(x,-19,t-short-3.6)],1.4,'cplus',smooth=False)
@scene
def _s3():
    s=Scene('s3',(.6,1.0,1.0)); s.part('lid'); 
    for x in STR.values(): staple(s,x,dz=17,down=10.5)
    s.arrow((-10.5,-17.2,38),(-10.5,-17.2,21),1.4); s.label('long',(-1.75,-15.4,26)); s.label('mid',(0,0,16)); s.label('minus',(-9.15,-12,16)); s.label('plus',(2.15,-12,16)); s.save()
@scene
def _s4a():
    s=Scene('s4a',(-.45,.9,-1.05),up=(0,0,-1)); s.part('lid'); b=LID
    for x,c,sx in ((-5.25,'black',-1),(-1.75,'red',1)):
        s.cyl((x,-15.4,b+2),(x,-15.4,b-8.3),1.4,'cplus'); s.cyl((x,-19,b+2),(x,-19,b-3),1.4,'cplus'); s.ball((x+sx*.9,-15.4,b-7.4),2.5,'steel')
        s.tube([(x+sx*1.3,-15.4,b-7.4),(x+sx*8,-14,b-8.5),(x+sx*20,-4,b-6),(x+sx*28,10,b-9)],1.5,c); s.label(c,(x+sx*20,-4,b-6))
    s.label('joint',(-1.75+.9,-15.4,b-7.4)); s.save(1.75,focus=(-3,-11,b-3))
@scene
def _s4b():
    s=Scene('s4b',(-.25,.55,-1.2),up=(0,0,-1)); s.part('lid'); s.part('cminus'); s.part('cplus'); b=LID
    for x,c,sx in ((-5.25,'black',-1),(-1.75,'red',1)):
        s.tube([(x+sx*.3,-9.5,b+.6),(x+sx*2,-7.6,b+.7),(sx*9,-7.4,b+.7),(sx*13,-7.4,b+.4),(sx*20,-3,b-2),(sx*27,8,b-3)],1.4,c)
    s.box((-20,-28,b-.12),(20,-9,b-.02),'tape',.5); s.box((-20,-22.9,b-.26),(20,-3.9,b-.14),'tape',.5)
    s.label('tape',(-15,-24,b)); s.label('hole',(0,0,b)); s.save(1.5,focus=(-1,-11,b))
def dress(s,dz=0):
    x,y,z=-21.1,28.1,8.1+dz
    s.box((x-2.87,y-7.4,z+1.19),(x+2.87,y+.03,z+4.42),'steel',edges=False)
    for k in (-2.87,2.87): s.cyl((x+k,y-7.4,z+2.8),(x+k,y+.03,z+2.8),3.24,'steel',edges=False)
    for k in (-16.3,-17.7,-19.1,-20.5): s.box((x-9.5,26.9+k-.4,z+1.2),(x-7.9,26.9+k+.4,z+1.95),'#39ff6a',edges=False)
    f=26.8; s.box((x+.97,f-21.53,z+1.2),(x+8.03,f-14.47,z+4.03),'#4b515b'); s.box((x-6.03,f-18.03,z+1.2),(x-.97,f-13.97,z+4.03),'#2b2f36')
def plug(s,o,sock=False,ax=1):
    x,y,z=o
    s.box((x-3.9,y-3,z-2.3),(x+3.9,y+3.2,z+2.3),'white')
    if sock: s.box((x-4.6,y+3.8,z-2.9),(x+4.6,y+11,z+2.9),'white')
@scene
def _s5():
    s=Scene('s5',(.35,-.75,1.15)); s.part('cell',d=(0,22.6,-2.6)); 
    # cell x -31..19 ,leads at its right end
    for y,c in ((3,'red'),(5.2,'black')): 
        s.tube([(18,y-4,8.5),(26,y-4,9),(33,y-6.5,5),(40,y-8,3)],1.5,c)
    T=None; s.box((39,-7.6,.6),(46,.2,5.2),'white'); s.box((46.8,-8.2,0),(54,.8,5.8),'white')
    s.tube([(54,-5,3),(62,-6,3),(72,-14,2),(84,-16,1.2)],1.5,'red'); s.tube([(54,-2.8,3),(62,-2,3),(72,6,2),(84,8,1.2)],1.5,'black')
    for y in (-16,8): s.cyl((84,y,1.2),(88,y+(-.4 if y<0 else .4),1.2),.9,'cplus',edges=False)
    s.label('cell',(-6,0,10)); s.label('plug',(42,-3.7,5.2)); s.label('sock',(50,-3.7,5.8)); s.label('red',(88,-16,1.2)); s.label('blk',(88,8,1.2)); s.save()
@scene
def _s6():
    s=Scene('s6',(0.02,-.35,1.2),size=(1200,840)); s.part('board'); bx,fy,z=-21.1,26.9,9.3
    for dx,c in ((-2.5,'x'),(2.5,'x')): pass
    s.tube([(bx-2.5,fy-23.7,z+.5),(bx-3,fy-30,z+3),(bx-4,fy-40,z)],1.5,'red'); s.tube([(bx+2.5,fy-23.7,z+.5),(bx+3,fy-30,z+3),(bx+2,fy-40,z)],1.5,'black')
    s.ball((bx-2.5,fy-23.7,z+.3),2.6,'steel'); s.ball((bx+2.5,fy-23.7,z+.3),2.6,'steel')
    for dy in (-4,-10):
        r=vtk.vtkDiskSource(); r.SetInnerRadius(.75); r.SetOuterRadius(1.6); r.SetCircumferentialResolution(40); r.Update(); T=vtk.vtkTransform(); T.Translate(bx+9,fy+dy,z+.06); s.poly(r.GetOutput(),'foam',edges=False,T=T)
    s.label('o1',(bx+9,fy-4,z)); s.label('o2',(bx+9,fy-10,z)); s.label('usb',(bx,fy+1,z+3)); s.label('bp',(bx-2.5,fy-23.7,z)); s.label('bm',(bx+2.5,fy-23.7,z)); s.save()
@scene
def _s8():
    s=Scene('s8',(.45,1.0,.95)); s.part('lid'); s.part('cminus'); s.part('cplus'); t=LID+5.2
    for x,c,dx in ((-5.25,'black',-1),(-1.75,'red',1)):
        a=np.array((x,-17.2,t)); u=np.array((dx*.75,-.35,.75)); u/=np.linalg.norm(u); c0=a+u*7; s.cyl(a,c0,.9,'steel',edges=False); s.cyl(c0,c0+u*20,4.2,c)
    s.label('minus',(-9.15,-12,16)); s.label('plus',(2.15,-12,16)); s.label('tip',(-3.5,-17.2,t)); s.save()
def cased(name,done,new,dz,view=ISO,**k):
    s=Scene(name,view,**k); s.part('case')
    for p in done: s.part(p)
    for p in new: s.part(p,d=(0,0,dz))
    return s
@scene
def _s9():
    s=cased('s9',[],['nut'],19); s.arrow((9.5,0,31),(9.5,0,17),1.4); s.label('nut',(0,0,26)); s.label('pocket',(0,0,13.4)); s.save()
@scene
def _s10():
    s=cased('s10',['nut'],['board'],17); s.box((-29.6,4.5,7.1),(-12.6,21.5,8.1),'foam'); s.arrow((-8,10,31),(-8,10,17),1.4); s.label('foam',(-16,18,8.1)); s.label('usb',(-21.1,28.1,27)); s.label('slot',(-21.1,28.2,10)); s.save()
@scene
def _s11():
    s=cased('s11',['nut','board'],['switch'],15); s.arrow((26.5,24,29),(26.5,24,17.5),1.4); s.label('sw',(18.85,24.5,27)); s.label('lever',(19.8,30,26)); s.save()
@scene
def _s12():
    s=cased('s12',['nut','board','switch'],['cell'],20,view=(.75,.95,1.15)); 
    for y in (-14,-31): s.box((-31,y-4.5,1.62),(18,y+4.5,2.6),'foam')
    for i,c in enumerate(('red','black')): s.tube([(17.6,-14-i*2.6,31),(23,-14-i*2.6,31),(26,-10-i*2.6,29),(27,-2-i*2,28)],1.4,c)
    s.arrow((-37.5,-22.6,38),(-37.5,-22.6,21),1.6); s.label('foam',(-20,-14,2.6)); s.label('leads',(26,-11,29)); s.label('cell',(-6,-22,32.6)); s.save()
@scene
def _s13():
    s=cased('s13',['nut','board','switch','cell'],['screw'],17,view=(.75,.95,1.15)); leads(s); s.arrow((9.5,0,38),(9.5,0,23),1.4); s.label('thread',(0,0,35)); s.save()
def leads(s):
    s.tube([(17.6,-12,8),(24,-11,8),(27,-6,8),(26,0,7)],1.4,'red'); s.tube([(17.6,-15,8),(25,-14,8),(29,-6,8),(28,0,7)],1.4,'black'); s.box((22.5,1,1.7),(31,14,7.3),'white')
def cables(s):
    s.tube([(-13,-7.4,13.2),(-13.5,-4.6,12.2),(-13.2,2.5,11.9),(-11.3,12,12.2),(-12.1,22.9,10)],1.4,'black')
    s.tube([(-12.1,16.9,9.8),(-9.5,14,12.4),(-5,9.5,12.2),(4,9,12.2),(14,14,11.6),(16.31,21.5,11.3)],1.4,'red'); s.tube([(13,-7.4,13.2),(14.5,-4.5,12),(18,5,11),(18.85,21.5,11.3)],1.4,'red')
@scene
def _s14():
    s=Scene('s14',(1.0,.55,.72)); s.part('case')
    for p in ('nut','board','switch','cell','screw'): s.part(p)
    k=dict(rot=((0,-38.4,13.6),(1,0,0),32)); 
    for p in ('lid','cminus','cplus'): s.part(p,**k)
    leads(s); s.tube([(13,-12.3,29.6),(16,-8,24),(20,6,15),(18.85,21.5,11.3)],1.4,'red'); s.tube([(-13,-12.3,29.6),(-11,-6,22),(-9,10,15),(-12.1,22.9,10)],1.4,'black'); s.tube([(-12.1,16.9,9.8),(-9.5,14,12.4),(-5,9.5,12.2),(4,9,12.2),(14,14,11.6),(16.31,21.5,11.3)],1.4,'red')
    A=np.radians(np.linspace(27,8,30)); P=[(36,-38.4+72*np.cos(t),13.6+72*np.sin(t)) for t in A]; s.tube(P,1.6,'amber'); s.arrow(P[-3],np.array(P[-1])+(np.array(P[-1])-P[-3])*1.3,1.6)
    s.label('hook',(22,-39.4,14.6)); s.label('screw',(0,0,21)); s.label('plug',(31,8,5)); s.save()
@scene
def _s15():
    s=Scene('s15',ISO); s.part('case')
    for p in ('lid','board','switch','screw','cminus','cplus'): s.part(p)
    for p in ('ls0','ls1','ls2'): s.part(p,d=(0,0,13))
    for x,y in ((10.6,3.5),(29,23.1),(-5.4,23.1)): s.arrow((x+5,y,30),(x+5,y,18.5),1.1)
    s.label('a',(10.6,3.5,29)); s.label('usb',(-21.1,28.2,11)); s.label('sw',(19.8,30,11)); s.save()
@scene
def _s16():
    s=Scene('s16',ISO); 
    for p in ('case','lid','board','switch','screw','cminus','cplus','ls0','ls1','ls2'): s.part(p)
    t=LID+5.2
    for x,c,dx in ((-5.25,'black',-1),(-1.75,'red',1)):
        a=np.array((x,-17.2,t)); u=np.array((dx*.75,-.35,.75)); u/=np.linalg.norm(u); c0=a+u*7; s.cyl(a,c0,.9,'steel',edges=False); s.cyl(c0,c0+u*20,4.2,c)
    s.label('minus',(-9.15,-12,16)); s.label('plus',(2.15,-12,16)); s.label('sw',(19.8,30,11)); s.save()
def key(s,z0,z1,arm=26):
    s.cyl((0,0,z0),(0,0,z1),4.4,'steel',n=6); s.cyl((0,0,z1+2),(arm*.86,arm*.5,z1+2),4.4,'steel',n=6)
@scene
def _s17():
    s=Scene('s17',(.8,1.0,-.42),up=(0,0,1)); 
    for p in ('case','lid','board','switch','screw','cminus','cplus','ls0','ls1','ls2'): s.part(p)
    tracker(s); key(s,0,-26); s.arc((0,0),11,-15,200,-60,1.5)
    s.label('key',(20,11,-24)); s.label('nut',(0,0,0)); s.label('gap',(0,28,16.2)); s.save()
@scene
def _s18():
    s=Scene('s18',(-.8,1.0,.42)); 
    for p in ('case','lid','board','switch','screw','cminus','cplus','ls0','ls1','ls2'): s.part(p)
    tracker(s); s.box((-26.5,37,7.5),(-15.7,58,14.5),'white'); s.box((-25.3,31,9.6),(-16.9,37,12.2),'steel'); s.tube([(-21.1,58,11),(-21.1,68,11),(-16,78,6),(-6,86,2)],3.6,'white'); s.label('usb',(-21,47,14)); s.label('led',(-33.8,8.4,11.5)); s.save()
@scene
def _under():
    s=Scene('under',(.35,.6,-1.2),up=(0,0,-1)); s.part('case'); s.part('nut'); s.part('screw'); s.label('nut',(0,0,0)); s.label('pin',(0,14,0)); s.save()
@scene
def _inside():
    s=Scene('inside',(0,0,1),up=(0,1,0),size=(1200,1200)); s.part('case')
    for p in ('nut','board','switch','cell','screw'): s.part(p)
    cables(s); s.tube([(17.6,-12,8),(24,-11,8),(27,-6,8),(26,0,7)],1.4,'red'); s.tube([(17.6,-15,8),(25,-14,8),(29,-6,8),(28,0,7)],1.4,'black'); s.box((22.5,1,1.7),(31,14,7.3),'white')
    for k,p in dict(cell=(-6,-22,12),board=(-21,12,10),sw=(18.85,25,13),nut=(0,0,12),lm=(-12.9,-3,13),lp=(15.5,-3,13),plug=(27,8,7),hook=(0,-38.5,16),led=(-32.5,8.4,11)).items(): s.label(k,p)
    s.save()
if __name__=='__main__':
    for n in (sys.argv[1:] or list(S)): S[n](); print(n,end=' ')
