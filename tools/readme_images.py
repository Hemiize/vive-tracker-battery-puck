# Draws the README pictures into docs/images. Usage: readme_images.py [hero|inside light|dark] [vector] [steps]. Needs Windows with Edge.
from readme_scene import *
import re, os, subprocess, tempfile, math
from PIL import ImageFont
O=ROOT+'docs/images/'; os.makedirs(O,exist_ok=True)
E='C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe'
ease=lambda u:u*u*(3-2*u)
def plate(name,W,H,css,body):
    """text on a see-through background, drawn by the browser"""
    h=ROOT+f'build/{name}.html'; p=ROOT+f'build/{name}.png'
    open(h,'w',encoding='utf8').write(f'<!doctype html><meta charset=utf-8><style>*{{margin:0;box-sizing:border-box}}body{{width:{W}px;height:{H}px;font-family:"Segoe UI",sans-serif;overflow:hidden}}{css}</style>{body}')
    if os.path.exists(p): os.remove(p)
    subprocess.Popen([E,'--headless=new','--disable-gpu','--no-first-run','--hide-scrollbars','--default-background-color=00000000','--user-data-dir='+tempfile.mkdtemp(),f'--window-size={W},{H}','--screenshot='+p,'file:///'+h],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL).wait(60)
    im=Image.open(p).convert('RGBA'); assert im.size==(W,H),im.size; return im
def corners(W,H,r=36):
    m=Image.new('L',(W*2,H*2)); ImageDraw.Draw(m).rounded_rectangle((0,0,W*2-1,H*2-1),r*2,fill=255); return m.resize((W,H),Image.LANCZOS)
