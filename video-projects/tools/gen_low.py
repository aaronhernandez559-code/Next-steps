import json,html,random,math
SP='/tmp/claude-0/-home-user-claude-/ebc2556c-800d-54ab-a5d1-869b815a9314/scratchpad'
sc=json.load(open(SP+'/scenes.json'))
RED={3,7}
G=860          # ground line (stage coords, 1920x1080)
FS=1.55        # default figure scale
e=html.escape
t=0.0; scenes=[]
for i,x in enumerate(sc):
    dur=round(x['d']+0.9+(1.3 if i==len(sc)-1 else 0),2); scenes.append((i,round(t,2),dur,x)); t+=dur
total=round(t,2)

# ---------------- primitives ----------------
def poly(pts,cls,extra=''):
    return '<polygon points="%s" class="%s" %s/>'%(' '.join('%.1f,%.1f'%(a,b) for a,b in pts),cls,extra)
def seg(L,w0,w1,pal):
    h0,h1=w0/2,w1/2; ym=L*0.5; hm=(h0+h1)/2
    return (poly([(-h0,0),(0,0),(0,L),(-h1,L)],pal[0])+poly([(0,0),(h0,0),(hm,ym),(0,ym)],pal[1])+poly([(0,ym),(hm,ym),(h1,L),(0,L)],pal[2]))
PAL={'hero':dict(suit=('c4','c5','c6'),skin=('c2','c3','c4'),hair='c6',shirt=True,tie=True),
     'iosef':dict(suit=('c1','c2','c3'),skin=('c2','c3','c4'),hair='c5',shirt=False,tie=False),
     'viggo':dict(suit=('c3','c4','c5'),skin=('c2','c3','c4'),hair='c6',shirt=True,tie=False),
     'thug':dict(suit=('c4','c5','c6'),skin=('c3','c4','c5'),hair='c6',shirt=False,tie=False)}
def hexpts(cx,cy,r,n=8,rot=0): return [(cx+r*math.cos(rot+2*math.pi*k/n),cy+r*math.sin(rot+2*math.pi*k/n)) for k in range(n)]
def head(p,hat):
    sk=p['skin']; V=[(0,-28),(25,-14),(25,14),(0,28),(-25,14),(-25,-14)]
    s=''.join(poly([(0,0),V[k],V[(k+1)%6]],sk[k%3]) for k in range(6))
    s+=poly([(22,-4),(35,6),(22,9)],sk[1])
    s+=poly([(-26,-14),(-14,-31),(14,-31),(27,-14),(17,-7),(-26,2)],p['hair'])
    if hat: s+=poly([(-48,-26),(48,-26),(40,-17),(-40,-17)],'c6')+poly([(-27,-26),(-23,-56),(23,-56),(27,-26)],'c5')+poly([(-27,-30),(27,-30),(26,-26),(-27,-26)],'c3')
    return s
def prop_svg(prop):
    if prop=='gun': return poly([(-7,60),(7,60),(7,104),(-7,104)],'c5')+poly([(1,60),(7,60),(7,104),(1,104)],'c2')+poly([(-5,60),(5,60),(3,80),(-7,80)],'c5')
    if prop=='bat': return poly([(-6,56),(6,56),(10,176),(-10,176)],'c3')+poly([(0,56),(6,56),(10,176),(0,176)],'c2')
    if prop=='shovel': return poly([(-4,50),(4,50),(4,182),(-4,182)],'c3')+poly([(-20,182),(20,182),(12,234),(-12,234)],'c2')+poly([(0,182),(20,182),(12,234),(0,234)],'c4')
    return ''
