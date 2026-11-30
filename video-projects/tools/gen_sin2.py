import json,html,random,math
SP='/tmp/claude-0/-home-user-claude-/ebc2556c-800d-54ab-a5d1-869b815a9314/scratchpad'
sc=json.load(open(SP+'/scenes.json'))
INV={1,3,6,8,10}; RED={3,7}
GROUND=420
t=0.0; scenes=[]
for i,x in enumerate(sc):
    dur=round(x['d']+0.9+(1.3 if i==len(sc)-1 else 0),2); scenes.append((i,round(t,2),dur,x)); t+=dur
total=round(t,2); e=html.escape

# ---------- skyline ----------
r=random.Random(11); x=0; b=[]; wins=[]
H=150
while x<1920:
    w=min(r.randint(70,170),1920-x); h=r.randint(40,130)
    b.append((x,H-h,w,h))
    for wx in range(x+12,x+w-14,26):
        for wy in range(H-h+14,H-24,32):
            if r.random()<0.55: wins.append((wx,wy))
    x+=w+r.randint(0,12)
sky=''.join(f'<rect x="{a}" y="{y}" width="{w}" height="{h}" fill="currentColor"/>' for a,y,w,h in b)
sky+=''.join(f'<rect x="{a}" y="{y}" width="12" height="18" fill="var(--win)"/>' for a,y in wins)
ax,ay=wins[len(wins)//3]; sky+=f'<rect x="{ax}" y="{ay}" width="12" height="18" fill="#e00000"/>'
defs=f'<svg width="0" height="0" style="position:absolute"><defs><symbol id="sky" viewBox="0 0 1920 {H}">{sky}</symbol></defs></svg>'

# ---------- rain ----------
rr=random.Random(5); ln=[]
for k in range(16):
    xx=rr.randint(6,294); yy=rr.randint(10,170); L=rr.randint(34,80); wd=rr.choice([2,2,3])
    ln.append(f"<line x1='{xx}' y1='{yy}' x2='{xx}' y2='{yy+L}' stroke='white' stroke-width='{wd}'/>")
rain="url(\"data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='300' height='270'>"+''.join(ln)+"</svg>\")"

# ---------- svg figure builders ----------
def fig(fid,x,y=GROUND,s=1.0,flip=False,hat=False,gun=False,shovel=False,bat=False):
    sx=-s if flip else s
    prop=''
    if gun: prop='<rect x="-8" y="92" width="16" height="48" rx="3" fill="currentColor"/><rect x="-8" y="92" width="26" height="14" rx="3" fill="currentColor"/>'
    if shovel: prop='<line x1="0" y1="70" x2="0" y2="190" stroke-width="9"/><polygon points="-22,190 22,190 14,232 -14,232" fill="currentColor" stroke="none"/>'
    if bat: prop='<line x1="0" y1="70" x2="0" y2="200" stroke-width="16"/>'
    hatsvg='<ellipse cx="0" cy="-262" rx="48" ry="9" fill="currentColor" stroke="none"/><rect x="-26" y="-292" width="52" height="32" fill="currentColor" stroke="none"/>' if hat else ''
    return (f'<g transform="translate({x},{y}) scale({sx},{s})"><g id="{fid}" class="fig">'
      f'<g transform="translate(0,-120)"><g id="{fid}-legL" class="limb"><line x1="0" y1="0" x2="0" y2="120"/></g></g>'
      f'<g transform="translate(0,-120)"><g id="{fid}-legR" class="limb"><line x1="0" y1="0" x2="0" y2="120"/></g></g>'
      f'<line x1="0" y1="-120" x2="0" y2="-205" stroke-width="22"/>'
      f'<circle cx="0" cy="-240" r="30" fill="currentColor" stroke="none"/>{hatsvg}'
      f'<g transform="translate(0,-195)"><g id="{fid}-armL" class="limb"><line x1="0" y1="0" x2="0" y2="95"/></g></g>'
      f'<g transform="translate(0,-195)"><g id="{fid}-armR" class="limb"><line x1="0" y1="0" x2="0" y2="95"/>{prop}</g></g>'
      f'</g></g>')
def dog(did,x,y=GROUND,s=1.0,flip=False):
    sx=-s if flip else s
    leg=lambda n,jx:f'<g transform="translate({jx},-52)"><g id="{did}-{n}" class="limb"><line x1="0" y1="0" x2="0" y2="52" stroke-width="10"/></g></g>'
    return (f'<g transform="translate({x},{y}) scale({sx},{s})"><g id="{did}" class="fig">'
      +leg('l1',-38)+leg('l2',-22)+leg('l3',24)+leg('l4',38)+
      f'<line x1="-44" y1="-62" x2="42" y2="-62" stroke-width="30"/>'
      f'<circle cx="62" cy="-86" r="20" fill="currentColor" stroke="none"/><polygon points="72,-84 100,-78 74,-70" fill="currentColor" stroke="none"/>'
      f'<polygon points="52,-100 40,-66 62,-88" fill="currentColor" stroke="none"/>'
      f'<g transform="translate(-46,-70)"><g id="{did}-tail" class="limb"><line x1="0" y1="0" x2="-8" y2="-40" stroke-width="9"/></g></g>'
      f'</g></g>')

# ---------- js helpers ----------
def jp(d): return json.dumps(d)
def piv(px,props): return dict(props,svgOrigin=f'{px} 0')
def to(sel,props,at,dur,ease="none"): return f'tl.to("{sel}", {jp(dict(props,duration=round(dur,3),ease=ease))}, {round(at,3)});'
def fr(sel,a,b,at,dur,ease="none",**kw): return f'tl.fromTo("{sel}", {jp(a)}, {jp(dict(b,duration=round(dur,3),ease=ease,**kw))}, {round(at,3)});'
def st_(sel,props,at): return f'tl.set("{sel}", {jp(props)}, {round(at,3)});'
def walk(fid,t0,t1,amp=30):
    n=max(2,round((t1-t0)/0.26)); d=(t1-t0)/n
    out=[]
    for part,a,b in [('legL',-amp,amp),('legR',amp,-amp),('armL',amp*0.7,-amp*0.7),('armR',-amp*0.7,amp*0.7)]:
        out.append(fr(f"#{fid}-{part}",{"rotation":a},{"rotation":b,"yoyo":True,"repeat":n-1},t0,d,"sine.inOut"))
    return out
def stop(fid,t1,extra=()):
    out=[to(f"#{fid}-{p}",{"rotation":0},t1+0.02,0.2,"power2.out") for p in ('legL','legR','armL','armR')]
    return out
def dwalk(did,t0,t1,amp=28):
    n=max(2,round((t1-t0)/0.2)); d=(t1-t0)/n; out=[]
    for part,a,b in [('l1',-amp,amp),('l4',-amp,amp),('l2',amp,-amp),('l3',amp,-amp)]:
        out.append(fr(f"#{did}-{part}",{"rotation":a},{"rotation":b,"yoyo":True,"repeat":n-1},t0,d,"sine.inOut"))
    return out
def wag(did,t0,t1):
    n=max(2,round((t1-t0)/0.12)); d=(t1-t0)/n
    return [fr(f"#{did}-tail",{"rotation":-35},{"rotation":35,"yoyo":True,"repeat":n-1},t0,d,"sine.inOut")]
def flash(sel,at,reps=5): return f'tl.fromTo("{sel}", {{"opacity":0}}, {{"opacity":1,"duration":0.06,"yoyo":true,"repeat":{reps}}}, {round(at,3)});'
def ink(prefix,cx,cy,at):
    # red ink splat made of circles
    return ''.join(f'<circle id="{prefix}{k}" class="pv" cx="{cx+dx}" cy="{cy+dy}" r="{rad}" fill="#e00000" opacity="0"/>' for k,(dx,dy,rad) in enumerate([(0,0,34),(46,-18,18),(-44,10,22),(14,40,14),(-18,-40,16),(70,24,10)]))
def inkjs(prefix,at):
    return [fr(f"#{prefix}{k}",{"opacity":0,"scale":0.2},{"opacity":1,"scale":1,"svgOrigin":None} ,at+0.04*k,0.12,"power2.out") for k in range(6)] if False else [f'tl.fromTo("#{prefix}{k}", {{"opacity":0}}, {{"opacity":1,"duration":0.08,"ease":"none"}}, {round(at+0.05*k,3)});' for k in range(6)]

GL=f'<line x1="0" y1="{GROUND+2}" x2="1920" y2="{GROUND+2}" stroke-width="5"/>'
def car(cid,x,y=GROUND):
    return (f'<g transform="translate({x},{y})"><g id="{cid}" class="pv">'
      '<rect x="-175" y="-78" width="350" height="48" rx="14" fill="currentColor" stroke="none"/>'
      '<polygon points="-100,-76 -62,-122 70,-122 118,-76" fill="currentColor" stroke="none"/>'
      '<polygon points="-80,-82 -52,-112 -4,-112 -4,-82" fill="var(--bgc)" stroke="none"/><polygon points="8,-82 8,-112 62,-112 94,-82" fill="var(--bgc)" stroke="none"/>'
      '<circle cx="-105" cy="-30" r="34" fill="currentColor" stroke="var(--bgc)" stroke-width="7"/><circle cx="108" cy="-30" r="34" fill="currentColor" stroke="var(--bgc)" stroke-width="7"/>'
      '<circle cx="-105" cy="-30" r="12" fill="var(--bgc)" stroke="none"/><circle cx="108" cy="-30" r="12" fill="var(--bgc)" stroke="none"/></g></g>')

# ---------- per-scene stage content ----------
def stage(i,st,dur):
    S=lambda o: st+o; E=st+dur
    svg=[];js=[]
    if i==0:
        svg.append(GL+'<line x1="1500" y1="420" x2="1500" y2="130" stroke-width="12"/><line x1="1500" y1="130" x2="1440" y2="130" stroke-width="12"/><circle cx="1440" cy="140" r="16" fill="currentColor"/><polygon id="cone0" class="pv" points="1440,150 1330,420 1550,420" fill="currentColor" stroke="none" opacity="0.18"/>')
        svg.append(fig('f0',300))
        js+=[fr("#f0",{"x":0},{"x":900},S(0),dur-0.6,"none")]+walk('f0',S(0),E-0.6)
    if i==1:
        svg.append(GL+fig('f1',620)+dog('d1',1010)+'<g transform="translate(1320,420)"><g id="box1" class="pv"><rect x="-50" y="-70" width="100" height="70" fill="currentColor" stroke="none"/><rect x="-8" y="-70" width="16" height="70" fill="#e00000" stroke="none"/><rect x="-50" y="-44" width="100" height="14" fill="#e00000" stroke="none"/></g></g>')
        js+=[fr("#d1",{"y":0},{"y":-34,"yoyo":True,"repeat":int((dur-1.0)/0.4)-1+0},S(0.6),0.4*0+0.2,"power1.out")] if False else []
        n=max(2,int((dur-1.2)/0.5))
        js+=[fr("#d1",{"y":0},{"y":-36,"yoyo":True,"repeat":n-1},S(0.6),(dur-1.2)/n,"sine.inOut")]+wag('d1',S(0.6),E-0.6)
        js+=[to("#f1-armR",{"rotation":-30},S(1.4),0.5,"power2.inOut"),fr("#box1",{"scale":0.2,"opacity":0},{"scale":1,"opacity":1},S(0.9),0.5,"steps(5)")]
    if i==2:
        svg.append(GL+car('car2',520)+fig('f2',1900,flip=True))
        js+=[fr("#f2",{"x":0},{"x":720},S(0.2),2.6,"none")]+walk('f2',S(0.2),S(2.8))+stop('f2',S(2.8))
        js+=[to("#f2-armR",{"rotation":-95},S(3.0),0.35,"power2.out")]
    if i==3:
        svg.append(GL+dog('d3',200)+fig('f3',620)+fig('i3',1000,flip=True,bat=True)+ink('ink3',700,300,0))
        js+=[to("#i3-armR",{"rotation":-170},S(0.7),0.5,"power2.out"),to("#i3-armR",{"rotation":-10},S(1.3),0.12,"power4.in")]
        js+=[to("#f3",piv(0,{"rotation":-86}),S(1.4),0.35,"power2.in")]+inkjs('ink3',S(1.45))
        js+=[to("#d3",piv(0,{"rotation":84}),S(2.4),0.4,"power2.in")]
    if i==4:
        svg.append(GL+fig('v4',1040,s=1.15,flip=True,hat=True)+fig('i4',620,s=0.82))
        js+=[to("#v4-armR",{"rotation":-84},S(0.6),0.4,"power2.out")]
        n=max(2,int((dur-1.6)/0.3))
        js+=[fr("#v4-armR",{"rotation":-70},{"rotation":-100,"yoyo":True,"repeat":n-1},S(1.1),(dur-1.6)/n,"sine.inOut")] if False else []
        js+=[to("#i4",piv(0,{"rotation":-9}),S(1.0),0.3,"power2.out")]
        js+=[fr("#i4",{"x":0},{"x":-14,"yoyo":True,"repeat":9},S(1.5),0.08,"none")]
    if i==5:
        svg.append(GL+fig('f5',820,shovel=True)+'<g transform="translate(1180,420)"><g id="mound5" class="pv"><polygon points="-110,0 0,-90 110,0" fill="currentColor" stroke="none"/></g></g>'
            '<g transform="translate(1180,420)"><g id="chest5" class="pv"><rect x="-44" y="-130" width="88" height="46" fill="currentColor" stroke="none"/><rect x="-44" y="-130" width="88" height="10" fill="#e00000" stroke="none"/></g></g>')
        n=max(2,int((dur-1.6)/0.5))
        js+=[st_("#mound5",{"scaleY":0.1},S(0))]
        js+=[fr("#f5-armR",{"rotation":-10},{"rotation":55,"yoyo":True,"repeat":n-1},S(0.4),(dur-1.6)/n,"sine.inOut")]
        js+=[to("#mound5",{"scaleY":1},S(0.4),dur-1.6,"none")]
        js+=[fr("#chest5",{"opacity":0,"y":30},{"opacity":1,"y":0},E-1.1,0.5,"steps(5)")]
    if i==6:
        svg.append(GL+'<g transform="translate(1500,420)"><rect x="-190" y="-340" width="380" height="340" fill="currentColor" stroke="none"/>'
            +''.join(f'<rect x="{wx}" y="{wy}" width="40" height="52" fill="var(--bgc)" stroke="none"/>' for wx in (-150,-80,30,100) for wy in (-300,-210))
            +'<rect x="-34" y="-110" width="68" height="110" fill="var(--bgc)" stroke="none"/><rect x="-120" y="-340" width="240" height="30" fill="#e00000" stroke="none"/></g>')
        svg.append(fig('f6',200))
        js+=[fr("#f6",{"x":0},{"x":1300},S(0.2),dur-1.7,"none")]+walk('f6',S(0.2),E-1.5)+[to("#f6",{"opacity":0},E-1.5,0.4,"none")]
    if i==7:
        svg.append(GL+'<g transform="translate(960,420)"><g id="bag7" class="pv"><ellipse cx="0" cy="-70" rx="78" ry="70" fill="currentColor" stroke="none"/><polygon points="-26,-132 26,-132 14,-160 -14,-160" fill="currentColor" stroke="none"/><text x="0" y="-48" text-anchor="middle" font-size="100" fill="#e00000" stroke="none" font-family="League Gothic">$</text></g></g>')
        svg.append(fig('a7',480)+fig('b7',700,s=1.1,hat=True)+fig('g7',1220,s=1.1,flip=True,hat=True)+fig('d7',1440,flip=True))
        FX7={'a7':480,'b7':700,'g7':1220,'d7':1440}
        for fid,rot in (('a7',6),('b7',7),('g7',7),('d7',6)):
            js.append(to(f"#{fid}",piv(0,{"rotation":rot}),S(0.8),0.5,"power2.out"))
        js+=[fr("#bag7",{"scale":0.2,"opacity":0},{"scale":1,"opacity":1},S(0.5),0.5,"steps(5)")]
        dol=''.join(f'<text id="dol7{k}" class="pv" x="{240+k*210}" y="0" font-size="90" fill="#e00000" stroke="none" font-family="League Gothic" opacity="0">$</text>' for k in range(8))
        svg.append(dol)
        for k in range(8):
            js.append(fr(f"#dol7{k}",{"y":-40,"opacity":1},{"y":440,"opacity":1},S(0.5+0.35*k),1.5,"none"))
    if i==8:
        svg.append(GL+fig('j8',960,gun=True)+fig('l8',-100,gun=False)+fig('m8',-300)+fig('q8',2000,flip=True)+fig('s8',2250,flip=True)
            +'<polygon id="fl8a" class="pv" points="1100,214 1150,225 1100,236" fill="#e00000" stroke="none" opacity="0"/><polygon id="fl8b" class="pv" points="820,214 770,225 820,236" fill="#e00000" stroke="none" opacity="0"/>')
        js+=[to("#j8-armR",{"rotation":-90},S(0.4),0.3,"power2.out")]
        js+=[fr("#q8",{"x":0},{"x":640},S(0.5),1.0,"none")]+walk('q8',S(0.5),S(1.5),35)+[flash("#fl8a",S(1.45),5),to("#q8",piv(640,{"rotation":-86}),S(1.55),0.3,"power2.in")]
        js+=[fr("#s8",{"x":0},{"x":880},S(0.5),1.5,"none")]+walk('s8',S(0.5),S(2.0),35)+[to("#s8",piv(880,{"rotation":-86}),S(2.05),0.3,"power2.in")]
        js+=[to("#j8",piv(0,{"scaleX":-1}),S(2.4),0.01,"none"),flash("#fl8b",S(2.5),5)]
        js+=[fr("#l8",{"x":0},{"x":700},S(1.8),1.2,"none")]+walk('l8',S(1.8),S(3.0),35)+[to("#l8",piv(700,{"rotation":-86}),S(3.0),0.3,"power2.in")]
        js+=[fr("#m8",{"x":0},{"x":740},S(2.0),1.4,"none")]+walk('m8',S(2.0),S(3.4),35)+[flash("#fl8b",S(3.1),3),to("#m8",piv(740,{"rotation":-86}),S(3.4),0.3,"power2.in")]
    if i==9:
        posts=''.join(f'<rect x="{px}" y="{GROUND}" width="14" height="60" fill="currentColor" stroke="none"/>' for px in range(100,1900,300))
        svg.append('<line x1="0" y1="422" x2="1920" y2="422" stroke-width="10"/>'+posts+'<g id="wave9" class="pv"><path d="M-100,438 q40,-12 80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t80,0" fill="none" stroke-width="4"/></g>'
            '<rect x="200" y="320" width="100" height="100" fill="currentColor" stroke="none"/><rect x="1640" y="300" width="120" height="120" fill="currentColor" stroke="none"/>')
        svg.append(fig('j9',620,gun=True)+fig('v9',1300,flip=True,hat=True,gun=True)+'<polygon id="fl9a" class="pv" points="760,214 810,225 760,236" fill="#e00000" stroke="none" opacity="0"/><polygon id="fl9b" class="pv" points="1160,214 1110,225 1160,236" fill="#e00000" stroke="none" opacity="0"/>')
        js+=[fr("#wave9",{"x":0},{"x":-80,"yoyo":True,"repeat":int(dur/0.8)},S(0),0.8,"sine.inOut")]
        js+=[to("#j9-armR",{"rotation":-90},S(0.5),0.3,"power2.out"),to("#v9-armR",{"rotation":-90},S(0.8),0.3,"power2.out")]
        js+=[flash("#fl9b",S(1.8),5),flash("#fl9a",S(2.4),5),to("#j9",piv(0,{"rotation":8}),S(2.2),0.4,"power2.out"),to("#v9",piv(0,{"rotation":-86}),S(3.2),0.35,"power2.in")]
    if i==10:
        svg.append(GL+'<g transform="translate(1650,420)"><rect x="-130" y="-190" width="260" height="190" fill="currentColor" stroke="none"/><polygon points="-160,-190 0,-290 160,-190" fill="currentColor" stroke="none"/><rect x="-30" y="-110" width="60" height="110" fill="var(--bgc)" stroke="none"/><rect x="60" y="-150" width="46" height="46" fill="#e00000" stroke="none"/></g>')
        svg.append(fig('f10',150)+dog('d10',420,s=1.0))
        js+=[fr("#f10",{"x":0},{"x":1100},S(0.2),dur-0.8,"none")] +walk('f10',S(0.2),E-0.6,22)
        js+=[fr("#d10",{"x":0},{"x":1100},S(0.2),dur-0.8,"none")]+dwalk('d10',S(0.2),E-0.6)+wag('d10',S(0.2),E-0.6)
    if i==11:
        svg.append('<circle id="moon11" class="pv" cx="960" cy="130" r="190" fill="#e00000" stroke="none"/>'+GL+fig('f11',960,s=1.45,gun=True)+'')
        js+=[fr("#moon11",{"opacity":0,"scale":0.7},{"opacity":1,"scale":1},S(0.2),0.6,"steps(6)")]
        js+=[fr("#f11",{"scale":1},piv(0,{"scale":1.06}),S(0.3),dur-0.4,"none")]
        js+=[to("#f11-armR",{"rotation":4},S(0.4),0.4,"power2.out")]
    return ''.join(svg),js

divs=[];auds=[];js=[]
for i,st,dur,xx in scenes:
    cls='scene clip'+(' inv' if i in INV else '')+(' red' if i in RED else '')
    bg='<div class="abs bgw"></div>' if i in INV else ''
    skyi='<svg class="sky inv-sky" viewBox="0 0 1920 150"><use href="#sky"/></svg>' if i in INV else ''
    s_svg,s_js=stage(i,st,dur)
    divs.append(f'''      <section id="sc{i}" class="{cls}" data-start="{st}" data-duration="{dur}" data-track-index="{i%2}">
        {bg}{skyi}
        <svg class="stage" viewBox="0 0 1920 440" fill="none" stroke="currentColor" stroke-width="14" stroke-linecap="round" data-layout-allow-overflow>{s_svg}</svg>
        <div class="kicker" id="k{i}">{e(xx['s'])}</div>
        <div class="title" id="t{i}">{e(xx['t'])}</div>
        <div class="rule" id="r{i}"></div>
        <div class="cap" id="c{i}">{e(xx['n'])}</div>
        <div class="num" id="n{i}">{i+1:02d} / {len(sc):02d}</div>
      </section>''')
    auds.append(f'      <audio id="vo{i}" src="assets/vo-{i:02d}.wav" data-start="{round(st+0.45,2)}" data-duration="{round(xx["d"],2)}" data-track-index="{2+i}" data-volume="1"></audio>')
    first=i==0
    js.append(f'''      tl.set("#sc{i}", {{ opacity: 1 }}, {st});
      tl.fromTo("#k{i}", {{ opacity: {1 if first else 0}, x: -40 }}, {{ opacity: 1, x: 0, duration: 0.3, ease: "steps(4)" }}, {st+0.05});
      tl.fromTo("#t{i}", {{ opacity: {1 if first else 0}, scale: 1.6 }}, {{ opacity: 1, scale: 1, duration: 0.32, ease: "steps(5)" }}, {st+0.1});
      tl.set("#r{i}", {{ scaleX: 0, transformOrigin: "0% 50%" }}, {st});
      tl.to("#r{i}", {{ scaleX: 1, duration: 0.5, ease: "steps(8)" }}, {st+0.45});
      tl.fromTo("#c{i}", {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "steps(5)" }}, {st+0.55});
      tl.fromTo("#n{i}", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, {st+0.3});
{"" if first else f'      tl.set("#slash", {{ x: 0 }}, {st});'+chr(10)+f'      tl.to("#slash", {{ x: 2700, duration: 0.45, ease: "power2.in" }}, {st});'}
{chr(10).join('      '+l for l in s_js)}''')
cycles=int(total/0.3)+1
page=f'''<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1920, height=1080" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      :root {{ --red:#e00000; --font-display:"League Gothic","Inter","Helvetica Neue",Arial,sans-serif; --font-body:"Inter","Helvetica Neue",Arial,sans-serif; }}
      * {{ margin:0; padding:0; box-sizing:border-box; }}
      html, body {{ margin:0; width:1920px; height:1080px; overflow:hidden; background:#000; }}
      #root {{ position:relative; width:100%; height:100%; overflow:hidden; background:#000; color:#fff; font-family:var(--font-body); }}
      .abs {{ position:absolute; }}
      .sky {{ position:absolute; left:0; bottom:0; width:1920px; height:150px; color:#fff; --win:#000; }}
      .inv-sky {{ color:#000; --win:#fff; }}
      .scene {{ position:absolute; inset:0; opacity:0; color:#fff; --bgc:#000; }}
      .scene.inv {{ color:#000; --bgc:#fff; }}
      .bgw {{ inset:0; background:#fff; }}
      .stage {{ position:absolute; left:0; top:320px; width:1920px; height:440px; }}
      .kicker {{ position:absolute; left:0; width:100%; top:60px; text-align:center; font-size:32px; font-weight:800; letter-spacing:0.45em; text-transform:uppercase; }}
      .title {{ position:absolute; left:100px; width:1720px; top:100px; text-align:center; font-family:var(--font-display); font-size:170px; line-height:1.05; white-space:nowrap; font-weight:400; text-transform:uppercase; letter-spacing:0.01em; }}
      .scene.red .title {{ color:var(--red); }}
      .rule {{ position:absolute; left:560px; width:800px; top:292px; height:10px; background:#fff; }}
      .scene.inv .rule {{ background:#000; }}
      .scene.red .rule {{ background:var(--red); }}
      .cap {{ position:absolute; left:260px; width:1400px; top:772px; text-align:center; font-size:46px; font-weight:600; line-height:1.3; }}
      .num {{ position:absolute; right:90px; top:60px; font-size:30px; font-weight:800; letter-spacing:0.2em; }}
      #rain {{ left:-300px; top:-270px; width:2520px; height:1620px; background-image:{rain}; background-size:300px 270px; background-repeat:repeat; transform:skewX(-14deg); mix-blend-mode:difference; opacity:0.45; }}
      #slash {{ left:-400px; top:-100px; width:150px; height:1300px; background:var(--red); transform:skewX(-18deg); }}
      #fade {{ inset:0; background:#000; opacity:0; }}
    </style>
  </head>
  <body>
    {defs}
    <div id="root" data-composition-id="main" data-start="0" data-duration="{total}" data-width="1920" data-height="1080">
      <svg id="sky0" class="sky clip" data-start="0" data-duration="{total}" data-track-index="20" viewBox="0 0 1920 150"><use href="#sky"/></svg>
{chr(10).join(divs)}
      <div id="rain" class="abs clip" data-start="0" data-duration="{total}" data-track-index="21"></div>
      <div id="slash" data-layout-allow-occlusion class="abs clip" data-start="0" data-duration="{total}" data-track-index="22"></div>
      <div id="fade" class="abs clip" data-start="0" data-duration="{total}" data-track-index="23"></div>
      <audio id="music" src="assets/music.wav" data-start="0" data-duration="{total}" data-track-index="30" data-volume="0.12"></audio>
{chr(10).join(auds)}
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      tl.set(".limb, .pv, .fig", {{ transformOrigin: "0px 0px" }}, 0);
      tl.set("#rain", {{ y: 0 }}, 0);
      tl.to("#rain", {{ y: 270, duration: 0.3, ease: "none", repeat: {cycles} }}, 0);
{chr(10).join(js)}
      tl.to("#fade", {{ opacity: 1, duration: 0.8, ease: "power1.inOut" }}, {round(total-0.8,2)});
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = tl;
      tl.seek(0);
    </script>
  </body>
</html>
'''
open('index.html','w').write(page); print('total',total,'bytes',len(page))