def webp(name,F,D,q=80):
    F[0].save(O+name,save_all=True,append_images=F[1:],duration=D,loop=0,quality=q,alpha_quality=90,method=4); print(name,len(F),'frames',os.path.getsize(O+name)//1024,'KB')
def hero(th):
    t=THEME[th]; S=Stage(th,(-1.0,.85,.5),(840,680)); lo,hi=S.fit(); S.move('tracker',50); a,b=S.fit(); S.camera(np.minimum(lo,a),np.maximum(hi,b),1.07)
    seq=[]                                       # charging, then the tracker lifts off and docks again
    S.move('tracker',18.5); st={}
    for n in range(4):
        for on in (1,0,1,0): 
            k=tuple([1]*n+[on]+[0]*(3-n)); st.setdefault(k,None); seq.append((k,333))
    for k in list(st)+[(1,1,1,1)]: st[k]=S.shot(k)
    F=[st[k] for k,_ in seq]+[st[1,1,1,1]]; D=[d for _,d in seq]+[1500]
    N=13; lift=[]
    for i in range(1,N): S.move('tracker',18.5+31.5*ease(i/(N-1))); lift.append(S.shot((1,1,1,1)))
    F+=lift+lift[-2::-1]; D+=[45]*(N-2)+[1100]+[45]*(N-2)
    css=f'''h1{{font:600 74px/1.05 Bahnschrift;color:{t['ink']};letter-spacing:-.5px}}p{{font-size:29px;line-height:1.42;color:{t['ink']}}}.bar{{width:92px;height:9px;background:{t['line']}}}.f{{display:flex;gap:44px;border-top:3px solid {t['line']};padding-top:20px}}.f b{{display:block;font:600 31px Bahnschrift;color:{t['ink']};white-space:nowrap}}.f span{{font-size:20px;color:{t['soft']}}}.st{{font:600 21px "Segoe UI";color:{t['hot']}}}'''
    facts='<div class="f"><div><b>67.7 mm square</b><span>16 mm flat</span></div><div><b>1500 mAh</b><span>charges by USB-C</span></div><div><b>About €24</b><span>parts for one</span></div></div>'
    head='<h1>Battery puck<br>for the VIVE<br>Tracker 3.0</h1>'; lead='<p>Print it, wire it, screw your tracker on.<br>It gets its power through its own contacts.</p>'; state='<div class="st">Designed and checked on the computer. Not built yet.</div>'
    for name,W,H,xy,body in ((f'hero-{th}',1600,680,(742,0),f'<div style="position:absolute;left:84px;top:66px;width:760px"><div class="bar"></div><div style="height:30px"></div>{head}<div style="height:26px"></div>{lead}</div><div style="position:absolute;left:84px;top:478px;width:640px">{facts}<div style="height:22px"></div>{state}</div>'),
                             (f'hero-{th}-phone',900,1290,(30,590),f'<div style="position:absolute;left:60px;top:60px;width:800px"><div class="bar"></div><div style="height:28px"></div><div style="zoom:1.18">{head}</div><div style="height:26px"></div><div style="zoom:1.2">{lead}</div><div style="height:26px"></div><div style="zoom:1.2;width:650px">{facts}</div></div>')):
        pl=plate(name,W,H,css,body); m=corners(W,H); G=[]
        for f in F: im=Image.new('RGBA',(W,H),t['bg']); im.paste(f,xy); im.alpha_composite(pl); im.putalpha(m); G.append(im)
        webp(name+'.webp',G,D); G[16].quantize(200,method=2).save(O+name+'.png',optimize=True)
def inside(th):
    t=THEME[th]; W,H=1200,780; UP=dict(case=0,nut=15,board=20,switch=20,cell=21,screw=33,lid=50,cminus=64,cplus=64,ls0=64,ls1=64,ls2=64)
    S=Stage(th,(.62,1.0,.72),(W,H),tracker=False); lo,hi=S.fit(); [S.move(n,z) for n,z in UP.items()]; a,b=S.fit(); lo,hi=np.minimum(lo,a),np.maximum(hi,b); lo[0]-=50; hi[0]+=62; S.camera(lo,hi,1.05)
    font=ImageFont.truetype('C:/Windows/Fonts/seguisb.ttf',38); small=ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf',28)
    LAB=[('Lid','feeds the tracker',(30,-33,66),'l'),('LiPo cell','under the contacts',(18.5,-22,7+21),'l'),('Switch','held by the lid',(23,25,11+20),'l'),('Charger board','USB-C and four LEDs',(-29,20,9.5+20),'r'),('Steel nut','takes the strap',(5.5,2,5+15),'l'),('Case','no supports',(-33.8,18,5),'r'),('Three screws','M3 × 8',(-5.4,23.1,15+64),'r')]
    top=S.shot(); m=corners(W,H)
    def labels(im,o):
        L=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(L)
        for side in 'lr':
            it=sorted([(S.xy(p)[1],a,b,S.xy(p)) for a,b,p,s in LAB if s==side]); y=-999
            for Y,a,b,(px,py) in it:
                y=max(Y,y+104); w=max(font.getlength(a),small.getlength(b)); x=44 if side=='l' else W-44-w; e=x+w+14 if side=='l' else x-14
                c=t['ink']; d.line((e,y,px,py),fill=t['line'],width=3); d.ellipse((px-7,py-7,px+7,py+7),fill=t['line']); d.text((x,y-44),a,font=font,fill=c); d.text((x,y+2),b,font=small,fill=t['soft'])
        L.putalpha(L.getchannel('A').point(lambda v:int(v*o))); im=im.convert('RGBA'); im.alpha_composite(L); return im
    N=20; F=[]
    for i in range(N): u=ease(i/(N-1)); [S.move(n,z*u+30*(1-u)) for n,z in UP.items()]; F.append(S.shot())
    X=[labels(F[-1],o) for o in (.35,.7,1)]; F=[f.convert('RGBA') for f in F]; seq=F+X+X[-2::-1]+F[-1:0:-1]; D=[1300]+[50]*(N-1)+[60,60,4200]+[60,60]+[50]*(N-1)
    k=N+2; still=seq[k]; seq=seq[k:]+seq[:k]; D=D[k:]+D[:k]                 # start open, with the names showing
    for f in seq: f.putalpha(m)
    webp(f'inside-{th}.webp',seq,D); still.save(O+f'inside-{th}.png',optimize=True)
FONT='font-family="Segoe UI,-apple-system,BlinkMacSystemFont,Helvetica,Arial,sans-serif"'
def svg(name,W,H,t,body,css=''):
    s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" {FONT}><style>{css}@media (prefers-reduced-motion:reduce){{*{{animation-play-state:paused!important}}}}</style><rect width="{W}" height="{H}" rx="24" fill="{t["bg"]}"/>{body}</svg>'
    open(O+name,'w',encoding='utf8',newline='\n').write(s)
def T(x,y,s,z,f,w=600,a='start',k=''): return f'<text x="{x}" y="{y}" font-size="{z}" font-weight="{w}" text-anchor="{a}" fill="{f}" {k}>{s}</text>'
BL=' class="bl"'
def leds(th):
    t=THEME[th]; on='#35d873'; off='#3c434e' if th=='dark' else '#59606b'
    def panel(title,states,cid,W=520,H=300):
        n=len(states); s=T(40,58,title,30,t['ink'],700); css=''
        s+=f'<rect x="40" y="88" width="{W-80}" height="104" rx="16" fill="{"#0c0e11" if th=="dark" else "#14171b"}"/>'
        for i in range(4): s+=f'<rect x="{78+i*98}" y="118" width="70" height="44" rx="8" fill="{off}"/>'
        for k,(lit,blink,cap,sub) in enumerate(states):
            a,b=100*k/n,100*(k+1)/n; key=f'{cid}{k}'
            css+=(f'@keyframes {key}{{0%,{a:.2f}%{{opacity:0}}{a+.01:.2f}%,{b-.01:.2f}%{{opacity:1}}{b:.2f}%,100%{{opacity:0}}}}' if k else f'@keyframes {key}{{0%,{b-.01:.2f}%{{opacity:1}}{b:.2f}%,100%{{opacity:0}}}}')+f'.{key}{{animation:{key} {n*3}s infinite;opacity:{1 if k==0 else 0}}}'
            s+=f'<g class="{key}">'+''.join(f'<g{BL if i==blink else ""}><rect x="{70+i*98}" y="110" width="86" height="60" rx="14" fill="{on}" opacity=".28"/><rect x="{78+i*98}" y="118" width="70" height="44" rx="8" fill="{on}"/><rect x="{88+i*98}" y="126" width="50" height="10" rx="5" fill="#d9ffe6"/></g>' for i in range(4) if i<lit or i==blink)+T(40,240,cap,32,t['ink'],700)+T(40,274,sub,23,t['soft'],400)+'</g>'
        return s,css
    c,c1=panel('Charging',[(0,0,'Below 25 %','first LED blinks'),(1,1,'25 to 50 %','second LED blinks'),(2,2,'50 to 75 %','third LED blinks'),(3,3,'Above 75 %','fourth LED blinks'),(4,9,'Full','all four stay lit')],'c')
    d,c2=panel('Running',[(4,9,'Above 75 %','four LEDs'),(3,9,'50 to 75 %','three LEDs'),(2,9,'25 to 50 %','two LEDs'),(1,9,'3 to 25 %','one LED'),(0,0,'Nearly empty','one LED blinks')],'d')
    css='@keyframes bl{0%,50%{opacity:1}50.01%,100%{opacity:0}}.bl{animation:bl .667s infinite}'+c1+c2
    svg(f'leds-{th}.svg',1040,310,t,c+f'<path d="M520 40V270" stroke="{t["chip"]}" stroke-width="3"/><g transform="translate(520 0)">{d}</g>',css)
    svg(f'leds-{th}-phone.svg',520,610,t,c+f'<path d="M40 304H480" stroke="{t["chip"]}" stroke-width="3"/><g transform="translate(0 306)">{d}</g>',css)
def sizes(th):
    t=THEME[th]; V=[(64.5,34,52,'2000 mAh','103450',21,-4.4-26),(67.7,30,50,'1500 mAh','103048',None,None),(71.7,32,50,'1600 mAh','953248',None,None),(75.7,34,52,'2000 mAh','103450',None,None)]
    case='#5b6473' if th=='dark' else '#454c58'; cell='#e9e4d8' if th=='dark' else '#f7f3ea'; k=3.0
    def one(v,x,base):
        w,cw,cl,mah,cid,fr,cx=v; half=w/2; front=half-5.65 if fr is None else fr; left=(1.85-half) if cx is None else cx; X=lambda a:x+(a+half)*k; Y=lambda a:base-w*k+(front-a)*k
        s=f'<rect x="{x}" y="{base-w*k:.1f}" width="{w*k:.1f}" height="{w*k:.1f}" rx="9" fill="{case}"/>'
        s+=f'<rect x="{X(left+.2):.1f}" y="{Y(-7.6):.1f}" width="{cl*k}" height="{cw*k}" rx="6" fill="{cell}"/>'+T(X(left+.2+cl/2),Y(-7.6-cw/2)+2,mah,24,'#1b1f26',700,'middle')+T(X(left+.2+cl/2),Y(-7.6-cw/2)+27,cid,18,'#4b5563',400,'middle')
        bx=(12.75-half) if fr is None else -19.5; s+=f'<rect x="{X(bx-10.25):.1f}" y="{Y(front-1.3):.1f}" width="{20.5*k}" height="{25.5*k}" rx="4" fill="#2f8f5b"/><rect x="{X(bx-4.5):.1f}" y="{Y(front):.1f}" width="{9*k}" height="{7.4*k:.1f}" rx="4" fill="#c9cdd3"/>'+''.join(f'<rect x="{X(bx-9.5):.1f}" y="{Y(front-1.3-16-i*1.4):.1f}" width="5" height="3" fill="#7dffa6"/>' for i in range(4))
        s+=f'<circle cx="{X(0):.1f}" cy="{Y(0):.1f}" r="{5.5*k}" fill="#aab2bd"/><circle cx="{X(0):.1f}" cy="{Y(0):.1f}" r="{3.1*k}" fill="#777f8b"/>'
        c=(X(0),Y(-5.65)); s+=f'<path d="M{c[0]-13:.1f} {c[1]:.1f}h26M{c[0]:.1f} {c[1]-13:.1f}v26" stroke="{t["line"]}" stroke-width="5" stroke-linecap="round"/>'
        return s+T(x+w*k/2,base+42,f'{w} mm',30,t['ink'],700,'middle')+T(x+w*k/2,base+70,'tracker centered' if fr is None else 'tracker 5.6 mm off',20,t['soft'],400,'middle')
    leg=lambda x,y:f'<path d="M{x} {y-7}h22M{x+11} {y-18}v22" stroke="{t["line"]}" stroke-width="5" stroke-linecap="round"/>'+T(x+36,y,'middle of the tracker',21,t['soft'],400)
    gap=38; x=(1040-sum(v[0] for v in V)*k-gap*3)/2; b=''
    for v in V: b+=one(v,x,290); x+=v[0]*k+gap
    svg(f'sizes-{th}.svg',1040,410,t,b+leg(395,394))
    b=''
    for i,v in enumerate(V): b+=one(v,(26 if i%2==0 else 274)+(227-v[0]*k)/2,255+(i//2)*335)
    svg(f'sizes-{th}-phone.svg',526,725,t,b+leg(138,700))
def wiring(th):
    t=THEME[th]; m=re.search(r'<svg class="pic frame wire".*?</svg>',open(ROOT+'build/guide.html',encoding='utf8').read(),re.S).group(0); m=m[m.index('>')+1:-6]; R,K='#d6303a','#23262c'; out=''; halo=t['bg']
    def wire(x):
        d,c=x.group(1),x.group(2); red=c==R
        return (f'<path d="{d}" fill="none" stroke="{halo}" stroke-width="17"/>' + (f'<path d="{d}" fill="none" stroke="#8d95a3" stroke-width="13" stroke-linejoin="round" stroke-linecap="round"/>' if th=='dark' and not red else '')
          +f'<path d="{d}" fill="none" stroke="{c}" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"/><path class="{"p" if red else "n"}" d="{d}" fill="none" stroke="#fff" stroke-opacity=".9" stroke-width="3.4" stroke-linecap="round" stroke-dasharray="1 23"/>')
    m,n=re.subn(r'<path d="([^"]+)" fill="none" stroke="#fff" stroke-width="15"/><path d="[^"]+" fill="none" stroke="([^"]+)"[^>]*/>',wire,m); assert n==9,n
    if th=='dark':                               # text that stands on the card, not on a part
        for s in ('Plug and socket','USB-C','unused','red lid cable','black lid cable','6 cm'): m,k=re.subn(r'fill="#1b1f26"( class="pl">'+s+')',r'fill="%s"\1'%t['ink'],m); assert k,s
    m=m.replace(' class="pl"',' font-weight="600"')
    svg(f'wiring-{th}.svg',1100,860,t,m,'@keyframes f{to{stroke-dashoffset:-24}}@keyframes b{to{stroke-dashoffset:24}}.p{animation:f .9s linear infinite}.n{animation:b .9s linear infinite}')
IC=dict(zip='<path d="M12 3v11m0 0-4.5-4.5M12 14l4.5-4.5M4 20h16"/>',guide='<path d="M12 6c-2-1.6-5-2-8-2v14c3 0 6 .4 8 2 2-1.6 5-2 8-2V4c-3 0-6 .4-8 2zm0 0v14"/>',view='<path d="M12 3 4 7.5v9L12 21l8-4.500v-9zM4 7.500 12 12l8-4.500M12 12v9"/>',parts='<path d="M3 4h3l2 11h10l2-8H7M9 19.500h.01M17 19.500h.01"/>')
def nav(th):
    t=THEME[th]
    for n,s in (('zip','Download ZIP'),('guide','Build guide'),('view','Turn it in 3D'),('parts','Parts list')):
        main=n=='zip'; f=t['line'] if main else t['bg']; c='#1b1f26' if main else t['ink']
        open(O+f'nav-{n}-{th}.svg','w',encoding='utf8',newline='\n').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 210 52" width="210" height="52" {FONT}><rect width="210" height="52" rx="14" fill="{f}"/><g transform="translate(20 14)" fill="none" stroke="{c}" stroke-width="2.200" stroke-linecap="round" stroke-linejoin="round">{IC[n]}</g>'+T(56,33,s,18.5,c)+'</svg>')
def steps():
    import pymupdf
    d=pymupdf.open(ROOT+'docs/Build-Guide.pdf'); n=0
    for p in d:
        box=sorted({tuple(round(v,1) for v in i['bbox']) for i in p.get_image_info()},key=lambda b:(round(b[1]/40),b[0])); tx=p.get_text('text')
        if not re.match(r'\s*[ABCD] · ',tx) : continue
        k=[b for b in box]
        for b in k:
            n+=1; z=p.get_pixmap(clip=pymupdf.Rect(*b),matrix=pymupdf.Matrix(640/(b[2]-b[0]),640/(b[2]-b[0]))); im=Image.frombytes('RGB',(z.width,z.height),z.samples)
            if n==4: q=ImageDraw.Draw(im); q.rectangle((0,0,104,98),fill='#f08a00'); q.text((52,50),'4',font=ImageFont.truetype('C:/Windows/Fonts/bahnschrift.ttf',52),fill='#1b1f26',anchor='mm')   # the guide's badge starts above this picture
            ImageDraw.Draw(im).rounded_rectangle((0,0,im.width-1,im.height-1),22,outline='#cfd4db',width=2); im.putalpha(corners(*im.size,r=22)); im.save(O+f'step-{n:02}.webp',quality=84,method=6); print(n,p.number+1,im.size,end=' | ')
def model():
    """the open puck as one STL, for GitHub's 3D viewer"""
    import trimesh
    UP=dict(case=0,nut=0,board=0,switch=0,cell=0,screw=0,cminus=34,cplus=34,lid=34)
    m=[]
    for n,z in UP.items(): p=trimesh.load(g.TMP+n+'.stl'); p.apply_translation([0,0,z]); m.append(p)
    m=trimesh.util.concatenate(m); m.export(ROOT+'docs/puck-3d.stl'); print('puck-3d.stl',len(m.faces),'faces',os.path.getsize(ROOT+'docs/puck-3d.stl')//1024,'KB',m.extents.round(1))
if __name__=='__main__':
    a=sys.argv[1:]
    if a[0] in ('hero','inside'): globals()[a[0]](a[1])
    if a[0]=='vector': [f(h) for f in (leds,sizes,wiring,nav) for h in THEME]
    if a[0]=='steps': steps()
    if a[0]=='model': model()