REG=[]   # (fid,kind) for initial pose
def fig(fid,x,s=FS,flip=False,kind='hero',hat=False,prop=None):
    p=PAL[kind]; su=p['suit']; far=(('c8','c7','c6') if kind=='hero' else (su[1],su[2],su[2])); sk=p['skin']
    REG.append((fid,'fig'))
    def arm(side,pal,pr):
        hand=poly(hexpts(0,64,12,6),sk[1])
        return (f'<g transform="translate(0,-93)"><g id="{fid}-ua{side}" class="limb">{poly(hexpts(0,0,22,8,0.39),pal[1])}{poly(hexpts(0,0,13,8,0.39),pal[0])}{seg(62,34,26,pal)}'
                f'<g transform="translate(0,60)"><g id="{fid}-fa{side}" class="limb">{seg(58,25,18,pal)}{hand}{pr}</g></g></g></g>')
    def leg(side,pal):
        shoe=poly([(-12,64),(12,64),(15,77),(46,84),(46,88),(-15,88)],'c6')+poly([(-12,64),(0,64),(0,88),(-15,88)],'c5')
        return (f'<g transform="translate(0,-170)"><g id="{fid}-th{side}" class="limb">{seg(85,46,31,pal)}'
                f'<g transform="translate(0,85)"><g id="{fid}-sh{side}" class="limb">{seg(85,30,22,pal)}{shoe}</g></g></g></g>')
    # rounded torso (side view, facing +x): curved upper back, forward chest, tapered waist, sloped shoulders
    torso=(poly([(-28,0),(-31,-30),(-38,-62),(-35,-86),(-14,-104),(-2,-96),(-2,-48),(2,0)],su[2])            # back (shadow side)
           +poly([(-2,-96),(12,-104),(30,-92),(39,-68),(6,-58),(-2,-48)],su[0])                                # upper chest (lit)
           +poly([(6,-58),(39,-68),(35,-40),(27,-12),(30,0),(2,0),(-2,-48)],su[1])                             # abdomen
           +poly([(-30,-4),(32,-4),(30,30),(-28,30)],su[2])+poly([(-30,-4),(2,-4),(2,30),(-28,30)],su[1]))     # pelvis
    if p['shirt']: torso+=poly([(10,-102),(30,-92),(20,-62),(12,-70)],'c1')
    if p['tie']: torso+=poly([(18,-88),(25,-84),(27,-48),(21,-40),(17,-52)],'cr')
    torso+=poly([(-10,-100),(13,-100),(11,-116),(-8,-116)],sk[2])
    sx=-s if flip else s
    return (f'<g transform="translate({x},{G}) scale({sx},{s})"><g id="{fid}" class="fig">'
      +leg('B',far)
      +f'<g transform="translate(0,-170)"><g id="{fid}-tor" class="limb">'+arm('B',far,'')+torso+f'<g transform="translate(6,-142) scale(1.2)">{head(p,hat)}</g>'+arm('F',su,prop_svg(prop))+'</g></g>'
      +leg('F',su)+'</g></g>')
def dog(did,x,s=1.5,flip=False):
    REG.append((did,'dog')); sx=-s if flip else s
    pal=('c1','c2','c3'); pal2=('c2','c3','c4')
    def leg(n,jx,pl): return f'<g transform="translate({jx},-58)"><g id="{did}-{n}" class="limb">{seg(58,15,10,pl)}</g></g>'
    body=poly([(-52,-60),(0,-60),(0,-98),(-46,-96)],pal[0])+poly([(0,-60),(54,-64),(48,-94),(0,-98)],pal[1])+poly([(-52,-60),(54,-64),(40,-56),(-44,-54)],pal[2])
    headp=poly([(50,-92),(82,-110),(96,-90),(60,-78)],pal[1])+poly([(60,-78),(96,-90),(100,-80),(66,-70)],pal[2])+poly([(46,-96),(60,-124),(70,-96)],'c5')
    return (f'<g transform="translate({x},{G}) scale({sx},{s})"><g id="{did}" class="fig">'
      +leg('l1',-42,pal2)+leg('l3',32,pal2)+body+headp+leg('l2',-26,pal)+leg('l4',46,pal)
      +f'<g transform="translate(-48,-88)"><g id="{did}-tail" class="limb">{seg(44,9,5,pal)}</g></g></g></g>')
def glow(cx,cy,r,op=0.9,idn=None,col='glowR'): return f'<circle {"id=%s "%chr(34)+idn+chr(34)+" " if idn else ""}cx="{cx}" cy="{cy}" r="{r}" fill="url(#{col})" opacity="{op}"/>'
def box(x0,y0,w,h,top,front,side,d=24): # simple faceted crate
    return poly([(x0,y0),(x0+w,y0),(x0+w,y0+h),(x0,y0+h)],front)+poly([(x0,y0),(x0+w,y0),(x0+w+d,y0-d),(x0+d,y0-d)],top)+poly([(x0+w,y0),(x0+w+d,y0-d),(x0+w+d,y0+h-d),(x0+w,y0+h)],side)

