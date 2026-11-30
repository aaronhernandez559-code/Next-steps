"""Builds index.html (vertical 1080x1920) for the gothic-luxe DORIAN trailer.  Run from anywhere: python3 tools/gen_gothic.py"""
import json, math, os, random, sys, html
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE); os.chdir(ROOT)
from lux import *

sc = json.load(open('tools/script.json'))
TITLE, END = 14, 15
t = 0.0
for i, x in enumerate(sc):
    x['dur'] = round(x['d'] + 0.9, 2) if x['n'] else 3.6
    if i == TITLE: x['dur'] = round(x['d'] + 2.4, 2)
    x['st'] = round(t, 2); t += x['dur']
TOTAL = round(t, 2)
TAGS = {
    0: ("Dorian Gray", "24 \u00b7 wants to be famous"),
    1: ("The problem", "Almost nobody sees him"),
    2: ("Lord Henry", "Billionaire \u00b7 \u201cbeauty is currency\u201d"),
    3: ("Basil & Portrait", "App designer \u00b7 builds perfect avatars"),
    4: ("The fear", "Dorian is terrified of getting old"),
    5: ("The wish", "The avatar takes every flaw"),
    6: ("It works", "His posts explode overnight"),
    7: ("Fame", "10 million followers \u00b7 he never ages"),
    8: ("The catch", "Every lie cracks the avatar"),
    9: ("Sibyl", "Streamer \u00b7 he deletes her account"),
    10: ("The secret", "A locked folder \u00b7 the avatar rots"),
    11: ("Basil finds it", "He sees what his app became"),
    12: ("The decision", "Delete the avatar?"),
    13: ("Bound together", "What happens to one happens to the other"),
}
MARKS = []   # (time, kind) sound-effect marks for tools/make_score.py
# scene index -> art builder (builders keep their original numbers) and the duration its offsets were authored for
MAP = [0, 1, 2, 3, 14, 4, 5, 6, 7, 8, 9, 10, 11, 15, 12, 13]
OLD = {0: 3.0, 1: 5.57, 2: 6.23, 3: 5.83, 4: 4.57, 5: 3.0, 6: 5.49, 7: 4.25, 8: 3.0, 9: 4.59, 10: 3.0, 11: 3.0, 12: 3.6, 13: 3.6, 14: 6.0, 15: 6.0}
def jp(d): return json.dumps(d)
def tw(sel, props, at, dur, ease='none'): return f'tl.to("{sel}", {jp(dict(props, duration=round(dur,3), ease=ease))}, {round(at,3)});'
def fr(sel, a, b, at, dur, ease='none', **kw): return f'tl.fromTo("{sel}", {jp(a)}, {jp(dict(b, duration=round(dur,3), ease=ease, **kw))}, {round(at,3)});'
def st_(sel, props, at): return f'tl.set("{sel}", {jp(props)}, {round(at,3)});'
def O(origin, **kw): return dict(kw, svgOrigin=origin)

def flicker(cid, h, t0, dur):
    n = max(2, int(dur/0.14))
    return [fr(f'#{cid}fl', O(f'0 {-h-6}', scaleY=0.9, scaleX=0.95), O(f'0 {-h-6}', scaleY=1.1, scaleX=1.05), t0, 0.14, 'sine.inOut', yoyo=True, repeat=n),
            fr(f'#{cid}g', {'opacity': 0.7}, {'opacity': 1.0}, t0, 0.21, 'sine.inOut', yoyo=True, repeat=int(dur/0.21))]

def flashes(prefix, pts, t0, dur, every=0.5):
    s = ''; js = []
    for k, (x, y) in enumerate(pts):
        s += f'<circle id="{prefix}{k}" cx="{x}" cy="{y}" r="95" fill="url(#whiteG)" opacity="0"/>'
        t = t0 + 0.13*k
        while t < t0 + dur - 0.2:
            js.append(f'tl.fromTo("#{prefix}{k}", {{"opacity":0}}, {{"opacity":1,"duration":0.06,"yoyo":true,"repeat":1}}, {round(t,3)});')
            t += every + 0.07*(k % 3)
    return s, js

def gala(i, st, dur, counter=False):
    """ballroom: chandelier, crowd with phones flashing, Dorian in the spotlight"""
    svg = [wall(i), bokeh(i, 22), chandelier(f'ch{i}', 540, 90, 1.0),
           f'<polygon points="470,430 610,430 800,1720 280,1720" fill="url(#beamG)" opacity="0.28"/>',
           '<rect x="0" y="1560" width="1080" height="360" fill="url(#floorG)"/>',
           '<ellipse cx="540" cy="1700" rx="360" ry="40" fill="#ffc063" opacity="0.18" filter="url(#blur16)"/>']
    js = []
    pts = []
    guests = [(90, 'm'), (235, 'w'), (385, 'm'), (700, 'w'), (845, 'm'), (990, 'w')]
    for k, (x, kind) in enumerate(guests):
        s = 0.62; y = 1580
        ph = k % 2 == 0
        fl = x > 540
        if kind == 'm': svg.append(man(f'g{i}_{k}', x, y, s, phone=ph, fill='#0a0d13', flip=fl)); pts.append((x + (-1 if fl else 1)*112*s, y - 546*s))
        else: svg.append(woman(f'g{i}_{k}', x, y, s, phone=ph, fill='#0a0d13', flip=fl)); pts.append((x + (-1 if fl else 1)*102*s, y - 526*s))
        js.append(fr(f'#g{i}_{k}', {'y': 0}, {'y': -7, 'yoyo': True, 'repeat': int(dur/0.45), 'duration': 0.45, 'ease': 'sine.inOut'}, st + 0.05*k, 0.45) if False else
                  f'tl.fromTo("#g{i}_{k}", {{"y":0}}, {{"y":-7,"duration":0.45,"ease":"sine.inOut","yoyo":true,"repeat":{int(dur/0.45)}}}, {round(st+0.05*k,3)});')
    fs, fj = flashes(f'fl{i}_', pts, st + 0.3, dur - 0.3, 0.55); svg.append(fs); js += fj
    svg.append(man(f'dor{i}', 540, 1740, 1.35, hat=False, phone=True, fill='#0c1018', rim='#f0c070'))
    js.append(f'tl.fromTo("#dor{i}", {{"y":0}}, {{"y":-5,"duration":0.6,"ease":"sine.inOut","yoyo":true,"repeat":{int(dur/0.6)}}}, {round(st,3)});')
    return svg, js

