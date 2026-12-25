# Draws the README pictures: the banner, the wiring plan, guide pages and the animation. Needs Windows with Edge.
from pathlib import Path; ROOT=Path(__file__).resolve().parents[1].as_posix()+'/'
import sys, os, re, subprocess, tempfile, numpy as np, vtk; sys.path.insert(0,ROOT+'tools')
from vtk.util.numpy_support import vtk_to_numpy
from PIL import Image
import render as g
O=ROOT+'docs/images/'; BG='#efe9dd'; os.makedirs(O,exist_ok=True)
UP=dict(case=0,nut=16,board=20,switch=20,cell=22,screw=34,lid=52,cminus=66,cplus=66,ls0=66,ls1=66,ls2=66)
def draw(t):
    s=g.Scene('x',(.62,1.0,.72),size=(900,900),bg=BG); g.C.update(case='#5a6270',lid='#6b7482')
    for n,z in UP.items(): s.part(n,d=(0,0,z*t))
    g.tracker(s,dz=18.5+82*t); return s
def shot(s,fit=None):
    W,H=s.size; w=vtk.vtkRenderWindow(); w.SetOffScreenRendering(1); w.SetMultiSamples(0); w.SetSize(2*W,2*H); w.AddRenderer(s.r)
    f=-s.view/np.linalg.norm(s.view); rt=np.cross(f,(0,0,1)); rt/=np.linalg.norm(rt); up=np.cross(rt,f)
    if fit is None:
        q=[]; ac=s.r.GetActors(); ac.InitTraversal()
        for _ in range(ac.GetNumberOfItems()):
            pd=ac.GetNextActor().GetMapper().GetInput()
            if pd.GetNumberOfPoints(): P=vtk_to_numpy(pd.GetPoints().GetData()); q.append(np.stack([P@rt,P@up],1))
        q=np.concatenate(q); lo,hi=q.min(0),q.max(0); fit=((lo+hi)/2,max((hi-lo)/2*(H/W,1))*1.05)
    c,h=fit; fp=rt*c[0]+up*c[1]; cam=s.r.GetActiveCamera(); cam.ParallelProjectionOn(); cam.SetFocalPoint(*fp); cam.SetPosition(*(fp-f*400)); cam.SetViewUp(*up); cam.SetParallelScale(h); cam.SetClippingRange(1,1000); s.r.RemoveAllLights()
    for p,i in (((-.5,.9,1.2),.78),((.9,.2,.7),.34),((0,-.8,.6),.16)):
        l=vtk.vtkLight(); l.SetLightTypeToCameraLight(); l.SetPosition(*p); l.SetFocalPoint(0,0,0); l.SetIntensity(i); s.r.AddLight(l)
    w.Render(); a=vtk.vtkWindowToImageFilter(); a.SetInput(w); a.ReadFrontBufferOff(); a.SetInputBufferTypeToRGB(); a.Update(); d=a.GetOutput(); x,y,_=d.GetDimensions(); im=Image.fromarray(vtk_to_numpy(d.GetPointData().GetScalars()).reshape(y,x,3)[::-1]); w.Finalize(); return im.resize((W,H),Image.LANCZOS),fit
top,fit=shot(draw(1)); top.save(O+'exploded.png',optimize=True)
N=22; F=[shot(draw((lambda u:u*u*(3-2*u))(i/(N-1))),fit)[0].resize((640,640),Image.LANCZOS) for i in range(N)]
pal=F[-1].quantize(128,dither=Image.Dither.NONE); F=[f.quantize(palette=pal,dither=Image.Dither.NONE) for f in F]; seq=F+F[-2:0:-1]; dur=[1100]+[50]*(N-2)+[1700]+[50]*(N-2)
seq[0].save(O+'assembly.gif',save_all=True,append_images=seq[1:],duration=dur,loop=0,optimize=True,disposal=1)
E='C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe'
banner=ROOT+'build/banner.html'; open(banner,'w',encoding='utf8').write(f'''<meta charset=utf-8><style>*{{margin:0;box-sizing:border-box}}body{{width:1600px;height:720px;background:{BG};font-family:"Segoe UI",sans-serif;color:#1b1f26;position:relative;overflow:hidden}}h1{{font:600 78px/1.06 Bahnschrift;position:absolute;left:90px;top:128px}}p{{position:absolute;left:92px;top:338px;font-size:29px;line-height:1.42;width:660px}}i{{position:absolute;left:92px;top:92px;width:92px;height:9px;background:#f08a00}}div{{position:absolute;left:92px;top:520px;display:flex;gap:44px;border-top:3px solid #f08a00;padding-top:20px}}b{{font:600 30px Bahnschrift;display:block;white-space:nowrap}}span{{font-size:21px;color:#4a4a45;white-space:nowrap}}img{{position:absolute;right:-105px;top:8px;height:704px;z-index:-1}}</style><i></i><h1>Battery puck for the<br>VIVE Tracker 3.0</h1><p>A small square power pack that screws on under the tracker and feeds it through its own contacts.</p><div><section><b>67.7 × 67.7 × 16 mm</b><span>tracker centered on top</span></section><section><b>1500 mAh</b><span>USB-C and a switch</span></section><section><b>About €24</b><span>parts for one</span></section></div><img src="img/cover.png">''')
def edge(*x): return subprocess.Popen([E,'--headless=new','--disable-gpu','--no-first-run','--allow-file-access-from-files','--hide-scrollbars','--user-data-dir='+tempfile.mkdtemp(),*x],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
edge('--window-size=1600,720','--screenshot='+O+'banner.png','file:///'+banner).wait(60)
h=open(ROOT+'build/guide.html',encoding='utf8').read(); m=re.search(r'<svg class="pic frame wire".*?</svg>',h,re.S).group(0)
m=m.replace('<svg class="pic frame wire" viewBox="0 0 1100 860">','<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 860"><style>text{font-family:"Segoe UI",Helvetica,Arial,sans-serif;font-weight:600}</style><rect width="1100" height="860" rx="20" fill="#fff"/>'); open(O+'wiring.svg','w',encoding='utf8',newline='\n').write(m)
import pymupdf
d=pymupdf.open(ROOT+'docs/Build-Guide.pdf')
for i in (4,5,8,9): d[i].get_pixmap(dpi=96).save(O+f'guide-page-{i+1}.png')