# ---------------- backgrounds ----------------
def backdrop(i):
    r=random.Random(100+i); s=''
    for layer,(ylo,yhi,cls) in enumerate([(430,650,'c5'),(600,780,'c6')]):
        pts=[(-20,G)]; x=-20
        while x<1960:
            pts.append((x,r.randint(ylo,yhi))); x+=r.randint(70,170)
            if r.random()<0.25: pts.append((x-20,r.randint(ylo-90,ylo)))
        pts.append((1960,G)); s+=poly(pts,cls,'opacity="%s"'%(0.9 if layer==0 else 1))
    return s
def ground(i):
    r=random.Random(7+i); s=''; x=-60; k=0
    while x<1960:
        w=r.randint(190,260); y=G+r.randint(-6,6)
        s+=poly([(x,y),(x+w,y),(x+w-12,y+24),(x+12,y+24)],'c4')
        s+=poly([(x+12,y+24),(x+w-12,y+24),(x+w-24,1090),(x+24,1090)],'c5' if k%2==0 else 'c6')
        s+=f'<line x1="{x}" y1="{y}" x2="{x+w}" y2="{y}" stroke="#c9c9c9" stroke-width="2" opacity="0.55"/>'
        x+=w+r.randint(0,6); k+=1
    return s
def shards(i,zones,red=False):
    r=random.Random(300+i); s=''; ids=[]
    for k in range(6):
        zx=r.choice(zones); cx=r.randint(*zx); cy=r.randint(380,780); R=r.randint(26,70)
        ang=sorted(r.uniform(0,2*math.pi) for _ in range(5)); pts=[(R*r.uniform(0.7,1.1)*math.cos(a),R*r.uniform(0.7,1.1)*math.sin(a)) for a in ang]
        cls=['c3','c4','c5','c2']
        body=''.join(poly([(0,0),pts[j],pts[(j+1)%5]],('crd' if (red and k==1 and j%2==0) else cls[j%4])) for j in range(5))
        ids.append(f'sh{i}_{k}')
        s+=f'<g transform="translate({cx},{cy})"><g id="sh{i}_{k}" class="shard">{body}</g></g>'
    return s,ids

# ---------------- js helpers ----------------
def jp(d): return json.dumps(d)
def tw(sel,props,at,dur,ease="none"): return f'tl.to("{sel}", {jp(dict(props,duration=round(dur,3),ease=ease))}, {round(at,3)});'
def lt(sel,rot,at,dur,ease="power2.inOut"): return tw(sel,{"rotation":rot,"svgOrigin":"0 0"},at,dur,ease)
def lfr(sel,a,b,at,dur,ease="none",**kw): return f'tl.fromTo("{sel}", {jp(dict(a,svgOrigin="0 0"))}, {jp(dict(b,svgOrigin="0 0",duration=round(dur,3),ease=ease,**kw))}, {round(at,3)});'
def fr(sel,a,b,at,dur,ease="none",**kw): return f'tl.fromTo("{sel}", {jp(a)}, {jp(dict(b,duration=round(dur,3),ease=ease,**kw))}, {round(at,3)});'
def piv(px,props): return dict(props,svgOrigin=f'{px} 0')
D=lambda px,s=FS: round(px/s,1)
IDLE={'thF':5,'shF':0,'thB':-6,'shB':3,'uaF':6,'faF':-14,'uaB':-4,'faB':-18,'tor':2}
AIM={'uaF':-90,'faF':-2,'uaB':-70,'faB':-45,'tor':7,'thF':-15,'thB':17}
def pose(fid,P,at,dur=0.3,ease="power2.out"): return [lt(f"#{fid}-{k}",v,at,dur,ease) for k,v in P.items()]
def walk(fid,t0,t1,amp=28,lean=8):
    n=max(2,round((t1-t0)/0.28)); d=(t1-t0)/n; o=[]
    for part,a,b in [('thF',amp,-amp),('thB',-amp,amp),('shF',42,0),('shB',0,42),('uaF',-amp*0.7,amp*0.7),('uaB',amp*0.7,-amp*0.7)]:
        o.append(lfr(f"#{fid}-{part}",{"rotation":a},{"rotation":b,"yoyo":True,"repeat":n-1},t0,d,"sine.inOut"))
    o+=[lt(f"#{fid}-faF",-30,t0,0.2),lt(f"#{fid}-faB",-34,t0,0.2),lt(f"#{fid}-tor",lean,t0,0.2)]
    return o