def stage(idx, st, dur):
    i = MAP[idx]
    scale = dur / OLD[i]
    S = lambda o: st + o*scale; E = st + dur
    svg = []; js = []
    if i in (0, 6):
        svg, js = gala(i, st, dur)
        if i == 6:
            vals = ['212', '1.4K', '88K', '2.1M', '10M']; times = [0.1, 1.0, 1.9, 2.8, 3.6]
            for k, v in enumerate(vals):
                svg.append(f'<text id="cnt6_{k}" x="540" y="760" text-anchor="middle" font-size="330" font-family="League Gothic" fill="url(#goldText)" stroke="#2b1a06" stroke-width="3" opacity="0">{v}</text>')
                js.append(st_(f'#cnt6_{k}', {'opacity': 1}, S(times[k])))
                if k: js.append(st_(f'#cnt6_{k-1}', {'opacity': 0}, S(times[k])))
            svg.append('<text id="cnt6lab" x="540" y="830" text-anchor="middle" font-size="46" font-weight="800" letter-spacing="14" fill="#fff" font-family="Inter" opacity="0">FOLLOWERS</text>')
            js.append(st_('#cnt6lab', {'opacity': 1}, S(0.1)))
            r = random.Random(6)
            for k in range(22):
                x = r.randint(40, 1040); c = r.choice(['#e9c46a', '#fff0b8', '#c8963a'])
                svg.append(f'<g transform="translate({x},0)"><rect id="cf6_{k}" x="-7" y="-14" width="14" height="22" fill="{c}" opacity="0"/></g>')
                js.append(f'tl.fromTo("#cf6_{k}", {{"y":-20,"opacity":1,"rotation":0}}, {{"y":1950,"opacity":1,"rotation":{r.randint(-540,540)},"duration":{r.uniform(2.2,3.4):.2f},"ease":"none"}}, {round(S(0.3+0.16*k),3)});')
        for t in ([0.5, 0.9, 1.3, 1.7] if i == 0 else [0.4 + 0.3*k for k in range(11)]): pass
    if i == 1:
        arch = 'M230,1260 L230,640 C230,470 380,400 540,400 C700,400 850,470 850,640 L850,1260 Z'
        svg += [wall(i), f'<clipPath id="win1"><path d="{arch}"/></clipPath>',
                f'<path d="{arch}" fill="#08121c" stroke="url(#goldF)" stroke-width="22"/>',
                f'<g clip-path="url(#win1)"><rect x="230" y="400" width="620" height="860" fill="url(#paintBg)"/>{bokeh(i, 26, warm=False, y0=520, y1=1200)}']
        r = random.Random(11)
        for k in range(26):
            x = r.randint(240, 840)
            svg.append(f'<line id="rn1_{k}" x1="{x}" y1="380" x2="{x-10}" y2="440" stroke="#bfe3ff" stroke-width="3" opacity="0.5"/>')
            js.append(f'tl.fromTo("#rn1_{k}", {{"y":0}}, {{"y":880,"duration":{r.uniform(0.55,0.9):.2f},"ease":"none","repeat":{int(dur/0.6)}}}, {round(S(r.uniform(0,0.5)),3)});')
        svg.append('</g>')
        svg.append(f'<line x1="540" y1="400" x2="540" y2="1260" stroke="url(#goldF)" stroke-width="10"/><line x1="230" y1="860" x2="850" y2="860" stroke="url(#goldF)" stroke-width="10"/>')
        svg.append('<rect x="0" y="1600" width="1080" height="320" fill="url(#floorG)"/>')
        svg.append(f'<text id="cnt1" x="540" y="800" text-anchor="middle" font-size="300" font-family="League Gothic" fill="#fff" opacity="0">212</text><text id="cnt1l" x="540" y="860" text-anchor="middle" font-size="42" font-weight="800" letter-spacing="14" fill="#ff5a4a" font-family="Inter" opacity="0">FOLLOWERS</text>')
        js += [st_('#cnt1', {'opacity': 1}, S(0.9)), st_('#cnt1l', {'opacity': 1}, S(0.9))]
        svg.append(man('dor1', 330, 1760, 1.3, hat=False, phone=True, fill='#06080c', rim='#9bd0ff'))
        js.append(f'tl.fromTo("#dor1", {{"x":-40}}, {{"x":0,"duration":1.6,"ease":"power2.out"}}, {round(S(0.1),3)});')
    if i == 2:
        f, (x0, y0, w0, h0) = frame('mir2', 540, 800, 760, 1100)
        svg += [wall(i), bokeh(i, 16), f, f'<rect x="{x0}" y="{y0}" width="{w0}" height="{h0}" fill="url(#paintBgDark)"/>', f'<ellipse cx="540" cy="760" rx="260" ry="360" fill="#ffc063" opacity="0.14" filter="url(#blur40)"/>',
                '<rect x="0" y="1600" width="1080" height="320" fill="url(#floorG)"/>',
                man('hen2', 360, 1780, 1.35, hat=True, fill='#06080c', rim='#e0b060'), man('dor2', 720, 1780, 1.35, hat=False, fill='#0c1018', rim='#f0c070', flip=True)]
        js.append(tw('#hen2', {'x': 14, 'rotation': 2, 'svgOrigin': '360 1780'}, S(0.5), 0.8, 'sine.inOut'))
        for k in range(11):
            x = 60 + (k*97) % 960
            svg.append(coin(f'coin2_{k}', x, -30, 24))
            js.append(f'tl.fromTo("#coin2_{k}", {{"y":0,"opacity":1}}, {{"y":2000,"duration":{1.5+0.1*(k%4):.2f},"ease":"none"}}, {round(S(2.3+0.27*k),3)});')
            js.append(f'tl.fromTo("#coin2_{k}", {{"scaleX":1,"svgOrigin":"0 0"}}, {{"scaleX":-1,"svgOrigin":"0 0","duration":0.35,"ease":"sine.inOut","yoyo":true,"repeat":5}}, {round(S(2.3+0.27*k),3)});')
    if i == 3:
        pf = portrait('p3', 540, 860, 760, 1000, 'young')
        svg += [wall(i), bokeh(i, 14), pf]
        cx0, cy0, cw0, ch0 = 540-380+54, 860-500+54, 760-108, 1000-108
        br = ''.join(f'<path d="M{x},{y+dy*70} L{x},{y} L{x+dx*70},{y}" fill="none" stroke="#fff" stroke-width="6" opacity="0.9"/>' for x, y, dx, dy in ((cx0+20, cy0+20, 1, 1), (cx0+cw0-20, cy0+20, -1, 1), (cx0+20, cy0+ch0-20, 1, -1), (cx0+cw0-20, cy0+ch0-20, -1, -1)))
        svg.append(f'<g id="vf3" opacity="0">{br}<circle cx="{cx0+60}" cy="{cy0+60}" r="10" fill="#e00000"/><text x="{cx0+84}" y="{cy0+70}" font-size="30" font-weight="800" fill="#fff" font-family="Inter" letter-spacing="6">PORTRAIT</text></g>')
        svg.append(f'<rect id="scan3" x="{cx0}" y="{cy0}" width="{cw0}" height="10" fill="#fff" opacity="0"/><rect id="scan3g" x="{cx0}" y="{cy0-20}" width="{cw0}" height="50" fill="url(#whiteG)" opacity="0"/>')
        svg.append('<rect x="0" y="1560" width="1080" height="360" fill="url(#floorG)"/>')
        svg.append(candle('cd3a', 150, 1700, 140) + candle('cd3b', 930, 1720, 110))
        svg.append(man('bas3', 140, 1900, 1.05, hat=False, phone=True, fill='#06080c', rim='#e0b060'))
        js += [st_('#p3y', {'opacity': 0}, 0), fr('#p3y', {'opacity': 0}, {'opacity': 1}, S(1.6), 1.4), st_('#vf3', {'opacity': 1}, S(0.4)),
               fr('#scan3', {'opacity': 1, 'y': 0}, {'opacity': 1, 'y': ch0-10}, S(1.3), 1.7), fr('#scan3g', {'opacity': 1, 'y': 0}, {'opacity': 1, 'y': ch0-10}, S(1.3), 1.7), st_('#scan3', {'opacity': 0}, S(3.05)), st_('#scan3g', {'opacity': 0}, S(3.05))]
        js += flicker('cd3a', 140, S(0), dur) + flicker('cd3b', 110, S(0), dur)
    if i in (4, 5):
        pf = portrait(f'p{i}', 540, 800, 760, 1000, 'young')
        svg += [wall(i), bokeh(i, 14), f'<circle id="rg{i}" cx="540" cy="800" r="640" fill="url(#redG)" opacity="0"/>']
        if i == 5:
            rays = ''.join(f'<polygon points="540,800 {540+1500*math.cos(a-0.05):.0f},{800+1500*math.sin(a-0.05):.0f} {540+1500*math.cos(a+0.05):.0f},{800+1500*math.sin(a+0.05):.0f}" fill="#ffe3a8" opacity="0.22"/>' for a in [k*math.pi/9 for k in range(18)])
            svg.append(f'<g id="rays5">{rays}</g>')
        svg += [pf, '<rect x="0" y="1560" width="1080" height="360" fill="url(#floorG)"/>']
        if i == 4:
            svg += [candle('cd4a', 800, 1720, 120), candle('cd4b', 920, 1750, 90), man('dor4', 300, 1900, 1.5, hat=False, fill='#05070a', rim='#f0c070')]
            js += flicker('cd4a', 120, S(0), dur) + flicker('cd4b', 90, S(0), dur)
            for k in range(10):
                x0 = 800 + (k % 2)*120; y0 = 1560
                svg.append(f'<circle id="em4_{k}" cx="{x0}" cy="{y0}" r="{6+(k%3)*2}" fill="#ffb347" opacity="0"/>')
                js.append(f'tl.fromTo("#em4_{k}", {{"x":0,"y":0,"opacity":1}}, {{"x":{-260-(k*23)%140},"y":{-720-(k*41)%160},"opacity":0,"duration":2.2,"ease":"power1.out"}}, {round(S(0.8+0.28*k),3)});')
            js.append(fr('#rg4', {'opacity': 0}, {'opacity': 0.95}, S(1.2), 3.0))
        else:
            svg += [man('dor5', 300, 1900, 1.5, hat=False, fill='#05070a', rim='#f0c070')]
            svg.append('<rect id="sf5" x="0" y="0" width="1080" height="1920" fill="#fff" opacity="0"/>')
            js += [fr('#sf5', {'opacity': 0.95}, {'opacity': 0}, S(0), 0.5, 'power2.out'), fr('#rays5', {'rotation': 0}, {'rotation': 14}, S(0), dur, 'none', svgOrigin='540 800'), tw('#rg5', {'opacity': 0.8}, S(0), 0.4),
                   fr('#p5f', {'x': -6}, {'x': 6, 'yoyo': True, 'repeat': 11, 'duration': 0.04}, S(0.1), 0.04)]
    if i == 7:
        pf = portrait('p7', 540, 860, 760, 1000, 'young', seed=7)
        svg += [wall(i), bokeh(i, 12), pf, '<rect x="0" y="1560" width="1080" height="360" fill="url(#floorG)"/>', candle('cd7a', 180, 1720, 130), candle('cd7b', 900, 1740, 100)]
        js += flicker('cd7a', 130, S(0), dur) + flicker('cd7b', 100, S(0), dur)
        words = [('LIE', 300, 560, -8), ('BETRAYAL', 150, 800, 6), ('CRUELTY', 260, 1040, -5)]
        for k, (wd, wx, wy, rot) in enumerate(words):
            svg.append(f'<g transform="translate({wx},{wy}) rotate({rot})"><text id="sin7_{k}" x="0" y="0" font-size="110" font-family="Playfair Display" font-style="italic" font-weight="800" fill="#e00000" stroke="#1a0000" stroke-width="3" opacity="0">{wd}</text></g>')
            tt = 0.7 + k*0.95
            js.append(fr(f'#sin7_{k}', {'opacity': 0, 'scale': 1.5}, {'opacity': 1, 'scale': 1}, S(tt), 0.25, 'power3.out'))
        for k in range(14):
            js.append(fr(f'#p7cr{k}', {'opacity': 0}, {'opacity': 1}, S(0.9 + (dur-1.6)*k/14), 0.15, 'steps(3)'))
        js += [tw('#p7tarn', {'opacity': 0.75}, S(0.8), dur-1.2), tw('#p7dk', {'opacity': 0.25}, S(0.8), dur-1.2)]
    if i == 8:
        svg += [wall(i), bokeh(i, 12), '<polygon points="450,300 630,300 860,1760 220,1760" fill="url(#beamG)" opacity="0.32"/>', '<rect x="0" y="1560" width="1080" height="360" fill="url(#floorG)"/>',
                woman('sib8', 480, 1760, 1.5, fill='#0a0d13', rim='#f0c9b0'), man('dor8', 930, 1780, 1.2, hat=False, fill='#05070a', rim='#d9a85a')]
        r = random.Random(8)
        for k in range(34):
            x = 480 + r.randint(-170, 170); y = 1700 - r.randint(0, 760)
            svg.append(f'<circle id="ash8_{k}" cx="{x}" cy="{y}" r="{r.choice([3,4,6,8])}" fill="#b9b2a6" opacity="0"/>')
            js.append(f'tl.fromTo("#ash8_{k}", {{"y":0,"x":0,"opacity":0}}, {{"y":{-400-r.randint(0,300)},"x":{r.randint(-80,120)},"opacity":0.9,"duration":1.4,"ease":"power1.out"}}, {round(S(1.5+0.02*k),3)});')
            js.append(tw(f'#ash8_{k}', {'opacity': 0}, S(2.7+0.02*k), 0.6))
        svg.append('<g id="stamp8" opacity="0"><rect x="-330" y="-110" width="660" height="220" fill="none" stroke="#e00000" stroke-width="12"/><rect x="-312" y="-92" width="624" height="184" fill="none" stroke="#e00000" stroke-width="4"/><text x="0" y="62" text-anchor="middle" font-size="200" font-family="League Gothic" fill="#e00000" letter-spacing="10">DELETED</text></g>')
        js += [fr('#sib8', {'x': 0}, {'x': 7, 'yoyo': True, 'repeat': 11, 'duration': 0.04}, S(1.5), 0.04), tw('#sib8', {'opacity': 0}, S(1.7), 0.7, 'steps(6)'),
               st_('#stamp8', {'x': 540, 'y': 720, 'rotation': -11}, 0), fr('#stamp8', {'opacity': 0, 'scale': 2.4}, {'opacity': 1, 'scale': 1}, S(1.75), 0.22, 'power4.in')]
    if i == 9:
        pf = portrait('p9', 540, 820, 760, 1000, 'aged', dark_bg=True, seed=9)
        svg += [wall(i, teal=False), '<rect x="0" y="0" width="1080" height="1920" fill="#000" opacity="0.5"/>', pf, '<rect x="0" y="1560" width="1080" height="360" fill="url(#floorG)"/>', candle('cd9', 540, 1760, 90)]
        for k in range(14): js.append(fr(f'#p9cr{k}', {'opacity': 0}, {'opacity': 1}, S(0.3 + (dur-1.0)*k/14), 0.15, 'steps(3)'))
        js += [tw('#p9tarn', {'opacity': 0.9}, S(0.3), dur-0.8), tw('#p9dk', {'opacity': 0.4}, S(0.3), dur-0.8), tw('#p9eye', {'opacity': 1}, S(0.6), 1.5), tw('#p9ag', {'opacity': 1}, S(0), 0.01)]
        # ooze drips from the frame
        for k, x in enumerate((250, 380, 620, 780)):
            svg.append(f'<g transform="translate({x},1318)"><path id="oz9_{k}" d="M-7,0 L7,0 L7,{150+k*30} A7,7 0 0 1 -7,{150+k*30} Z" fill="#5c0606" opacity="0.95"/></g>')
            js.append(fr(f'#oz9_{k}', {'scaleY': 0.05}, {'scaleY': 1}, S(0.8+0.5*k), 1.6, 'power1.out', svgOrigin='0 0'))
        # chain + padlock
        chain = ''.join(f'<ellipse cx="{150+k*52}" cy="{480+k*88}" rx="26" ry="14" transform="rotate(58 {150+k*52} {480+k*88})" fill="none" stroke="#8a8a90" stroke-width="9"/>' for k in range(16))
        svg.append(f'<g id="chain9" opacity="0">{chain}<g transform="translate(540,900)"><rect x="-56" y="-10" width="112" height="100" rx="10" fill="url(#goldF)" stroke="#2b1a06" stroke-width="4"/><path d="M-30,-10 L-30,-60 C-30,-100 30,-100 30,-60 L30,-10" fill="none" stroke="#b8b8c0" stroke-width="14"/><circle cx="0" cy="40" r="12" fill="#1a1006"/></g></g>')
        js.append(fr('#chain9', {'opacity': 0, 'y': -60}, {'opacity': 1, 'y': 0}, S(0.5), 0.35, 'steps(5)'))
        svg.append('<g opacity="0.55" stroke="#cfcfd4" stroke-width="2" fill="none"><path d="M0,0 L260,0 M0,0 L240,60 M0,0 L190,150 M0,0 L90,230 M0,0 L0,260 M60,0 C60,50 50,60 0,60 M130,0 C130,100 100,120 0,130 M200,0 C200,150 150,190 0,200"/><path d="M1080,0 L820,0 M1080,0 L840,60 M1080,0 L890,150 M1080,0 L990,230 M1080,0 L1080,260 M1020,0 C1020,50 1030,60 1080,60 M950,0 C950,100 980,120 1080,130"/></g>')
        js += flicker('cd9', 90, S(0), dur)
    if i == 10:
        pf = portrait('p10', 720, 860, 640, 860, 'aged', dark_bg=True, seed=10)
        svg += [wall(i, teal=False), '<rect x="0" y="0" width="1080" height="1920" fill="#000" opacity="0.45"/>', pf,
                '<rect x="0" y="1560" width="1080" height="360" fill="url(#floorG)"/>',
                '<polygon points="540,1260 1080,500 1080,1700" fill="url(#beamG)" opacity="0.0"/>',
                f'<circle id="lg10" cx="540" cy="1250" r="520" fill="url(#warm)" opacity="0.9"/>',
                man('bas10', 230, 1790, 1.45, hat=False, fill='#05070a', rim='#ffc063'),
                '<g transform="translate(470,1228)"><rect x="-14" y="-4" width="28" height="44" rx="4" fill="#1a1208" stroke="#e9c46a" stroke-width="3"/><rect x="-8" y="2" width="16" height="30" fill="url(#flame)"/><path d="M-10,-4 L0,-22 L10,-4" fill="none" stroke="#e9c46a" stroke-width="3"/></g>',
                '<polygon id="shadow10" points="1000,1790 1080,1790 1080,1700 880,1700" fill="#000" opacity="0.8"/>']
        for k in range(14): js.append(fr(f'#p10cr{k}', {'opacity': 0}, {'opacity': 1}, S(0.2 + 0.05*k), 0.1, 'steps(3)'))
        js += [tw('#p10tarn', {'opacity': 0.85}, S(0), 0.2), tw('#p10dk', {'opacity': 0.35}, S(0), 0.2), tw('#p10eye', {'opacity': 1}, S(0.2), 0.3),
               fr('#lg10', {'opacity': 0.6}, {'opacity': 1}, S(0), 0.18, 'sine.inOut', yoyo=True, repeat=int(dur/0.18)),
               fr('#shadow10', {'scaleX': 1}, {'scaleX': 1.9}, S(0.4), 1.6, 'power2.out', svgOrigin='1080 1790')]
        # dust sheet slides off the portrait
        svg.append('<polygon id="sheet10" points="400,430 1040,430 1040,1290 400,1290" fill="#6a6a70" opacity="0.95"/>')
        js.append(fr('#sheet10', {'y': 0, 'opacity': 0.95}, {'y': 900, 'opacity': 0.0}, S(0.1), 0.9, 'power2.in'))
    if i == 11:
        svg += [wall(i, teal=False), '<rect x="0" y="0" width="1080" height="1920" fill="#000" opacity="0.4"/>', portrait('p11', 540, 800, 760, 1000, 'aged', dark_bg=True, seed=11),
                '<rect x="0" y="0" width="1080" height="1920" fill="#000" opacity="0.55"/>']
        card = ('<g transform="translate(540,880)"><rect x="-370" y="-290" width="740" height="580" rx="34" fill="#0d1218" opacity="0.94" stroke="#ffffff" stroke-opacity="0.22" stroke-width="3"/>'
                '<text x="0" y="-150" text-anchor="middle" font-size="64" font-weight="800" fill="#fff" font-family="Inter">DELETE AVATAR?</text>'
                '<text x="0" y="-70" text-anchor="middle" font-size="40" font-weight="500" fill="#b9c2cc" font-family="Inter">This cannot be undone.</text>'
                '<rect x="-330" y="40" width="300" height="150" rx="20" fill="#3b4652"/><text x="-180" y="136" text-anchor="middle" font-size="44" font-weight="800" fill="#fff" font-family="Inter">CANCEL</text>'
                '<g id="del11"><rect x="30" y="40" width="300" height="150" rx="20" fill="#e00000"/><text x="180" y="136" text-anchor="middle" font-size="44" font-weight="800" fill="#fff" font-family="Inter">DELETE</text></g></g>')
        svg.append(card)
        hand = '<g id="hand11"><path d="M-300,1900 L-40,1330 C-20,1290 20,1296 30,1330 L22,1380 L-40,1900 Z" fill="#05070a" stroke="#d9a85a" stroke-width="3"/><path d="M26,1332 C40,1300 74,1308 74,1340 L66,1396 L20,1390 Z" fill="#05070a" stroke="#d9a85a" stroke-width="3"/></g>'
        svg.append(f'<g id="hw11">{hand}</g>')
        js += [fr('#del11', {'opacity': 1}, {'opacity': 0.5}, S(0.4), 0.35, 'sine.inOut', yoyo=True, repeat=int(dur/0.35)),
               fr('#hw11', {'x': -60, 'y': 120}, {'x': 360, 'y': -250}, S(0.5), 2.6, 'power2.inOut')]
    if i == 12:
        svg += [wall(i), bokeh(i, 16), '<circle cx="540" cy="1000" r="560" fill="url(#warm)" opacity="0.45"/>', portrait('p12', 540, 980, 640, 860, 'split', seed=12), '<rect x="0" y="1600" width="1080" height="320" fill="url(#floorG)"/>',
                '<text id="ttl12" x="540" y="330" text-anchor="middle" font-size="176" font-family="Playfair Display" font-weight="800" letter-spacing="8" fill="url(#goldText)" stroke="#2b1a06" stroke-width="3" opacity="0">DORIAN</text>']
        for k in range(14): js.append(fr(f'#p12cr{k}', {'opacity': 0}, {'opacity': 1}, S(0.5 + 0.12*k), 0.1, 'steps(3)'))
        js += [tw('#p12eye', {'opacity': 1}, S(0.8), 1.0), fr('#ttl12', {'opacity': 0, 'scale': 1.4}, {'opacity': 1, 'scale': 1}, S(0.1), 0.5, 'power3.out')]
    if i == 13:
        svg += ['<rect x="0" y="0" width="1080" height="1920" fill="#06080c"/>', bokeh(i, 10), candle('cd13', 540, 1000, 190),
                '<text x="540" y="560" text-anchor="middle" font-size="112" font-family="Playfair Display" font-weight="800" letter-spacing="6" fill="url(#goldText)" stroke="#2b1a06" stroke-width="2">COMING SOON</text>',
                '<text x="540" y="1300" text-anchor="middle" font-size="40" font-family="Inter" font-weight="500" fill="#c9ccd2">Inspired by The Picture of Dorian Gray</text>',
                '<text x="540" y="1356" text-anchor="middle" font-size="40" font-family="Inter" font-weight="500" fill="#c9ccd2">by Oscar Wilde (1890), public domain</text>']
        js += flicker('cd13', 190, S(0), dur)
    if i == 14:   # fear of ageing: mirror portrait with an aged ghost flickering in, hourglass running out
        svg += [wall(i), bokeh(i, 14), portrait('p14', 540, 780, 720, 960, 'both', seed=14), '<rect x="0" y="1560" width="1080" height="360" fill="url(#floorG)"/>']
        hg = ('<g transform="translate(170,1330)"><rect x="-70" y="-150" width="140" height="18" rx="4" fill="url(#goldF)"/><rect x="-70" y="132" width="140" height="18" rx="4" fill="url(#goldF)"/>'
              '<polygon points="-56,-132 56,-132 6,0 56,132 -56,132 -6,0" fill="#cfe7ff" opacity="0.12" stroke="#e9c46a" stroke-width="5"/>'
              '<polygon id="sandT14" points="-46,-124 46,-124 5,-8 -5,-8" fill="#f1d38b"/><polygon id="sandB14" points="-50,126 50,126 0,60" fill="#f1d38b"/>'
              '<line x1="0" y1="-8" x2="0" y2="120" stroke="#f1d38b" stroke-width="4" opacity="0.85"/></g>')
        svg += [hg, man('dor14', 880, 1880, 1.45, hat=False, fill='#0c1018', rim='#f0c070', flip=True)]
        js += [fr('#sandT14', O('0 -8', scaleY=1), O('0 -8', scaleY=0.12), S(0.2), dur-0.5, 'none'),
               fr('#sandB14', O('0 126', scaleY=0.12), O('0 126', scaleY=1), S(0.2), dur-0.5, 'none'),
               fr('#p14ag', {'opacity': 0.0}, {'opacity': 0.55}, S(0.9), 0.8, 'sine.inOut', yoyo=True, repeat=int(dur/0.8))]
    if i == 15:   # bound together: split portrait linked to Dorian by a red thread, cracks creep over him
        svg += [wall(i), bokeh(i, 12), portrait('p15', 540, 640, 600, 780, 'split', seed=15), '<rect x="0" y="1560" width="1080" height="360" fill="url(#floorG)"/>',
                '<line x1="540" y1="1030" x2="540" y2="1330" stroke="#e00000" stroke-width="16" opacity="0.28" filter="url(#blur6)"/><line x1="540" y1="1030" x2="540" y2="1330" stroke="#e00000" stroke-width="5"/>',
                man('dor15', 540, 1840, 1.2, hat=False, fill='#0c1018', rim='#f0c070'), cracks('dc15', 430, 1200, 220, 600, n=10, seed=21),
                '<circle id="pl15" cx="540" cy="1030" r="13" fill="#ff5a4a"/><circle id="plg15" cx="540" cy="1030" r="44" fill="url(#redG)"/>']
        js += [fr('#pl15', {'y': 0}, {'y': 300}, S(0.3), 0.7, 'none', repeat=int(dur/0.7)), fr('#plg15', {'y': 0}, {'y': 300}, S(0.3), 0.7, 'none', repeat=int(dur/0.7))]
        for k in range(14): js.append(fr(f'#p15cr{k}', {'opacity': 0}, {'opacity': 1}, S(0.4 + 0.15*k), 0.1, 'steps(3)'))
        for k in range(10): js.append(fr(f'#dc15{k}', {'opacity': 0}, {'opacity': 1}, S(2.4 + 0.3*k), 0.12, 'steps(3)'))
        js += [tw('#p15eye', {'opacity': 1}, S(0.8), 1.0), fr('#dor15', {'x': -3}, {'x': 3, 'yoyo': True, 'repeat': 24, 'duration': 0.05}, S(4.6), 0.05)]
    # sound-effect marks
    if i == 0: MARKS.extend((S(t_), 'shutter') for t_ in (0.5, 0.9, 1.3, 1.7))
    if i == 3: MARKS.append((S(1.3), 'whoosh'))
    if i == 5: MARKS.append((S(0.0), 'hit'))
    if i == 6: MARKS.extend((st + 0.4 + 0.33*k_, 'shutter') for k_ in range(int((dur-1.0)/0.33)))
    if i == 7: MARKS.extend((S(0.7 + k_*0.95 + 0.1), 'crack') for k_ in range(3))
    if i == 8: MARKS.append((S(1.5), 'glitch'))
    if i == 9: MARKS.extend([(S(0.55), 'lock'), (S(1.4), 'crack'), (S(2.2), 'crack')])
    if i == 10: MARKS.append((S(0.9), 'stab'))
    if i == 15: MARKS.extend([(S(0.2), 'hit')] + [(S(2.4 + 0.3*k_), 'crack') for k_ in (0, 3, 6, 9)])
    if i == 12: MARKS.append((S(0.1), 'boom'))
    if i == 13: MARKS.append((S(0.0), 'tail'))
    # slow push-in
    js.append(fr(f'#cam{idx}', {'scale': 1, 'x': 0}, {'scale': 1.06, 'x': -10}, S(0), dur+0.3, 'none', svgOrigin='540 960'))
    return ''.join(svg), js

