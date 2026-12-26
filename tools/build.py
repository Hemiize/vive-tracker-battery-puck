# Lays out the PDF guide: guide.html -> docs/Build-Guide.pdf, plus page pictures for checking.
from pathlib import Path; ROOT=Path(__file__).resolve().parents[1].as_posix()+'/'
import json, os, subprocess, tempfile, html
from PIL import ImageFont
D=ROOT+'build/'; I=D+'img/'; PDF=ROOT+'docs/Build-Guide.pdf'
F=ImageFont.truetype('C:/Windows/Fonts/seguisb.ttf',40)
# step 7 uses the front half of the inside view
from PIL import Image
im=Image.open(I+'inside.png'); w,h=im.size; im.crop((0,0,1200,840)).save(I+'inside7.png'); L=json.load(open(I+'inside.json')); json.dump({k:[v[0],v[1]*h/840] for k,v in L.items()},open(I+'inside7.json','w'))
def pic(name,labels=(),W=1200,H=840,extra='',fs=40,cls=''):
    """labels: (anchor, text, dx, dy) with the pill's middle offset from the anchor in picture pixels"""
    A=json.load(open(I+name+'.json')); o=''
    for a,t,dx,dy in labels:
        x,y=A[a][0]*W/100,A[a][1]*H/100; w=F.getlength(t)*fs/40+36; h=fs*1.5; px,py=x+dx,y+dy
        px=min(max(px,w/2+6),W-w/2-6); py=min(max(py,h/2+6),H-h/2-6)
        o+=f'<line x1="{x:.0f}" y1="{y:.0f}" x2="{px:.0f}" y2="{py:.0f}" stroke="#1b1f26" stroke-width="4"/><circle cx="{x:.0f}" cy="{y:.0f}" r="8" fill="#1b1f26"/>'
        o+=f'<rect x="{px-w/2:.0f}" y="{py-h/2:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{h/2:.0f}" fill="#1b1f26"/><text x="{px:.0f}" y="{py+fs*.34:.0f}" font-size="{fs}" text-anchor="middle" fill="#fff" class="pl">{html.escape(t)}</text>'
    return f'<svg class="pic {cls}" viewBox="0 0 {W} {H}"><image href="img/{name}.png" width="{W}" height="{H}"/>{o}{extra}</svg>'
def meter(x,y,v,sub='V DC'):
    return f'<g transform="translate({x},{y})"><rect width="260" height="180" rx="22" fill="#f08a00"/><rect x="18" y="18" width="224" height="104" rx="10" fill="#e9efe4"/><text x="130" y="92" font-size="68" text-anchor="middle" class="seg">{v}</text><text x="130" y="160" font-size="32" text-anchor="middle" class="pl" fill="#1b1f26">{sub}</text></g>'
def ul(*x): return '<ul>'+''.join(f'<li>{i}</li>' for i in x)+'</ul>'
def step(n,t,p,body,note='',kind='warn',wide=False):
    nt=f'<div class="note {kind}">{note}</div>' if note else ''
    return f'<article class="step{" wide" if wide else ""}"><div class="fig">{p}<b class="num">{n}</b></div><div class="txt"><h3>{t}</h3>{body}{nt}</div></article>'
PG=[0]
def page(title,sub,body,cls=''):
    PG[0]+=1
    return f'<section class="page {cls}"><header><h2>{title}</h2><p>{sub}</p></header><main>{body}</main><footer><span>Vive Tracker battery puck V3</span><span>{PG[0]+1}</span></footer></section>'