def stop(fid,t1): return pose(fid,IDLE,t1+0.03,0.25)
def dwalk(did,t0,t1,amp=26):
    n=max(2,round((t1-t0)/0.22)); d=(t1-t0)/n
    return [lfr(f"#{did}-{p}",{"rotation":a},{"rotation":b,"yoyo":True,"repeat":n-1},t0,d,"sine.inOut") for p,a,b in [('l1',-amp,amp),('l4',-amp,amp),('l2',amp,-amp),('l3',amp,-amp)]]
def wag(did,t0,t1):
    n=max(2,round((t1-t0)/0.12)); d=(t1-t0)/n
    return [lfr(f"#{did}-tail",{"rotation":-38},{"rotation":38,"yoyo":True,"repeat":n-1},t0,d,"sine.inOut")]
def flash(idn,at,reps=5): return f'tl.fromTo("#{idn}", {{"opacity":0}}, {{"opacity":1,"duration":0.06,"yoyo":true,"repeat":{reps}}}, {round(at,3)});'
def muzzle(idn,x,y,dirn):  # red/white flash polygon + glow
    return (f'<g id="{idn}" opacity="0">'+glow(x+dirn*30,y,110,1)+poly([(x,y-16),(x+dirn*86,y),(x,y+16)],'cr')+poly([(x,y-8),(x+dirn*44,y),(x,y+8)],'c1')+'</g>')
def shardburst(pref,cx,cy,at):
    r=random.Random(9); s=''; js=[]
    for k in range(8):
        a=r.uniform(-math.pi,0); R=r.randint(10,24); dx=math.cos(a)*r.randint(80,220); dy=math.sin(a)*r.randint(60,200)
        s+=f'<g transform="translate({cx},{cy})"><g id="{pref}{k}" opacity="0">{poly([(0,-R),(R*0.8,R*0.6),(-R*0.8,R*0.5)],"cr" if k%2 else "crd")}</g></g>'
        js+=[f'tl.fromTo("#{pref}{k}", {{"opacity":0,"x":0,"y":0}}, {{"opacity":1,"x":{dx:.0f},"y":{dy:.0f},"duration":0.35,"ease":"power2.out"}}, {round(at,3)});',
             f'tl.to("#{pref}{k}", {{"y":{dy+160:.0f},"opacity":0,"duration":0.6,"ease":"power1.in"}}, {round(at+0.35,3)});']
    return s,js