# ---------- captions: 3-5 words per page, spoken word highlighted ----------
def captions():
    html_pages = []; js = []; recs = []; k = 0
    for i, x in enumerate(sc):
        if not x['n']: continue
        words = x['n'].split(); t0 = x['st'] + 0.45; d = x['d']
        wts = [len(w.strip('.,:;!?')) + 2 for w in words]; tot = sum(wts); acc = 0; times = []
        for w in wts: times.append((t0 + d*acc/tot, t0 + d*(acc+w)/tot)); acc += w
        pages = []; cur = []
        for j, w in enumerate(words):
            cur.append(j)
            if len(cur) >= 4 or w.endswith(('.', ':', '?', '!', ',')) and len(cur) >= 2: pages.append(cur); cur = []
        if cur: pages.append(cur)
        for pg in pages:
            pid = f'cp{k}'; k += 1
            spans = ''.join(f'<span id="{pid}w{n}" class="w">{html.escape(words[j].upper())}</span> ' for n, j in enumerate(pg))
            html_pages.append(f'<div id="{pid}" class="capp{" top" if i == TITLE else ""}">{spans}</div>')
            recs.append((pid, pg, times, times[pg[0]][0] - 0.04, times[pg[-1]][1] + 0.18))
    for n, (pid, pg, times, a, b) in enumerate(recs):
        if n + 1 < len(recs): b = min(b, recs[n+1][3] - 0.01)
        js.append(f'tl.set("#{pid}", {{"opacity":1}}, {round(a,3)});')
        js.append(f'tl.fromTo("#{pid}", {{"y":14}}, {{"y":0,"duration":0.16,"ease":"power2.out"}}, {round(a,3)});')
        for m, j in enumerate(pg):
            js.append(f'tl.set("#{pid}w{m}", {{"color":"#ffd400"}}, {round(times[j][0],3)});')
            js.append(f'tl.set("#{pid}w{m}", {{"color":"#ffffff"}}, {round(times[j][1],3)});')
        js.append(f'tl.set("#{pid}", {{"opacity":0}}, {round(b,3)});')
    return ''.join(html_pages), js