def a(u,t): return f'<a href="{u}">{t}</a>'
box='<i class="cb"></i>'
SOLD='https://soldered.com/products/li-po-battery-1500mah-3-7v-103048-jst'; AME='https://amelectronics.pl/p/2531'; AND='https://www.androegg.de/shop/'; ZOL='https://zollschraubendirekt.de/'
cover=f'''<section class="page cover"><div class="hero"><p class="kick">Build guide</p><h1>Battery puck for the<br>VIVE Tracker 3.0</h1><p class="lead">Print it, wire it, close it with three screws. Your tracker sits centered on top and draws its power through the contacts underneath.</p></div>
<img class="heroimg" src="img/cover.png"><div class="facts"><div><b>67.7 × 67.7 × 16 mm</b><span>exact square</span></div><div><b>1500 mAh</b><span>LiPo cell 103048</span></div><div><b>USB-C</b><span>charging, with a power switch</span></div><div><b>About €24</b><span>in parts for one puck, plus some shipping</span></div></div>
<p class="state"><b>Status, 26 December 2026:</b> designed and checked on the computer, also against HTC's 3D model of the Tracker 3.0. Nobody has built one yet, so make one puck and test it before you make more.</p></section>'''
P=[]
P.append(page('Read this first','A LiPo cell can catch fire if it is shorted, crushed or wired the wrong way round. Every rule here prevents one of those.',f'''
<div class="two"><div class="card red"><h3>Never</h3>{ul('Solder while the cell is plugged in.','Cut the cell’s own plug off, or let its two wires touch.','Use a cell without a protection board, or one that is dented or puffy.','Bend, press or force the cell to make the lid close.','Swap the charger board for an IP5306, RBS18626 or J5019 board. The first two charge too fast. The J5019 is set to 9 V in the shop and can destroy the tracker.')}</div>
<div class="card green"><h3>Always</h3>{ul('Measure plus and minus before you connect anything. Cable colours can be wrong.','Switch the puck off before you close or open it.','Tape over the contacts under the lid. The cell lies right below them.','Charge it off your body, in a LiPo bag or on stone or metal, and stay near it.','Stop using it if it swells, gets crushed or gets wet. Take the cell to a battery collection point.')}</div></div>
<div class="card"><h3>If you have not built with LiPo cells before</h3><p>Ask someone who has to look over your first puck before you charge it. The design went through checks on the computer, but checks like that can miss things.</p></div>
<h3 class="sec">How the build goes</h3><div class="flow"><div><b>A</b><span>Bend the two contacts and fit them in the lid</span><em>Steps 1–4</em></div><div><b>B</b><span>Solder and test everything on the table</span><em>Steps 5–8</em></div><div><b>C</b><span>Put it all in the case and close the lid</span><em>Steps 9–16</em></div><div><b>D</b><span>Screw the tracker on and charge</span><em>Steps 17–18</em></div></div>
<h3 class="sec">Tools</h3><div class="tools">{''.join(f'<span>{box}{t}</span>' for t in ('3D printer','Soldering iron and flux-core solder','Multimeter','Pliers and side cutters','Wire stripper','2 mm hex key for the M3 screws','5/32 inch hex key (4 mm usually fits)','Ruler or calipers','Small file'))}</div>'''))
P.append(page('Print the parts','All three files already lie the right way up. None of them needs supports.',f'''
{pic('parts_print',[('lid','Lid',-10,40),('case','Case',0,55),('jig','Wire jig',10,60)],1500,620,fs=38,cls='frame')}
<table><tr><th>File</th><th>Print</th><th>Walls</th><th>Infill</th><th>Layer</th><th>Supports</th></tr>
<tr><td><b>case.stl</b></td><td>one per puck</td><td>4</td><td>40 %</td><td>0.2 mm</td><td>none</td></tr><tr><td><b>lid.stl</b></td><td>one per puck</td><td>4</td><td>100 %</td><td>0.2 mm</td><td>none</td></tr><tr><td><b>wire-jig.stl</b></td><td>one, for all pucks</td><td>4</td><td>40 %</td><td>0.2 mm</td><td>none</td></tr></table>
<p class="small">Or open <b>all-parts-one-plate.3mf</b>, which holds all three on one 220 × 220 mm bed. Set the walls and infill yourself.</p>
<div class="two"><div class="card"><h3>Filament</h3><p>Matte black PETG, about 37 g for all three parts. Shiny or bright plastic can reflect the base stations' light into the tracker.</p></div><div class="card amber"><h3>Print the lid first</h3><p>Set it on your bare tracker, with no wires in it. The pin and the long contact block should drop in without force. If the pin is tight, sand it lightly. This tests the fit before you spend money on parts.</p></div></div>
<div class="card"><h3>Measure your cell before you print the case</h3><p>The bay takes a cell of at most <b>30.7 × 51.5 × 10.1 mm</b>, protection board included. Sellers' sizes can be off by 2 mm. For a <b>953248</b> cell (1600 mAh, 9.5 × 32 × 50 mm), print the case and lid from the <b>71.7 mm</b> folder. Its bay takes 32.7 × 51.5 × 10.1 mm.</p></div>'''))
def row(q,n,d,s,p): return f'<tr><td class="c">{box}</td><td class="q">{q}</td><td><b>{n}</b><br><span>{d}</span></td><td>{s}</td><td class="p">{p}</td></tr>'
P.append(page('Shopping list','For one puck, all from shops in the EU. Prices were read on 25 December 2026 and can change.',f'''
<table class="shop"><tr><th></th><th>Qty</th><th>Part</th><th>Shop</th><th>Price</th></tr>
{row('1','LiPo cell 103048, 1500 mAh, 3.7 V','With protection board and JST-PH 2.0 plug, at most 10.05 × 30.5 × 50.5 mm',a(SOLD,'Soldered')+', Croatia (sold out that day)<br>or '+a(AME,'AM Electronics')+', Poland (in stock)','€6.50<br>29.90 PLN')}
{row('1','USB-C charger and 5 V board','Choose “IP5305 USB-C”',a(AND+'ip-5305-5v-power-bank-modul-usb-c-boost-step-down-2in1-laderegler/','androegg.de')+', shipping €1.95','€1.98')}
{row('1','JST-PH 2.0 lead with socket','Choose “2 polig 300 mm + Buchse”. It mates with the cell’s plug.',a(AND+'jst-ph-2-0-30cm-adapterkabel-buchse/','androegg.de')+', same parcel','€1.38')}
{row('1','Slide switch SS12D00, pack of 5','Choose “4mm”, not “4mm 90°”',a(AND+'5-stueck-pcs-1p2t-schiebeschalter/','androegg.de')+', same parcel','€2.49')}
{row('1','Tracker screw 1/4"-20 UNC × 5/16", pack of 5','Button head, stainless. Never longer than 5/16" (7.94 mm).',a(ZOL+'Linsenkopfschraube-mit-ISK-1-4-20-UNC-x-5-16-Edelstahl-A2-18-8_5','zollschraubendirekt.de')+', shipping €3.90','€2.49')}
{row('1','Hex nut 1/4"-20 UNC, pack of 10','Stainless. Your strap screws into it.',a(ZOL+'Sechskantmutter-1-4-20-UNC-Edelstahl-A2_4','zollschraubendirekt.de')+', same parcel','€2.49')}
{row('3','Screw M3 × 8, countersunk, hex socket','For the lid',a('https://www.ebay.de/itm/385733258418','eBay 385733258418')+', earlier price, shipping not known','from €1.19')}
{row('4 cm','Stiff copper core, about 1.4 mm thick','From 1.5 mm² house cable (NYM). A scrap is enough.','At hand, or by the metre','about €0.89')}
{row('40 cm','Flexible silicone cable, 26 AWG','Red and black','At hand','')}
{row('12 cm','Double-sided foam tape, 1 mm thick','For the board and the cell','At hand','')}
{row('8 cm','Kapton or electrical tape, 19 mm wide','Two 4 cm strips over the contacts','At hand','')}
{row('4 cm','Heat-shrink tube, 2 mm','For the solder joints','At hand','')}</table>
<div class="two"><div class="card"><h3>What it adds up to</h3><p>About <b>€24</b> for one puck and <b>€44</b> for three with the Soldered cell. Not included: shipping for the cell and the M3 screws, tape, solder and filament.</p></div>
<div class="card amber"><h3>Ask AM Electronics before you order</h3>{ul('Is it at most 30.5 × 50.5 × 10 mm, board included?','May it be charged at 1.2 A?','Does it have a JST-PH 2.0 plug?','Do you ship to Germany, and for how much?')}</div></div>
<p class="small">Soldered's data sheet allows charging at up to 1.5 A, and this board charges at up to 1.2 A.</p>'''))
P.append(page('A · Make the contacts','Two pieces of stiff wire become the contacts that the tracker’s spring pins press on.',
'<div class="grid three">'+step(1,'Cut two wires',pic('s1',[('len','20 mm',0,80),('jig','Wire jig',-130,-120)],fs=58),ul('Take one bare core of 1.5 mm² house cable. It must be the stiff kind.','Cut two pieces as long as the jig: 20 mm.','File off any burr.'))
+step(2,'Bend them on the jig',pic('s2',[('hole','1 Push in',-200,-130),('edge','2 Bend down',270,-170)],fs=58),ul('Push one end down into the hole until it stops.','Press the wire flat into the groove.','Bend the rest down over the edge. Leave the last bends for step 4.'))
+step(3,'Push them into the lid',pic('s3',[('long','Long leg inward',330,-70),('minus','Minus',270,20),('plus','Plus',-190,110)],fs=58),ul('The long leg goes toward the middle of the lid.','Push both down until they lie flat in the raised block.'))
+step(4,'Solder, fold, tape',f'<div class="duo">{pic("s4a",[("joint","Solder here",120,-190),("black","Black: minus",60,190),("red","Red: plus",-40,170)],fs=44)}{pic("s4b",[("tape","Two strips of tape",150,-170),("hole","Keep this hole free",60,190)],fs=44)}</div>',ul('Lid face down, legs straight. Solder 10 cm of cable to the side of the last 2 mm of each long leg. Two seconds each, or the plastic melts.','Fold all legs flat into their grooves and lay the cables in the side grooves.','Lay a ruler across: nothing may stand out. Brush off copper crumbs.','Cover the grooves with two overlapping strips of tape.'),'The cell lies right below, so this tape matters.',wide=True)+'</div>','steps'))
P.append(page('Wiring plan','Ten solder joints, all made outside the case with the cell unplugged.','@@WIRE@@'))
P.append(page('B · Wire it on the table','Test everything before it goes into the case. Fixing it later means opening the puck again.',
'<div class="grid">'+step(5,'Check the battery plug',pic('s5',[('cell','Cell',-60,-150),('plug','Its own plug',30,-160),('red','Red must be plus',-190,60)],extra=meter(900,40,'3.7')),ul('Solder 6 cm of red and black cable to the loose socket. Heat-shrink the joints.','Plug it into the cell, bare ends well apart, and measure. Then unplug it.','Red was not plus? Swap the two cables and measure again.'),'A reversed cell can burn the board.')
+step(6,'Connect the lead to the board',pic('s6',[('bp','BAT +',-260,30),('bm','BAT −',260,30),('o1','Output holes',300,40),('usb','USB-C',-280,0)]),ul('Cell unplugged: red to BAT +, black to BAT −.','Plug the cell in, and USB for a moment to wake the board.','Measure the two output holes and mark the plus.','Unplug USB and the cell.'),'Go by your board’s printed labels and your meter.','info')
+step(7,'Wire the board, switch and lid',pic('inside7',[('board','Board',-40,100),('sw','Switch',230,10),('lm','Lid, minus',-160,-60),('lp','Lid, plus',-110,-90)],1200,840),ul('Cell unplugged. Black lid cable to output −.','6 cm of red cable from output + to an <b>outer</b> switch pin.','Red lid cable to the <b>middle</b> switch pin.','Heat-shrink both pins. Trim the solder under the board to 1 mm.'),'Follow the plan on the page before.','info')
+step(8,'Test it',pic('s8',[('minus','Minus',240,60),('plus','Plus',-200,110)],extra=meter(915,24,'5.0')),ul('Plug the cell in and switch on.','Between the contacts you want <b>4.75 to 5.25 V</b>, plus on the side marked +.','Switch off: 0 V.','Unplug the cell.'),'Any other reading? Stop and find the fault.')+'</div>','steps'))
P.append(page('C · Fill the case','The lid stays attached by its two cables. Some pictures leave it and the cables out, so you can see the parts.',
'<div class="grid">'+step(9,'Drop in the nut',pic('s9',[('nut','1/4" nut',-190,-60),('pocket','Hex pocket',-270,130)]),ul('It goes in from the inside, so a pull on the strap cannot take it out.','If it is tight, draw it down from below with your strap’s screw.'))
+step(10,'Tape in the board',pic('s10',[('foam','Foam tape',-60,230),('slot','USB slot',90,130)]),ul('Put 17 mm of foam tape on the raised block.','Lower the board straight down. The USB socket drops into its slot.','Press at the edges, then try a USB cable. The four LEDs must sit at the window in the side wall.','Clear tape over the window, from inside, keeps sweat out.'))
+step(11,'Drop in the switch',pic('s11',[('sw','Switch',-250,-70),('lever','Lever faces out',190,170)]),ul('It drops into the cradle beside the USB socket.','The lever points out through the slot. The lid will hold it.'))
+step(12,'Lay in the cell',pic('s12',[('cell','Cell',-250,-90),('leads','Leads on this side',-190,200),('foam','Foam tape',330,60)]),ul('Put two 5 cm strips of foam tape on the floor.','Lay the cell crosswise, leads at the end below the switch.','Press with a flat hand only.'),'If it does not fit easily, stop. Never force a cell.')+'</div>','steps'))
P.append(page('Everything in its place','How it looks after step 13, with the cell plugged in. Compare before you close the lid.',f'''
{pic('inside',[('cell','Cell on foam tape',0,40),('board','Charger board',0,-60),('sw','Switch',-190,60),('nut','Nut and tracker screw',-10,-100),('lm','To the lid, minus',-60,110),('lp','To the lid, plus',-40,150),('plug','Plug, taped down',-20,-150),('hook','Hook for the lid',330,-60),('led','LED window',150,120)],1200,1200,cls='big')}
<h3 class="sec">Last check before the lid goes on</h3><div class="checks">{''.join(f'<p>{box}{t}</p>' for t in ('Two strips of tape cover the contacts under the lid','5 V measured, plus on the side marked +','No cable on the cell, the ribs, the screw posts or in front of the LEDs','No loose copper or solder crumbs in the case','Switch is off','Cell lies flat, with no dents'))}</div>
<h3 class="sec">Not proven yet</h3><p class="small">How long the puck runs, how well the board and cell sizes match what you receive, and how much the cell affects the radio. The first build will show this. Please measure it before you make a second one.</p>'''))
P.append(page('C · Close the puck','Switch it off before you go on.',
'<div class="grid">'+step(13,'Drop in the tracker screw',pic('s13',[('thread','Thread up',230,-60)]),ul('Head down on the nut, thread up.','It stands loose until the lid holds it.'))
+step(14,'Hook the lid on',pic('s14',[('hook','1 Edge under the hook',240,230),('screw','2 Over the screw',420,-170)]),ul('<b>Switch off</b>, then plug the cell in.','Lay plug and cables in the space behind the switch, as on the page before, and tape them down.','Tip the lid’s thin edge under the hook, then lay it down over the screw.'),'The lid must sit flat with no push. If it does not, move the cables.')
+step(15,'Drive three screws',pic('s15',[('a','M3 × 8',-260,-50),('usb','USB-C',30,130),('sw','Switch',130,110)]),ul('Snug by hand with the 2 mm key.','Stop when the heads are flush.'))
+step(16,'Measure once more',pic('s16',[('minus','Minus',240,60),('plus','Plus',-200,120)],extra=meter(915,24,'5.0')),ul('Switch on and measure between the contacts: about 5 V, plus on the side marked +.','Switch off again.'),'Wrong polarity can damage the tracker. Do not skip this.')+'</div>','steps'))
P.append(page('D · Screw on the tracker','Then charge the puck and put it on.',
'<div class="grid">'+step(17,'Screw the tracker on',pic('s17',[('key','5/32" hex key',300,20),('gap','Rubber pad lies flat',-330,-190)]),ul('Set the tracker on the pin. It first rests on the tip of the screw.','Put the key in from below, through the nut, and turn it clockwise. After about 4 turns the rubber pad lies on the puck. Hand-tight is enough.','Screw on your strap. Its screw may reach <b>9 mm</b> into the puck at most.'))
+step(18,'Charge it',pic('s18',[('usb','USB-C',150,-120),('led','LED window',260,150)]),ul('Charge with the puck off your body, in a LiPo bag or on stone or metal.','Stay near it, above all the first time. Unplug it if it gets hot.','In the side window, a <b>blinking</b> LED means it is charging. <b>Four steady</b> LEDs mean it is full.','Switch on: the tracker now runs from the puck. The LEDs show what is left: four above 75 %, three above 50 %, two above 25 %, one below. One blinking is nearly empty.'))+'''</div>
<h3 class="sec">If something is wrong</h3><table class="fix"><tr><th>What you see</th><th>What to do</th></tr>
<tr><td>0 V at the contacts, switch on</td><td>The board may be asleep: plug USB in for a moment. Still 0 V? Check the cell’s plug, then the two cables on the switch.</td></tr>
<tr><td>Minus where plus should be</td><td>Unplug the cell. The two lid cables are swapped at the board and the switch.</td></tr>
<tr><td>5 V at the contacts, but the tracker gets no power</td><td>Turn the tracker screw until the rubber pad lies flat. Then check that both wires lie flat in the raised block and are clean.</td></tr>
<tr><td>The puck switches itself off</td><td>The board turns off when it feeds less than about 45 mA for 32 seconds, which a full, idle tracker might do. Switch it off and on again.</td></tr>
<tr><td>Tracking drops out</td><td>The cell is about 18 mm from the tracker’s antenna, and HTC recommends 30 mm. Compare with and without the puck, and move the dongle closer.</td></tr>
<tr><td>The lid does not sit flat</td><td>A cable is in the way. Open it and move the cable. Never press on the cell.</td></tr></table>''','steps d'))
def wire():
    R,K='#d6303a','#23262c'
    def dot(x,y,c): return f'<circle cx="{x}" cy="{y}" r="9" fill="{c}" stroke="#fff" stroke-width="3"/>'
    def t(x,y,s,z=24,an='middle',f='#1b1f26',c='pl'): return f'<text x="{x}" y="{y}" font-size="{z}" text-anchor="{an}" fill="{f}" class="{c}">{s}</text>'
    def w(d,c): return f'<path d="{d}" fill="none" stroke="#fff" stroke-width="15"/><path d="{d}" fill="none" stroke="{c}" stroke-width="8" stroke-linejoin="round" stroke-linecap="round"/>'
    def n(x,y,k): return f'<circle cx="{x}" cy="{y}" r="18" fill="#f08a00"/>'+t(x,y+8,k,23)
    s='<svg class="pic frame wire" viewBox="0 0 1100 860">'
    s+='<rect x="50" y="250" width="230" height="330" rx="22" fill="#dfe3e8" stroke="#1b1f26" stroke-width="4"/>'+t(165,400,'LiPo cell',30)+t(165,438,'3.7 V, 1500 mAh',22)+t(265,352,'+',34)+t(265,502,'−',34)
    s+=w('M280 340 H350',R)+w('M280 490 H350',K)+w('M350 340 V390',R)+w('M350 490 V440',K)
    s+='<rect x="318" y="385" width="64" height="60" rx="8" fill="#f7f7f4" stroke="#1b1f26" stroke-width="4"/><rect x="388" y="380" width="64" height="70" rx="8" fill="#f7f7f4" stroke="#1b1f26" stroke-width="4"/>'+t(385,545,'Plug and socket',22)
    s+=w('M452 400 H480 V330 H560',R)+w('M452 430 H480 V500 H560',K)
    s+='<rect x="545" y="230" width="250" height="370" rx="14" fill="#2f8f5b" stroke="#1b1f26" stroke-width="4"/><rect x="615" y="200" width="110" height="62" rx="24" fill="#c5c8cc" stroke="#1b1f26" stroke-width="4"/>'+t(670,185,'USB-C',24)+t(670,425,'Charger board',28,f='#fff')+t(670,460,'IP5305',24,f='#fff')
    s+=t(590,340,'BAT +',22,'start','#fff')+t(590,510,'BAT −',22,'start','#fff')+t(752,340,'OUT +',22,'end','#fff')+t(752,510,'OUT −',22,'end','#fff')
    s+=w('M780 330 H845 V170 H883',R)+w('M925 212 V290 H1010 V640 H700 V705',R)+w('M780 500 H850 V600 H480 V705',K)
    s+='<rect x="855" y="70" width="190" height="105" rx="12" fill="#eceff2" stroke="#1b1f26" stroke-width="4"/><rect x="890" y="38" width="38" height="34" rx="5" fill="#fff" stroke="#1b1f26" stroke-width="4"/>'+t(950,130,'Switch',28)
    s=s.replace('M780 330 H845 V170 H883','M780 330 H830 V225 H895 V190').replace('M925 212 V290 H1010 V640 H700 V705','M950 190 V290 H1040 V655 H700 V715').replace('M780 500 H850 V600 H480 V705','M780 500 H850 V625 H480 V715')
    for x in (895,950,1005): s+=f'<rect x="{x-6}" y="175" width="12" height="24" fill="#9aa3af" stroke="#1b1f26" stroke-width="2"/>'
    s+=t(1056,215,'unused',20,'middle')
    s+='<rect x="330" y="700" width="520" height="120" rx="24" fill="#cfd5dd" stroke="#1b1f26" stroke-width="4"/>'
    for x,q in ((480,'−'),(700,'+')): s+=f'<rect x="{x-14}" y="712" width="28" height="60" rx="12" fill="#d9803a" stroke="#1b1f26" stroke-width="3"/>'+t(x+(-46 if q=='−' else 46),760,q,46)
    s+=t(590,752,'Lid contacts',26)+t(480,803,'tracker pin 2',20)+t(700,803,'tracker pin 3',20)
    for x,y,k in ((490,368,1),(490,462,2),(562,330,3),(562,500,4),(780,500,5),(780,330,6)): pass
    for x,y,c in ((560,330,R),(560,500,K),(780,330,R),(780,500,K),(895,196,R),(950,196,R),(480,722,K),(700,722,R)): s+=dot(x,y,c)
    s+=t(1000,480,'red lid cable',22,'end')+t(500,660,'black lid cable',22,'start')+t(815,212,'6 cm',22,'middle')
    return s+'</svg>'
