import json,random,math
SP='/tmp/claude-0/-home-user-claude-/ebc2556c-800d-54ab-a5d1-869b815a9314/scratchpad'
src=open(SP+'/gen_low.py').read().split("# ---------------- scenes ----------------")[0]
# head becomes its own rotating joint
src=src.replace('<g transform=\\"translate(6,-142) scale(1.2)\\">{head(p,hat)}</g>','X')  # no-op safety
old="<g transform=\"translate(6,-142) scale(1.2)\">{head(p,hat)}</g>"
assert old in src
src=src.replace(old,"<g transform=\"translate(6,-142)\"><g id=\"{fid}-head\" class=\"limb\"><g transform=\"scale(1.2)\">{head(p,hat)}</g></g></g>")
src=src.replace("'uaB':-4,'faB':-18,'tor':2}","'uaB':-4,'faB':-18,'tor':2,'head':0}")
ns={}; exec(src,ns)
globals().update({k:v for k,v in ns.items() if not k.startswith('__')})
T=10.0
js=[];svg=[]
# ---- stage ----
base=backdrop(0)+ground(0)
sh_svg,sh_ids=shards(0,[(40,420),(1500,1880)],red=True)
base+=sh_svg
for k,idn in enumerate(sh_ids): js.append(tw("#"+idn,{"y":(46 if k%2==0 else -46),"rotation":(28 if k%2==0 else -28)},0,T,"sine.inOut"))
svg.append(glow(960,520,560,0.0,'moonglow'))  # red glow for hero beat (faded in later)
moon=''.join(poly([(960,520),hexpts(960,520,190,6,math.pi/6)[k],hexpts(960,520,190,6,math.pi/6)[(k+1)%6]],'cr' if k%2 else 'crd') for k in range(6))
svg.append(f'<g id="moon" opacity="0">{moon}</g>')
svg.append(fig('w',220,prop='gun'))
svg.append(fig('e1',2060,kind='thug',flip=True))
svg.append(fig('e2',-220,kind='thug'))
fa,fbb=shardburst('hit1',1400,520,4.7); fc,fd=shardburst('hit2',520,520,7.2)
svg+= [fa,fc]
# flashes: right tip & left tip
svg.append(muzzle('flR',1250,492,1)); svg.append(muzzle('flL',670,492,-1))
js+=fbb+fd

# ---- helpers specific to this demo ----
def walk2(fid,t0,t1,amp=32,lean=10,step=0.34,bob=9,sway=4):
    n=max(2,round((t1-t0)/step)); d=(t1-t0)/n; o=[]
    for part,a,b in [('thF',amp,-amp),('thB',-amp,amp),('shF',46,0),('shB',0,46),('uaF',-amp*0.8,amp*0.8),('uaB',amp*0.8,-amp*0.8)]:
        o.append(lfr(f"#{fid}-{part}",{"rotation":a},{"rotation":b,"yoyo":True,"repeat":n-1},t0,d,"sine.inOut"))
    # hip sway / shoulder counter-rotation + head nod
    o.append(lfr(f"#{fid}-tor",{"rotation":lean-sway},{"rotation":lean+sway,"yoyo":True,"repeat":n-1},t0,d,"sine.inOut"))
    o.append(lfr(f"#{fid}-head",{"rotation":-3},{"rotation":3,"yoyo":True,"repeat":n-1},t0,d,"sine.inOut"))
    o+= [lt(f"#{fid}-faF",-34,t0,0.2),lt(f"#{fid}-faB",-38,t0,0.2)]
    # vertical bob: two bumps per full stride (one per step)
    o.append(f'tl.fromTo("#{fid}", {{"y":0}}, {{"y":{-bob},"duration":{round(d/2,3)},"ease":"sine.out","yoyo":true,"repeat":{2*n-1}}}, {round(t0,3)});')
    return o
LUNGE={'thF':-40,'shF':58,'thB':30,'shB':5,'tor':14,'uaF':-104,'faF':-2,'uaB':-86,'faB':-48,'head':-4}
def recoil(fid,at,xcur,sgn=-1,kick=14):
    o=[tw(f"#{fid}-uaF",{"rotation":-104-kick,"svgOrigin":"0 0"},at,0.05,"power4.out"),tw(f"#{fid}-uaF",{"rotation":-104,"svgOrigin":"0 0"},at+0.06,0.2,"power2.out"),
       tw(f"#{fid}-faF",{"rotation":-12,"svgOrigin":"0 0"},at,0.05,"power4.out"),tw(f"#{fid}-faF",{"rotation":-2,"svgOrigin":"0 0"},at+0.06,0.2,"power2.out"),
       tw(f"#{fid}-uaB",{"rotation":-86-kick*0.6,"svgOrigin":"0 0"},at,0.05,"power4.out"),tw(f"#{fid}-uaB",{"rotation":-86,"svgOrigin":"0 0"},at+0.06,0.2,"power2.out"),
       tw(f"#{fid}-tor",{"rotation":8,"svgOrigin":"0 0"},at,0.05,"power4.out"),tw(f"#{fid}-tor",{"rotation":14,"svgOrigin":"0 0"},at+0.06,0.25,"power2.out"),
       tw(f"#{fid}-head",{"rotation":-11,"svgOrigin":"0 0"},at,0.05,"power4.out"),tw(f"#{fid}-head",{"rotation":-4,"svgOrigin":"0 0"},at+0.06,0.25,"power2.out"),
       tw(f"#{fid}",{"x":round(xcur+sgn*5,1)},at,0.05,"power4.out"),tw(f"#{fid}",{"x":xcur},at+0.06,0.25,"power2.out"),
       tw("#shake",{"x":sgn*-1*7},at,0.04,"power4.out"),tw("#shake",{"x":0},at+0.05,0.18,"power2.out")]
    return o