caps_html, caps_js = captions()
tags_html = ''.join(f'<div id="tg{i}" class="tag abs clip" data-start="{sc[i]["st"]}" data-duration="{sc[i]["dur"]}" data-track-index="{40+i}"><div class="tl"></div><div class="tn">{html.escape(a)}</div><div class="ts">{html.escape(b)}</div></div>' for i, (a, b) in TAGS.items())
tags_js = []
for i in TAGS:
    t_a, t_d = sc[i]['st'], sc[i]['dur']
    tags_js.append(f'tl.fromTo("#tg{i}", {{"opacity":0,"y":16}}, {{"opacity":1,"y":0,"duration":0.45,"ease":"power2.out"}}, {round(t_a+0.4,3)});')
    tags_js.append(f'tl.to("#tg{i}", {{"opacity":0,"duration":0.3,"ease":"power1.in"}}, {round(t_a+t_d-0.3,3)});')
divs = []; auds = []; js = []
for i, x in enumerate(sc):
    st, du = x['st'], x['dur']
    s_svg, s_js = stage(i, st, du)
    divs.append(f'      <section id="sc{i}" class="scene clip" data-start="{st}" data-duration="{round(du+0.3,2)}" data-track-index="{i%2}"><svg class="stage" viewBox="0 0 1080 1920" data-layout-allow-overflow><g id="cam{i}">{s_svg}</g></svg></section>')
    if x['n']: auds.append(f'      <audio id="vo{i}" src="assets/vo-{i:02d}.wav" data-start="{round(st+0.45,2)}" data-duration="{round(x["d"],2)}" data-track-index="{2+i}" data-volume="1"></audio>')
    first = i == 0
    js.append(f'      tl.fromTo("#sc{i}", {{"opacity":{1 if first else 0}}}, {{"opacity":1,"duration":0.45,"ease":"power1.inOut"}}, {st});')
    js.append(f'      tl.to("#sc{i}", {{"opacity":0,"duration":0.3,"ease":"power1.in"}}, {round(st+du,3)});') if i < len(sc)-1 else None
    js.append('\n'.join('      '+l for l in s_js))