P=[p.replace('@@WIRE@@',wire()+f'''<div class="two"><div class="card"><h3>In words</h3><table class="plain"><tr><td>Cell, through plug and socket</td><td>red to <b>BAT&nbsp;+</b>, black to <b>BAT&nbsp;−</b></td></tr><tr><td>Output <b>+</b></td><td>outer pin of the switch</td></tr><tr><td>Middle pin of the switch</td><td>contact marked <b>+</b> (tracker pin 3)</td></tr><tr><td>Output <b>−</b></td><td>contact marked <b>−</b> (tracker pin 2)</td></tr></table></div>
<div class="card"><h3>Cables to cut</h3><table class="plain"><tr><td>Lid to board, black</td><td>10 cm</td></tr><tr><td>Lid to switch, red</td><td>10 cm</td></tr><tr><td>Board to switch, red</td><td>6 cm</td></tr><tr><td>Socket to board, red and black</td><td>6 cm each</td></tr></table></div></div><div class="card amber"><h3>Go by the meter, not by the colours</h3><p>Measure plus and minus at the cell’s plug (step 5), at the board’s output (step 6) and at the finished contacts (steps 8 and 16).</p></div>''') for p in P]
CSS='''@page{size:A4;margin:0}*{box-sizing:border-box;margin:0;padding:0}html{-webkit-print-color-adjust:exact;print-color-adjust:exact}body{font:9.6pt/1.42 "Segoe UI",sans-serif;color:#1b1f26}
.page{width:210mm;height:296.9mm;padding:13mm 14mm 11mm;display:flex;flex-direction:column;break-after:page;overflow:hidden;position:relative}.page:last-child{break-after:auto}
h1,h2,h3{font-family:Bahnschrift,"Segoe UI",sans-serif;font-weight:600;line-height:1.12}h2{font-size:23pt}h3{font-size:12pt;margin-bottom:1.4mm}
header{border-bottom:.7mm solid #f08a00;padding-bottom:3mm;margin-bottom:4.5mm}header p{color:#4b5563;margin-top:1.2mm;font-size:10pt}main{flex:1;display:flex;flex-direction:column;gap:4mm;min-height:0}
footer{display:flex;justify-content:space-between;color:#5b6472;font-size:8pt;padding-top:3mm}
ul{padding-left:4.2mm}li{margin-bottom:.9mm}li::marker{color:#c96f00}a{color:#9a4d00}
.pl{font-family:"Segoe UI Semibold","Segoe UI",sans-serif;font-weight:600}.seg{font-family:Bahnschrift,sans-serif;font-weight:600;fill:#1b1f26}.pic{display:block;width:100%;height:auto}.frame{border:.3mm solid #d4d8de;border-radius:3mm}
.two{display:grid;grid-template-columns:1fr 1fr;gap:4mm}.card{background:#f4f5f7;border-radius:3mm;padding:4mm 4.5mm}.card.red{background:#fdecec}.card.red h3{color:#a3161f}.card.green{background:#e9f5ee}.card.green h3{color:#1c6a40}.card.amber{background:#fff2dc}.sec{margin:1.5mm 0 -1.5mm;font-size:13pt}
.flow{display:grid;grid-template-columns:repeat(4,1fr);gap:3mm}.flow div{border:.3mm solid #d4d8de;border-radius:3mm;padding:3.5mm;display:flex;flex-direction:column;gap:1.5mm}.flow b{font:600 20pt Bahnschrift;color:#c96f00;line-height:1}.flow em{font-style:normal;color:#5b6472;font-size:8.6pt;margin-top:auto}
.tools{display:grid;grid-template-columns:1fr 1fr;gap:1.6mm 5mm}.cb{display:inline-block;width:3.6mm;height:3.6mm;border:.35mm solid #1b1f26;border-radius:.7mm;margin-right:2.2mm;vertical-align:-.6mm;background:#fff}
table{border-collapse:collapse;width:100%}th{text-align:left;font-size:8.6pt;color:#4b5563;border-bottom:.4mm solid #1b1f26;padding:1.4mm 2mm}td{border-bottom:.2mm solid #d4d8de;padding:1.8mm 2mm;vertical-align:top}
.shop{font-size:8.8pt;line-height:1.34}.shop td{padding:1.45mm 2mm}.shop span{color:#4b5563}.shop .c{padding-right:0;width:6mm}.shop .cb{margin:0}.shop .q,.shop .p{white-space:nowrap}.plain td{padding:1.2mm 1mm;font-size:9pt}.plain tr:last-child td{border:0}.small{font-size:9pt;color:#4b5563}
.steps main{gap:4mm}.grid{display:grid;grid-template-columns:1fr 1fr;grid-template-rows:auto auto;gap:5mm;align-content:start}.step{border:.3mm solid #d4d8de;border-radius:3mm;display:flex;flex-direction:column;overflow:hidden;min-height:0}.fig{position:relative;border-bottom:.3mm solid #d4d8de}.num{position:absolute;left:0;top:0;background:#f08a00;font:600 17pt/11mm Bahnschrift;min-width:11mm;padding:0 2mm;height:11mm;text-align:center;border-bottom-right-radius:3mm}
.txt{padding:3.4mm 4mm;font-size:9.8pt;line-height:1.4;gap:2.4mm;display:flex;flex-direction:column;flex:1}.txt h3{margin-bottom:-.6mm}.note{margin-top:auto;border-radius:2mm;padding:1.8mm 2.6mm;font-size:8.8pt;font-weight:600}.three{grid-template-columns:repeat(3,1fr)}.three .wide{grid-column:1/-1}.three .step:not(.wide) .txt{padding:3.2mm 3.4mm}.wide .duo{padding:2mm 3mm;gap:3mm}.wide ul{columns:2;column-gap:8mm}.wide li{break-inside:avoid}.warn{background:#fdecec;color:#8c131b}.info{background:#eef1f5;color:#364152}.duo{display:grid;grid-template-columns:1fr 1fr;align-items:center;padding:7mm 0 3mm}
.fix td{padding:1.35mm 2mm;font-size:8.7pt}.fix td:first-child{font-weight:600;width:52mm}.big{width:128mm;align-self:center}.wire{width:166mm;align-self:center}.checks{display:grid;grid-template-columns:1fr 1fr;gap:1.6mm 5mm}
.cover{background:#efe9dd;padding:0}.hero{padding:17mm 16mm 0}.kick{font:600 12pt Bahnschrift;color:#9a4d00}.cover h1{font-size:35pt;margin:2mm 0 4mm}.lead{font-size:12pt;max-width:140mm}.heroimg{width:186mm;margin:2mm auto 0;display:block}.facts{display:grid;grid-template-columns:repeat(4,auto);gap:4mm;margin:auto 16mm 0;border-top:.7mm solid #f08a00;padding-top:4mm}.facts b{display:block;font:600 13pt Bahnschrift;white-space:nowrap}.facts span{font-size:8.8pt;color:#4a4a45;display:block;max-width:42mm}.state{margin:6mm 16mm 13mm;font-size:9.2pt;color:#3d3d39}'''
import re; fx=lambda h: re.sub(r"(?<=[A-Za-z])'(?=s\b|t\b)|(?<=s)'(?= )",'’',h); cover=fx(cover); P=[fx(p) for p in P]
JS='<script>document.title="Vive Tracker battery puck - build guide";document.querySelectorAll("main,.txt,.step,.cover").forEach(e=>{if(e.scrollHeight>e.clientHeight+1||e.scrollWidth>e.clientWidth+1)document.body.dataset.over=(document.body.dataset.over||"")+" | "+e.className+" "+(e.querySelector("h3,h1")||{}).textContent+" "+(e.scrollHeight-e.clientHeight)+","+(e.scrollWidth-e.clientWidth)})</script>'
open(D+'guide.html','w',encoding='utf8').write(f'<!doctype html><html lang="en"><meta charset="utf-8"><title>Vive Tracker battery puck - build guide</title><style>{CSS}</style><body>{cover}{"".join(P)}{JS}</body></html>')
E='C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe'; U='file:///'+D+'guide.html'
def edge(*x):
    t=tempfile.mkdtemp(); return subprocess.Popen([E,'--headless=new','--disable-gpu','--no-first-run','--disable-extensions','--allow-file-access-from-files','--user-data-dir='+t,*x,U],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL)
if os.path.exists(PDF): os.remove(PDF)
p,q=edge('--no-pdf-header-footer','--print-to-pdf='+PDF),edge('--window-size=900,1200','--dump-dom'); dom=q.communicate(timeout=60)[0].decode('utf8','ignore'); p.wait(60)
import re; m=re.search(r'<body[^>]*data-over="([^"]*)"',dom); print('overflow:',m.group(1) if m else 'none', '| dom',len(dom))
import fitz
d=fitz.open(PDF); print('pages',len(d),'expected',len(P)+1,os.path.getsize(PDF)//1024,'KB')
for i,g in enumerate(d,1): g.get_pixmap(dpi=100).save(D+f'p{i:02}.png')
