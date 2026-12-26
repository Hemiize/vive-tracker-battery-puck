# Packs the guide and print files into Vive-Tracker-Puck-V3.zip, then unpacks it and checks every file.
from pathlib import Path; ROOT=Path(__file__).resolve().parents[1].as_posix()+'/'
import zipfile, hashlib, tempfile, os, re, trimesh, pymupdf
R=ROOT; Z=R+'Vive-Tracker-Puck-V3.zip'; T='Vive-Tracker-Puck-V3/'
F={'Build-Guide.pdf':'docs/Build-Guide.pdf','STL/case.stl':'print/case.stl','STL/lid.stl':'print/lid.stl','STL/wire-jig.stl':'print/wire-jig.stl','all-parts-one-plate.3mf':'print/all-parts-one-plate.3mf',
 '71.7mm-for-953248-cell/case.stl':'variants/centered-1600mAh-71.7mm/case.stl','71.7mm-for-953248-cell/lid.stl':'variants/centered-1600mAh-71.7mm/lid.stl','71.7mm-for-953248-cell/all-parts-one-plate.3mf':'variants/centered-1600mAh-71.7mm/all-parts-one-plate.3mf'}
with zipfile.ZipFile(Z,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
    for a,b in F.items(): z.write(R+b,T+a)
d=tempfile.mkdtemp(); z=zipfile.ZipFile(Z); assert z.testzip() is None; z.extractall(d); h=lambda p: hashlib.sha256(open(p,'rb').read()).hexdigest()
for a,b in F.items():
    p=f'{d}/{T}{a}'; same=h(p)==h(R+b); raw=open(p,'rb').read(); x=''
    if a.endswith('.stl'): m=trimesh.load(p); x+=f' watertight {m.is_watertight}, bodies {m.body_count}, {m.extents.round(2).tolist()} mm'
    if a.endswith('.3mf'):
        q=zipfile.ZipFile(p); X=q.read(next(n for n in q.namelist() if n.endswith('.model'))).decode(); O=[]
        for o in re.findall(r'<object .*?</object>',X,re.S):
            V=[tuple(map(float,v)) for v in re.findall(r'<vertex x="([^"]+)" y="([^"]+)" z="([^"]+)"',o)]
            if V: O.append([round(max(c)-min(c),1) for c in zip(*V)])
        x+=f" unit {X.split('unit=')[1][:12]}, placed {X.count('<item ')}, parts {O}"
    if a.endswith('.pdf'):
        g=pymupdf.open(p); t=' '.join(i.get_text() for i in g); L=sorted({l['uri'] for i in g for l in i.get_links() if 'uri' in l}); x+=f' pages {len(g)}, A4 {[round(v*.3528) for v in g[0].rect[2:]]}, links {len(L)}, bad letters {t.count(chr(0xfffd))}, meta {dict((k,v) for k,v in g.metadata.items() if v)}'; print('\n'.join(L))
    print('same' if same else 'DIFFERENT',a,x)
print(os.path.getsize(Z)//1024,'KB')