# dust motes
dr = random.Random(42); dust = ''; dustjs = []
for k in range(36):
    x0 = dr.randint(0, 1080); y0 = dr.randint(200, 1800); rad = dr.choice([2, 3, 3.5, 5]); per = 8+k % 6
    dust += f'<circle id="du{k}" cx="{x0}" cy="{y0}" r="{rad}" fill="#ffe3a8" opacity="{dr.choice([0.25,0.4,0.55])}"/>'
    dustjs.append(f'      tl.to("#du{k}", {{"y":-420,"x":{dr.randint(-60,60)},"duration":{per},"ease":"none","repeat":{int(TOTAL/per)}}}, 0);')
page = f'''<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin:0; padding:0; box-sizing:border-box; }}
      html, body {{ margin:0; width:1080px; height:1920px; overflow:hidden; background:#000; }}
      #root {{ position:relative; width:1080px; height:1920px; overflow:hidden; background:#05070b; font-family:"Inter","Helvetica Neue",Arial,sans-serif; color:#fff; }}
      .abs {{ position:absolute; }}
      .scene {{ position:absolute; inset:0; opacity:0; }}
      .stage {{ position:absolute; left:0; top:0; width:1080px; height:1920px; }}
      .capp {{ position:absolute; left:30px; width:1020px; top:1170px; text-align:center; opacity:0; font-family:"Archivo Black","Inter",sans-serif; font-size:84px; line-height:1.08; text-transform:uppercase; transform:skewX(-7deg); }}
      .capp.top {{ top:1500px; }}
      .w {{ color:rgba(255,255,255,0.4); -webkit-text-stroke:14px #000; paint-order:stroke fill; text-shadow:0 6px 18px rgba(0,0,0,0.65); }}
      .tag {{ position:absolute; left:50px; width:980px; top:1420px; height:170px; text-align:center; opacity:0; background:rgba(4,6,10,0.62); border-radius:22px; padding-top:20px; }}
      .tag .tl {{ width:140px; height:4px; margin:0 auto 10px; background:#e0b050; border-radius:2px; }}
      .tag .tn {{ font-family:"Playfair Display",serif; font-style:italic; font-weight:800; font-size:64px; line-height:1.1; color:#f2d27a; }}
      .tag .ts {{ font-family:"Inter",sans-serif; font-weight:600; font-size:31px; letter-spacing:0.08em; text-transform:uppercase; color:#e8e4da; margin-top:6px; }}
      #vig {{ inset:0; background: radial-gradient(ellipse at 50% 46%, rgba(0,0,0,0) 48%, rgba(0,0,0,0.72) 100%); }}
      #grain {{ inset:0; opacity:0.07; }}
      #fade {{ inset:0; background:#000; opacity:0; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
      <svg width="0" height="0" style="position:absolute"><defs>{DEFS}</defs></svg>
{chr(10).join(divs)}
      <svg id="dust" class="abs clip" data-start="0" data-duration="{TOTAL}" data-track-index="20" viewBox="0 0 1080 1920" style="left:0;top:0;width:1080px;height:1920px" data-layout-allow-overflow>{dust}</svg>
      <div id="vig" data-layout-allow-occlusion class="abs clip" data-start="0" data-duration="{TOTAL}" data-track-index="21"></div>
      <svg id="grain" class="abs clip" data-layout-allow-occlusion data-start="0" data-duration="{TOTAL}" data-track-index="22" viewBox="0 0 1080 1920" style="left:0;top:0;width:1080px;height:1920px"><rect width="1080" height="1920" filter="url(#grain)"/></svg>
      {tags_html}
      <div id="caps" class="abs clip" data-start="0" data-duration="{TOTAL}" data-track-index="23" style="left:0;top:0;width:1080px;height:1920px">{caps_html}</div>
      <div id="fade" class="abs clip" data-start="0" data-duration="{TOTAL}" data-track-index="24"></div>
      <audio id="score" src="assets/score.wav" data-start="0" data-duration="{TOTAL}" data-track-index="30" data-volume="0.42"></audio>
{chr(10).join(auds)}
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
{chr(10).join(dustjs)}
{chr(10).join(j for j in js if j)}
{chr(10).join('      '+l for l in caps_js)}
{chr(10).join('      '+l for l in tags_js)}
      tl.to("#fade", {{ opacity: 1, duration: 0.9, ease: "power1.inOut" }}, {round(TOTAL-0.9,2)});
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = tl;
      tl.seek(0);
    </script>
  </body>
</html>
'''
open('index.html', 'w').write(page)
json.dump({'total': TOTAL, 'marks': sorted(MARKS), 'scenes': [(x['st'], x['dur']) for x in sc]}, open('tools/timeline.json', 'w'))
print('scenes', len(sc), 'total', TOTAL, 'bytes', len(page))