W0=D(740)   # Wick walks from 220 to 960
# 1. walk (0.2-3.0) with bob / sway
js+= [tw("#w",{"x":W0},0.2,2.8)]+walk2('w',0.2,3.0)
# enemy 1 walks in from the right (flipped), then stands
E1=D(660)
js+= [tw("#e1",{"x":E1},1.6,1.9)]+walk2('e1',1.6,3.5,28,8,0.36,7,3)+pose('e1',IDLE,3.53,0.25)
# 2. draw: stop walking, drop into lunge (hips lower, knees bend)
js+= pose('w',LUNGE,3.0,0.4,"power3.out")+[tw("#w",{"y":25},3.0,0.4,"power3.out")]
js+= [tw("#w",{"x":W0},3.0,0.01)] if False else []
# shots at 3.65, 4.15, 4.65 with recoil + flash + enemy hit on last
for k,tt in enumerate([3.65,4.15,4.65]):
    js+= recoil('w',tt,W0,-1)+[flash("flR",tt,1)]
js+= [tw("#e1",{"y":-34},4.7,0.14,"power2.out")]+pose('e1',{'tor':-18,'uaF':-120,'uaB':-100,'thF':-14,'thB':20},4.7,0.14)
js+= [tw("#e1",piv(E1,{"rotation":-86}),4.84,0.32,"power2.in"),tw("#e1",{"y":0},4.84,0.32,"power2.in")]
# 3. hop-turn then fire left at the runner
js+= [tw("#w",{"y":-18},5.65,0.16,"power2.out"),tw("#w",piv(W0,{"scaleX":-1}),5.78,0.01),tw("#w",{"y":25},5.81,0.16,"power2.in")]
js+= [tw("#e2",{"x":D(740)},5.0,1.9)]+walk2('e2',5.0,6.9,42,12,0.24,12,4)
# recoil direction after the turn is mirrored (screen +x is backward)
for tt in (6.6,7.1):
    js+= recoil('w',tt,W0,+1)+[flash("flL",tt,1)]
js+= [tw("#e2",{"y":-34},7.15,0.14,"power2.out")]+pose('e2',{'tor':-18,'uaF':-120,'uaB':-100,'thF':-14,'thB':20},7.15,0.14)
js+= [tw("#e2",piv(D(740),{"rotation":-86}),7.29,0.32,"power2.in"),tw("#e2",{"y":0},7.29,0.32,"power2.in")]
# 4. hero stance: gun lowers, wide stance, head tilt, red moon rises, camera pushes in
js+= pose('w',{'thF':-16,'shF':0,'thB':17,'shB':0,'tor':-2,'uaF':10,'faF':-8,'uaB':-6,'faB':-14,'head':-7},8.0,0.7,"power2.inOut")+[tw("#w",{"y":2},8.0,0.7,"power2.inOut")]
js+= [tw("#moon",{"opacity":1},8.2,0.7,"steps(7)"),tw("#moonglow",{"opacity":0.9},8.2,0.7)]
# camera: slow push-in over the clip + subtle drift
js+= [tw("#cam",{"scale":1.07,"x":-18,"svgOrigin":"960 640"},0,T,"none")]
# labels
labels=[(0.15,3.0,"1  WALK  —  vertical bob, hip sway, shoulder counter-swing, head nod"),(3.05,5.5,"2  DRAW & FIRE  —  lunge stance, recoil on every shot, camera shake"),(5.6,8.0,"3  HOP-TURN  —  spin, fire, knock-back"),(8.05,9.4,"4  HERO POSE  —  wide stance, head tilt, red glow")]
lab_html=''.join(f'<div id="lab{k}" class="lab abs clip" data-start="0" data-duration="{T}" data-track-index="{3+k}">{html.escape(tx)}</div>' for k,(a,b,tx) in enumerate(labels))
for k,(a,b,tx) in enumerate(labels):
    js+= [f'tl.set("#lab{k}", {{"opacity":0}}, 0);',tw(f"#lab{k}",{"opacity":1},a,0.2),tw(f"#lab{k}",{"opacity":0},b,0.2)]
# initial poses
init=[]
for fid,kind in REG:
    for k,v in IDLE.items(): init.append(f'tl.set("#{fid}-{k}", {{"rotation":{v},"svgOrigin":"0 0"}}, 0);')