# ---------------- scenes ----------------
def stage(i,st,dur):
    S=lambda o: st+o; E=st+dur
    svg=[];js=[]
    sh_svg,sh_ids=shards(i,[(40,420),(1500,1880)],red=(i in RED or i in (5,7,11)))
    base=backdrop(i)+ground(i)+sh_svg
    for k,idn in enumerate(sh_ids):
        sgn=1 if k%2==0 else -1
        js+=[tw("#"+idn,{"y":sgn*46,"rotation":sgn*28},S(0),dur,"sine.inOut")]
    if i==0:
        svg+=['<g transform="translate(1560,%d)"><polygon points="-14,0 14,0 8,-420 -8,-420" class="c4"/><polygon points="-8,-420 -80,-436 -80,-420 8,-408" class="c3"/><polygon points="-80,-420 -40,-414 -100,0 -200,0" fill="url(#beam)" opacity="0.5"/></g>'%G]
        svg+=[glow(1480,G-420,170,0.8,None,'glowW'),fig('w0',260)]
        js+=[tw("#w0",{"x":D(760)},S(0),dur-0.6)]+walk('w0',S(0),E-0.6)
    if i==1:
        svg+=[fig('w1',660),dog('d1',1040),'<g transform="translate(1420,%d)"><g id="box1">%s%s</g></g>'%(G,box(-60,-80,120,80,'c2','c4','c5',26),poly([(-8,-80),(8,-80),(8,0),(-8,0)],'cr')+poly([(-60,-46),(60,-46),(60,-34),(-60,-34)],'cr'))]
        n=max(2,int((dur-1.2)/0.5))
        js+=[lfr("#d1",{"y":0},{"y":-30,"yoyo":True,"repeat":n-1},S(0.6),(dur-1.2)/n,"sine.inOut")] if False else [fr("#d1",{"y":0},{"y":-28,"yoyo":True,"repeat":n-1},S(0.6),(dur-1.2)/n,"sine.inOut")]
        js+=wag('d1',S(0.6),E-0.6)+pose('w1',{'uaF':-28,'faF':-22,'tor':10},S(1.3),0.5)+[lfr("#box1",{"opacity":0,"scale":0.2},{"opacity":1,"scale":1},S(0.9),0.5,"steps(5)")]
    if i==2:
        car=''.join([poly([(-190,-28),(190,-28),(202,-70),(-202,-66)],'c4'),poly([(100,-70),(202,-70),(172,-92),(112,-96)],'c3'),poly([(-110,-70),(-70,-132),(80,-134),(125,-70)],'c5'),
                     poly([(-92,-74),(-62,-122),(-6,-124),(-6,-74)],'c6'),poly([(8,-74),(8,-124),(70,-124),(104,-74)],'c6'),poly([(-70,-132),(80,-134),(125,-70),(-110,-70)],'c2','opacity="0.12"'),
                     poly(hexpts(-122,-28,36),'c6'),poly(hexpts(-122,-28,18),'c3'),poly(hexpts(122,-28,36),'c6'),poly(hexpts(122,-28,18),'c3'),
                     poly([(-202,-62),(-188,-62),(-188,-46),(-202,-46)],'cr'),poly([(190,-60),(202,-60),(202,-46),(190,-46)],'c1')])
        svg+=[f'<g transform="translate(560,{G})"><g id="car2" class="pv">{car}</g></g>',glow(360,G-54,90,0.7),fig('i2',2010,kind='iosef',flip=True)]
        js+=[tw("#i2",{"x":D(660)},S(0.2),2.6)]+walk('i2',S(0.2),S(2.8))+stop('i2',S(2.8))+pose('i2',{'uaF':-100,'faF':-8,'tor':8},S(3.0),0.35)
    if i==3:
        b,bj=shardburst('ink3',700,G-330,S(1.45))
        svg+=[dog('d3',250),fig('w3',720),fig('i3',1150,kind='iosef',flip=True,prop='bat'),b]
        js+=pose('i3',{'uaF':-178,'faF':-22,'tor':-6},S(0.6),0.5)+pose('i3',{'uaF':-24,'faF':-4,'tor':12},S(1.3),0.12,"power4.in")
        js+=[tw("#w3",piv(0,{"rotation":-86}),S(1.4),0.35,"power2.in")]+bj+[tw("#d3",piv(0,{"rotation":-84}),S(2.4),0.4,"power2.in")]
    if i==4:
        svg+=[fig('v4',1180,s=1.4,flip=True,kind='viggo',hat=True),fig('i4',700,s=1.4,kind='iosef')]
        js+=pose('v4',{'uaF':-88,'faF':-6,'tor':6},S(0.6),0.4)+pose('i4',{'tor':-14,'uaF':14,'faF':-30},S(1.0),0.3)+[fr("#i4",{"x":0},{"x":-8,"yoyo":True,"repeat":9},S(1.5),0.08)]
    if i==5:
        mound=poly([(-140,0),(-40,-84),(0,0)],'c4')+poly([(-40,-84),(26,-104),(0,0)],'c3')+poly([(26,-104),(140,0),(0,0)],'c5')
        chest=box(-52,-72,104,72,'c3','c5','c4',22)+poly([(-52,-52),(52,-52),(52,-38),(-52,-38)],'cr')
        svg+=[fig('w5',840,prop='shovel'),f'<g transform="translate(1320,{G})"><g id="mound5" class="pv">{mound}</g></g>',
              f'<g transform="translate(1320,{G})"><g id="chest5" class="pv">{glow(0,-60,150,0.9)}{chest}</g></g>']
        n=max(2,int((dur-1.6)/0.5))
        js+=pose('w5',{'uaB':-40,'faB':-30},S(0.2),0.3)
        js+=[lfr("#w5-uaF",{"rotation":-25},{"rotation":-95,"yoyo":True,"repeat":n-1},S(0.4),(dur-1.6)/n,"sine.inOut"),lfr("#w5-tor",{"rotation":6},{"rotation":26,"yoyo":True,"repeat":n-1},S(0.4),(dur-1.6)/n,"sine.inOut")]
        js+=[lfr("#mound5",{"scaleY":0.1},{"scaleY":1},S(0.4),dur-1.6,"none"),fr("#chest5",{"opacity":0,"y":40},{"opacity":1,"y":0},E-1.1,0.5,"steps(5)")]
    if i==6:
        H=''.join([poly([(-210,-400),(150,-400),(150,0),(-210,0)],'c5'),poly([(150,-400),(214,-376),(214,-24),(150,0)],'c4'),poly([(-210,-400),(150,-400),(214,-376),(-140,-374)],'c3')])
        wins=''.join(poly([(wx,wy),(wx+44,wy),(wx+44,wy+56),(wx,wy+56)],'c1' if (wx+wy)%3 else 'c6') for wx in (-170,-100,-30,40,100) for wy in (-350,-260))
        H+=wins+poly([(-44,-120),(44,-120),(44,0),(-44,0)],'c6')+poly([(-34,-110),(34,-110),(34,0),(-34,0)],'c2','opacity="0.5"')+poly([(-130,-372),(80,-372),(80,-340),(-130,-340)],'cr')
        svg+=[f'<g transform="translate(1540,{G})">{glow(-24,-356,260,0.8)}<g id="hot6" class="pv">{H}</g></g>',fig('w6',240)]
        js+=[tw("#w6",{"x":D(1090)},S(0.2),dur-1.7)]+walk('w6',S(0.2),E-1.5)+[tw("#w6",{"opacity":0},E-1.5,0.4)]
    if i==7:
        bag=poly([(-72,0),(0,0),(0,-132),(-92,-72)],'c3')+poly([(0,0),(72,0),(92,-72),(0,-132)],'c4')+poly([(-44,-146),(0,-146),(0,-132),(-92,-72)],'c2')+poly([(0,-146),(44,-146),(52,-170),(-52,-170),(-44,-146)],'c3')+'<text x="0" y="-38" text-anchor="middle" font-size="110" fill="#e00000" font-family="League Gothic">$</text>'
        svg+=[f'<g transform="translate(960,{G})">{glow(0,-80,230,0.85)}<g id="bag7" class="pv">{bag}</g></g>',
              fig('a7',470,kind='thug'),fig('b7',700,s=1.4,kind='viggo',hat=True),fig('g7',1220,s=1.4,flip=True,kind='viggo',hat=True),fig('d7',1450,flip=True,kind='thug')]
        for fid,lean in (('a7',9),('b7',9),('g7',9),('d7',9)): js+=pose(fid,{'tor':lean},S(0.8),0.5)
        js+=[lfr("#bag7",{"opacity":0,"scale":0.2},{"opacity":1,"scale":1},S(0.5),0.5,"steps(5)")]
        for k in range(8):
            svg.append(f'<text id="dol7{k}" x="{300+k*190}" y="450" font-size="96" fill="#e00000" font-family="League Gothic" opacity="0">$</text>')
            js.append(fr(f"#dol7{k}",{"y":0,"opacity":1},{"y":400,"opacity":1},S(0.5+0.35*k),1.5,"none"))
    if i==8:
        svg+=[fig('w8',960,prop='gun'),fig('l8',-120,kind='thug'),fig('m8',-320,kind='thug'),fig('q8',2010,kind='thug',flip=True),fig('s8',2300,kind='thug',flip=True),
              muzzle('fl8a',1190,449,1),muzzle('fl8b',730,449,-1)]
        js+=pose('w8',AIM,S(0.4),0.3)
        js+=[tw("#q8",{"x":D(610)},S(0.5),1.0)]+walk('q8',S(0.5),S(1.5),34)+[flash("fl8a",S(1.45)),tw("#q8",piv(D(610),{"rotation":-86}),S(1.55),0.3,"power2.in")]
        js+=[tw("#s8",{"x":D(820)},S(0.5),1.5)]+walk('s8',S(0.5),S(2.0),34)+[tw("#s8",piv(D(820),{"rotation":-86}),S(2.05),0.3,"power2.in")]
        js+=[tw("#w8",piv(0,{"scaleX":-1}),S(2.4),0.01),flash("fl8b",S(2.5))]
        js+=[tw("#l8",{"x":D(640)},S(1.8),1.2)]+walk('l8',S(1.8),S(3.0),34)+[tw("#l8",piv(D(640),{"rotation":-86}),S(3.0),0.3,"power2.in")]
        js+=[tw("#m8",{"x":D(760)},S(2.0),1.4)]+walk('m8',S(2.0),S(3.4),34)+[flash("fl8b",S(3.1),3),tw("#m8",piv(D(760),{"rotation":-86}),S(3.4),0.3,"power2.in")]
    if i==9:
        posts=''.join(poly([(px,G),(px+18,G),(px+18,G+80),(px,G+80)],'c5') for px in range(140,1900,300))
        svg+=[posts+box(180,G-110,120,110,'c3','c5','c4',26)+box(1640,G-130,140,130,'c3','c5','c4',26),fig('w9',640,prop='gun'),fig('v9',1300,s=1.4,flip=True,kind='viggo',hat=True,prop='gun'),
              muzzle('fl9a',890,449,1),muzzle('fl9b',1076,489,-1),glow(960,G-180,420,0.35,None,'glowW')]
        js+=pose('w9',AIM,S(0.5),0.3)
        js+=pose('v9',{'uaF':-90,'faF':-2,'uaB':-66,'faB':-50,'tor':6},S(0.8),0.3)
        js+=[flash("fl9b",S(1.8)),flash("fl9a",S(2.4)),tw("#v9",piv(0,{"rotation":-86}),S(3.2),0.35,"power2.in")]+pose('w9',{'tor':16},S(2.2),0.4)
    if i==10:
        house=''.join([poly([(-150,-210),(150,-210),(150,0),(-150,0)],'c5'),poly([(150,-210),(200,-190),(200,-12),(150,0)],'c4'),poly([(-170,-210),(0,-320),(170,-210)],'c3'),poly([(0,-320),(220,-196),(170,-210)],'c2'),
                       poly([(-34,-120),(34,-120),(34,0),(-34,0)],'c6'),poly([(70,-170),(120,-170),(120,-116),(70,-116)],'cr')])
        svg+=[f'<g transform="translate(1690,{G})">{glow(95,-143,170,0.85)}<g id="home10" class="pv">{house}</g></g>',fig('w10',200),dog('d10',440)]
        js+=[tw("#w10",{"x":D(1000)},S(0.2),dur-0.8)]+walk('w10',S(0.2),E-0.6,22,13)
        js+=[tw("#d10",{"x":D(1000,1.5)},S(0.2),dur-0.8)]+dwalk('d10',S(0.2),E-0.6)+wag('d10',S(0.2),E-0.6)
    if i==11:
        moon=''.join(poly([(960,520),hexpts(960,520,190,6,math.pi/6)[k],hexpts(960,520,190,6,math.pi/6)[(k+1)%6]],'cr' if k%2 else 'crd') for k in range(6))
        svg+=[glow(960,520,560,0.9),f'<g id="moon11">{moon}</g>',fig('w11',960,s=1.5,prop='gun')]
        js+=[fr("#moon11",{"opacity":0},{"opacity":1},S(0.2),0.6,"steps(6)")]+pose('w11',{'uaF':8,'faF':-6,'tor':1},S(0.4),0.4)
    camjs=[fr(f"#cam{i}",{"scale":1,"x":0},{"scale":1.045,"x":-14},S(0),dur,"none",svgOrigin="960 640")]
    return base,''.join(svg),js+camjs