# audio
shots=[3.65,4.15,4.65,6.6,7.1]
aud=''.join(f'<audio id="gun{k}" src="assets/gun.wav" data-start="{t}" data-duration="0.45" data-track-index="{10+k}" data-volume="0.7"></audio>' for k,t in enumerate(shots))
aud+=''.join(f'<audio id="thud{k}" src="assets/thud.wav" data-start="{t}" data-duration="0.4" data-track-index="{20+k}" data-volume="0.8"></audio>' for k,t in enumerate([5.1,7.55]))
aud+=f'<audio id="music" src="assets/music10.wav" data-start="0" data-duration="{T}" data-track-index="30" data-volume="0.35"></audio>'
# dust
dr=random.Random(42); dust=''; dustjs=[]
for k in range(40):
    x=dr.randint(0,1920); y=dr.randint(120,1000); rad=dr.choice([1.5,2,2.5,3.5]); op=dr.choice([0.25,0.4,0.6])
    dust+=f'<circle id="du{k}" cx="{x}" cy="{y}" r="{rad}" fill="#fff" opacity="{op}"/>'
    per=7+k%6; dustjs.append(f'tl.to("#du{k}", {{"y":-360,"x":{dr.randint(-70,70)},"duration":{per},"ease":"none","repeat":{int(T/per)}}}, 0);')
page=f'''<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1920, height=1080" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      :root {{ --red:#e00000; --font-body:"Inter","Helvetica Neue",Arial,sans-serif; }}
      * {{ margin:0; padding:0; box-sizing:border-box; }}
      html, body {{ margin:0; width:1920px; height:1080px; overflow:hidden; background:#000; }}
      #root {{ position:relative; width:100%; height:100%; overflow:hidden; color:#fff; font-family:var(--font-body);
        background: radial-gradient(1300px 800px at 50% 40%, #34343a 0%, #17171a 55%, #050506 100%); }}
      .abs {{ position:absolute; }}
      .c1{{fill:#ececec}} .c2{{fill:#b4b4b4}} .c3{{fill:#7c7c7c}} .c4{{fill:#4a4a4c}} .c5{{fill:#262628}} .c6{{fill:#101011}}
      .cr{{fill:#e00000}} .crd{{fill:#8c0a0a}} .c7{{fill:#4a0808}} .c8{{fill:#a50d0d}}
      .fig polygon, .pv polygon, .shard polygon {{ stroke:rgba(255,255,255,0.3); stroke-width:1.4; stroke-linejoin:round; }}
      .stage {{ position:absolute; left:0; top:0; width:1920px; height:1080px; }}
      #tag {{ left:0; width:100%; top:56px; text-align:center; font-size:32px; font-weight:800; letter-spacing:0.45em; text-transform:uppercase; color:var(--red); text-shadow:0 2px 14px rgba(0,0,0,0.9); }}
      .lab {{ left:160px; width:1600px; top:930px; text-align:center; font-size:44px; font-weight:700; line-height:1.3; text-shadow:0 2px 14px rgba(0,0,0,0.95); }}
      #vig {{ inset:0; background: radial-gradient(ellipse at 50% 50%, rgba(0,0,0,0) 45%, rgba(0,0,0,0.78) 100%); }}
      #fade {{ inset:0; background:#000; opacity:0; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{T}" data-width="1920" data-height="1080">
      <svg width="0" height="0" style="position:absolute"><defs>
        <radialGradient id="glowR"><stop offset="0" stop-color="#ff1a1a" stop-opacity="0.75"/><stop offset="0.45" stop-color="#e00000" stop-opacity="0.28"/><stop offset="1" stop-color="#e00000" stop-opacity="0"/></radialGradient>
        <radialGradient id="glowW"><stop offset="0" stop-color="#ffffff" stop-opacity="0.45"/><stop offset="0.5" stop-color="#ffffff" stop-opacity="0.12"/><stop offset="1" stop-color="#ffffff" stop-opacity="0"/></radialGradient>
      </defs></svg>
      <svg class="stage clip" data-start="0" data-duration="{T}" data-track-index="0" viewBox="0 0 1920 1080" data-layout-allow-overflow><g id="shake"><g id="cam">{base}{''.join(svg)}</g></g></svg>
      <svg id="dust" class="abs clip" data-start="0" data-duration="{T}" data-track-index="1" viewBox="0 0 1920 1080" style="left:0;top:0;width:1920px;height:1080px" data-layout-allow-overflow>{dust}</svg>
      <div id="vig" data-layout-allow-occlusion class="abs clip" data-start="0" data-duration="{T}" data-track-index="2"></div>
      <div id="tag" class="abs clip" data-start="0" data-duration="{T}" data-track-index="8">Body motion test</div>
      {lab_html}
      <div id="fade" class="abs clip" data-start="0" data-duration="{T}" data-track-index="9"></div>
      {aud}
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
{chr(10).join('      '+l for l in init)}
{chr(10).join('      '+l for l in dustjs)}
{chr(10).join('      '+l for l in js)}
      tl.to("#fade", {{ opacity: 1, duration: 0.7, ease: "power1.inOut" }}, {T-0.7});
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = tl;
      tl.seek(0);
    </script>
  </body>
</html>
'''
open('index.html','w').write(page); print('bytes',len(page))