divs=[];auds=[];js=[]
for i,st,dur,xx in scenes:
    cls='scene clip'+(' red' if i in RED else '')
    b,s_svg,s_js=stage(i,st,dur)
    divs.append(f'''      <section id="sc{i}" class="{cls}" data-start="{st}" data-duration="{dur}" data-track-index="{i%2}">
        <svg class="stage" viewBox="0 0 1920 1080" data-layout-allow-overflow><g id="cam{i}">{b}{s_svg}</g></svg>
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

# initial poses for every figure
init=[]
for fid,kind in REG:
    if kind=='fig':
        for k,v in IDLE.items(): init.append(f'tl.set("#{fid}-{k}", {{"rotation":{v},"svgOrigin":"0 0"}}, 0);')
    else:
        for k in ('l1','l2','l3','l4','tail'): init.append(f'tl.set("#{fid}-{k}", {{"rotation":0,"svgOrigin":"0 0"}}, 0);')
# dust
dr=random.Random(42); dust=''; dustjs=[]
for k in range(40):
    x=dr.randint(0,1920); y=dr.randint(120,1000); rad=dr.choice([1.5,2,2.5,3.5]); op=dr.choice([0.25,0.4,0.6])
    dust+=f'<circle id="du{k}" cx="{x}" cy="{y}" r="{rad}" fill="#fff" opacity="{op}"/>'
    per=7+k%6; dustjs.append(f'tl.to("#du{k}", {{"y":-360,"x":{dr.randint(-70,70)},"duration":{per},"ease":"none","repeat":{int(total/per)}}}, 0);')
cycles=0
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
      #root {{ position:relative; width:100%; height:100%; overflow:hidden; color:#fff; font-family:var(--font-body);
        background: radial-gradient(1300px 800px at 50% 40%, #34343a 0%, #17171a 55%, #050506 100%); }}
      .abs {{ position:absolute; }}
      .c1{{fill:#ececec}} .c2{{fill:#b4b4b4}} .c3{{fill:#7c7c7c}} .c4{{fill:#4a4a4c}} .c5{{fill:#262628}} .c6{{fill:#101011}}
      .cr{{fill:#e00000}} .crd{{fill:#8c0a0a}} .c7{{fill:#4a0808}} .c8{{fill:#a50d0d}}
      .fig polygon, .pv polygon, .shard polygon {{ stroke:rgba(255,255,255,0.3); stroke-width:1.4; stroke-linejoin:round; }}
      .scene {{ position:absolute; inset:0; opacity:0; }}
      .stage {{ position:absolute; left:0; top:0; width:1920px; height:1080px; }}
      .kicker {{ position:absolute; left:0; width:100%; top:60px; text-align:center; font-size:32px; font-weight:800; letter-spacing:0.45em; text-transform:uppercase; color:var(--red); }}
      .title {{ position:absolute; left:100px; width:1720px; top:100px; text-align:center; font-family:var(--font-display); font-size:170px; line-height:1.05; white-space:nowrap; font-weight:400; text-transform:uppercase; letter-spacing:0.01em; text-shadow:0 4px 24px rgba(0,0,0,0.7); }}
      .scene.red .title {{ color:var(--red); }}
      .rule {{ position:absolute; left:560px; width:800px; top:292px; height:8px; background:#fff; }}
      .scene.red .rule {{ background:var(--red); }}
      .cap {{ position:absolute; left:260px; width:1400px; top:900px; text-align:center; font-size:46px; font-weight:600; line-height:1.3; text-shadow:0 2px 14px rgba(0,0,0,0.9); }}
      .num {{ position:absolute; right:90px; top:60px; font-size:30px; font-weight:800; letter-spacing:0.2em; }}
      #vig {{ inset:0; background: radial-gradient(ellipse at 50% 50%, rgba(0,0,0,0) 45%, rgba(0,0,0,0.78) 100%); }}
      #slash {{ left:-400px; top:-100px; width:150px; height:1300px; background:var(--red); transform:skewX(-18deg); }}
      #fade {{ inset:0; background:#000; opacity:0; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{total}" data-width="1920" data-height="1080">
      <svg width="0" height="0" style="position:absolute"><defs>
        <radialGradient id="glowR"><stop offset="0" stop-color="#ff1a1a" stop-opacity="0.75"/><stop offset="0.45" stop-color="#e00000" stop-opacity="0.28"/><stop offset="1" stop-color="#e00000" stop-opacity="0"/></radialGradient>
        <radialGradient id="glowW"><stop offset="0" stop-color="#ffffff" stop-opacity="0.45"/><stop offset="0.5" stop-color="#ffffff" stop-opacity="0.12"/><stop offset="1" stop-color="#ffffff" stop-opacity="0"/></radialGradient>
        <linearGradient id="beam" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="0.6"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
      </defs></svg>
{chr(10).join(divs)}
      <svg id="dust" class="abs clip" data-start="0" data-duration="{total}" data-track-index="20" viewBox="0 0 1920 1080" style="left:0;top:0;width:1920px;height:1080px" data-layout-allow-overflow>{dust}</svg>
      <div id="vig" data-layout-allow-occlusion class="abs clip" data-start="0" data-duration="{total}" data-track-index="21"></div>
      <div id="slash" data-layout-allow-occlusion class="abs clip" data-start="0" data-duration="{total}" data-track-index="22"></div>
      <div id="fade" class="abs clip" data-start="0" data-duration="{total}" data-track-index="23"></div>
      <audio id="music" src="assets/music.wav" data-start="0" data-duration="{total}" data-track-index="30" data-volume="0.12"></audio>
{chr(10).join(auds)}
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
{chr(10).join('      '+l for l in init)}
{chr(10).join('      '+l for l in dustjs)}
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
