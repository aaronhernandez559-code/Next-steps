"""Gothic-luxe vector art kit (1080x1920 vertical): gilded frames, painted profile portraits, candles,
chandelier, bokeh, silhouettes. Everything returns SVG strings."""
import math, random

def P(pts, fill, extra=''):
    return '<polygon points="%s" fill="%s" %s/>' % (' '.join('%.1f,%.1f' % p for p in pts), fill, extra)

DEFS = '''
<linearGradient id="goldF" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#4a2f0c"/><stop offset="0.22" stop-color="#c8963a"/><stop offset="0.45" stop-color="#f6dc88"/><stop offset="0.7" stop-color="#a8751f"/><stop offset="1" stop-color="#3b2509"/></linearGradient>
<linearGradient id="goldG" x1="1" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6b4513"/><stop offset="0.5" stop-color="#e9c46a"/><stop offset="1" stop-color="#7a5320"/></linearGradient>
<linearGradient id="goldText" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff0b8"/><stop offset="0.5" stop-color="#e2b04a"/><stop offset="1" stop-color="#8a5d1d"/></linearGradient>
<radialGradient id="warm"><stop offset="0" stop-color="#ffc063" stop-opacity="0.85"/><stop offset="0.4" stop-color="#ff9d2e" stop-opacity="0.28"/><stop offset="1" stop-color="#ff8a00" stop-opacity="0"/></radialGradient>
<radialGradient id="flame"><stop offset="0" stop-color="#fffbe6"/><stop offset="0.35" stop-color="#ffd36b"/><stop offset="0.8" stop-color="#ff8a1c"/><stop offset="1" stop-color="#ff5a00" stop-opacity="0"/></radialGradient>
<radialGradient id="redG"><stop offset="0" stop-color="#ff2a2a" stop-opacity="0.8"/><stop offset="0.45" stop-color="#e00000" stop-opacity="0.3"/><stop offset="1" stop-color="#e00000" stop-opacity="0"/></radialGradient>
<radialGradient id="whiteG"><stop offset="0" stop-color="#fff" stop-opacity="0.8"/><stop offset="0.5" stop-color="#fff" stop-opacity="0.2"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>
<radialGradient id="tealG"><stop offset="0" stop-color="#2f6f8f" stop-opacity="0.7"/><stop offset="1" stop-color="#2f6f8f" stop-opacity="0"/></radialGradient>
<linearGradient id="waxG" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#c9b996"/><stop offset="0.5" stop-color="#fff3d6"/><stop offset="1" stop-color="#b8a67f"/></linearGradient>
<linearGradient id="skinG" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#3a2416"/><stop offset="0.45" stop-color="#9c6e47"/><stop offset="0.85" stop-color="#e8bd8e"/><stop offset="1" stop-color="#f7d9b0"/></linearGradient>
<linearGradient id="skinAged" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#2a2a1c"/><stop offset="0.5" stop-color="#6d6a4a"/><stop offset="1" stop-color="#a9a06c"/></linearGradient>
<linearGradient id="paintBg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0b1824"/><stop offset="0.55" stop-color="#1c3a52"/><stop offset="1" stop-color="#3a2a1a"/></linearGradient>
<linearGradient id="paintBgDark" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#050709"/><stop offset="0.6" stop-color="#14181e"/><stop offset="1" stop-color="#1e140c"/></linearGradient>
<linearGradient id="floorG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1a1410"/><stop offset="1" stop-color="#050403"/></linearGradient>
<linearGradient id="beamG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe3a8" stop-opacity="0.55"/><stop offset="1" stop-color="#ffe3a8" stop-opacity="0"/></linearGradient>
<linearGradient id="tarnG" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#0c1a14" stop-opacity="0.92"/><stop offset="1" stop-color="#1c2a1e" stop-opacity="0.3"/></linearGradient>
<pattern id="damask" width="150" height="210" patternUnits="userSpaceOnUse">
  <path d="M75,10 C100,40 100,70 75,100 C50,70 50,40 75,10 Z M75,100 C100,130 100,160 75,190 C50,160 50,130 75,100 Z M0,105 C25,135 25,165 0,195 M150,105 C125,135 125,165 150,195 M0,105 C-25,75 -25,45 0,15 M150,105 C175,75 175,45 150,15" fill="none" stroke="#2c5a73" stroke-width="3" opacity="0.5"/>
  <circle cx="75" cy="100" r="7" fill="#2c5a73" opacity="0.45"/><circle cx="0" cy="0" r="6" fill="#2c5a73" opacity="0.4"/><circle cx="150" cy="210" r="6" fill="#2c5a73" opacity="0.4"/>
</pattern>
<filter id="blur6" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="6"/></filter>
<filter id="blur16" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="16"/></filter>
<filter id="blur40" x="-80%" y="-80%" width="260%" height="260%"><feGaussianBlur stdDeviation="40"/></filter>
<filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="4"/><feColorMatrix type="matrix" values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 0.55 0"/></filter>
'''

def wall(i, teal=True):
    """damask wall + soft floor, full frame"""
    top = '#0a1622' if teal else '#120c08'
    return (f'<rect x="0" y="0" width="1080" height="1920" fill="{top}"/>'
            '<rect x="0" y="0" width="1080" height="1920" fill="url(#damask)"/>'
            '<rect x="0" y="0" width="1080" height="1920" fill="url(#tealG)" opacity="0.0"/>')

def frame(fid, cx, cy, w, h, bw=54, tarn=True):
    x0, y0 = cx - w/2, cy - h/2
    s = f'<g id="{fid}" class="fr">'
    s += f'<rect x="{x0-6}" y="{y0-6}" width="{w+12}" height="{h+12}" fill="#000" opacity="0.5" filter="url(#blur16)"/>'
    s += f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="10" fill="url(#goldF)" stroke="#2b1a06" stroke-width="4"/>'
    s += f'<rect x="{x0+12}" y="{y0+12}" width="{w-24}" height="{h-24}" rx="6" fill="url(#goldG)" stroke="#2b1a06" stroke-width="2"/>'
    s += f'<rect x="{x0+bw-16}" y="{y0+bw-16}" width="{w-2*bw+32}" height="{h-2*bw+32}" fill="none" stroke="#fbe5a0" stroke-width="5" opacity="0.8"/>'
    # carved ridges
    for k in (22, 34):
        s += f'<rect x="{x0+k}" y="{y0+k}" width="{w-2*k}" height="{h-2*k}" fill="none" stroke="#5a3a10" stroke-width="2" opacity="0.7"/>'
    # corner lobes + crest
    for sx, sy in ((x0, y0), (x0+w, y0), (x0, y0+h), (x0+w, y0+h)):
        s += f'<circle cx="{sx}" cy="{sy}" r="34" fill="url(#goldF)" stroke="#2b1a06" stroke-width="3"/><circle cx="{sx}" cy="{sy}" r="16" fill="#7a5320" stroke="#f3d27a" stroke-width="2"/>'
    s += f'<path d="M{cx-70},{y0+4} C{cx-70},{y0-40} {cx+70},{y0-40} {cx+70},{y0+4} Z" fill="url(#goldF)" stroke="#2b1a06" stroke-width="3"/>'
    for k in range(-3, 4): s += f'<line x1="{cx+k*18}" y1="{y0+2}" x2="{cx+k*26}" y2="{y0-26}" stroke="#5a3a10" stroke-width="3"/>'
    s += f'<rect id="{fid}-canvas" x="{x0+bw}" y="{y0+bw}" width="{w-2*bw}" height="{h-2*bw}" fill="#000"/>'
    s += '</g>'
    return s, (x0+bw, y0+bw, w-2*bw, h-2*bw)

YOUNG = ("M70,420 C78,380 86,350 84,320 C40,300 18,220 34,150 C48,80 110,34 176,40 C212,44 236,70 244,104 "
         "C250,126 250,140 246,156 C244,166 240,174 244,184 C252,204 270,226 276,236 C278,244 270,250 258,252 "
         "C252,258 254,266 256,270 C262,274 262,280 256,284 C262,290 260,296 254,298 C248,306 250,314 252,322 "
         "C250,336 238,346 222,350 C206,352 196,362 196,378 L204,420 Z")
AGED = ("M70,420 C74,390 80,360 84,330 C44,308 24,236 40,168 C56,100 112,56 170,60 C206,64 232,86 240,118 "
        "C246,138 248,150 244,164 C242,174 238,182 244,194 C254,216 276,238 290,262 C292,270 280,272 268,266 "
        "C258,264 254,270 258,276 C262,282 258,286 252,288 C256,294 252,300 246,302 C242,312 248,322 258,334 "
        "C254,348 236,354 216,350 C196,352 190,364 192,382 L200,420 Z")
HAIR = "M36,162 C38,90 100,34 176,38 C220,40 244,70 246,108 C222,92 190,88 160,102 C130,114 102,132 92,172 C72,192 50,192 36,162 Z"
HAIR_AGED = "M42,172 C48,110 104,62 168,62 C204,64 230,86 238,120 C214,104 188,102 160,116 C136,128 114,146 106,176 C80,196 56,194 42,172 Z"

def profile(pid, cx, cy, s, aged=False):
    """painted profile bust centred at (cx,cy), height ~420*s, facing right"""
    body = AGED if aged else YOUNG
    skin = 'url(#skinAged)' if aged else 'url(#skinG)'
    hair = '#6b6b66' if aged else '#1c130c'
    g = f'<g id="{pid}" transform="translate({cx-150*s},{cy-210*s}) scale({s})">'
    # coat + collar + cravat
    g += '<path d="M-60,430 C-40,380 40,350 90,350 L214,350 C270,360 330,400 360,430 Z" fill="#0b0d12"/>'
    g += '<path d="M120,352 L206,346 L226,430 L74,430 Z" fill="#f2efe6"/>'
    g += '<path d="M150,366 L206,360 L214,420 L140,420 Z" fill="#14161c"/>'
    g += f'<path d="{body}" fill="{skin}"/>'
    g += f'<path d="{HAIR_AGED if aged else HAIR}" fill="{hair}"/>'
    if aged:
        g += '<path d="M44,170 C30,230 50,300 90,330" fill="none" stroke="#9a9a92" stroke-width="3" opacity="0.7"/>'
        g += '<ellipse cx="206" cy="232" rx="22" ry="40" fill="#1d1d12" opacity="0.5"/>'
        g += ''.join(f'<path d="M{210+d},{150+d*2} q14,-6 24,0" fill="none" stroke="#1a1a10" stroke-width="3"/>' for d in (0, 8, 16))
        g += '<path d="M214,164 Q226,156 238,164 Q226,172 214,164 Z" fill="#150d08"/>'
        g += '<circle cx="226" cy="164" r="4" fill="#ff2a2a"/>'
    else:
        g += '<path d="M214,162 Q224,155 236,162 Q224,169 214,162 Z" fill="#1a0f08"/><circle cx="226" cy="162" r="3" fill="#cfe7ff"/>'
        g += '<path d="M208,148 Q226,140 242,148" fill="none" stroke="#1c130c" stroke-width="4"/>'
        g += '<path d="M246,104 C250,126 250,140 246,156 C244,166 240,174 244,184 C252,204 270,226 276,236" fill="none" stroke="#ffe6b8" stroke-width="3" opacity="0.7"/>'
    g += '</g>'
    return g

def cracks(cid, x, y, w, h, n=14, seed=3, color='#e00000'):
    r = random.Random(seed); s = f'<g id="{cid}">'
    for k in range(n):
        px, py = x + r.uniform(0.1, 0.9)*w, y + r.uniform(0.05, 0.95)*h
        pts = [(px, py)]
        ang = r.uniform(0, 2*math.pi)
        for _ in range(r.randint(4, 8)):
            ang += r.uniform(-0.9, 0.9); L = r.uniform(26, 70)
            px += math.cos(ang)*L; py += math.sin(ang)*L; pts.append((px, py))
        d = 'M' + ' L'.join('%.0f,%.0f' % p for p in pts)
        s += f'<g id="{cid}{k}" opacity="0"><path d="{d}" fill="none" stroke="{color}" stroke-width="7" opacity="0.35" filter="url(#blur6)"/><path d="{d}" fill="none" stroke="#050505" stroke-width="4"/><path d="{d}" fill="none" stroke="{color}" stroke-width="1.6"/></g>'
    return s + '</g>'

def portrait(pid, cx, cy, w, h, mode='young', dark_bg=False, seed=3):
    """framed painted portrait. mode: young | aged | both (young with aged overlay layer to fade in)"""
    f, (x, y, cw, ch) = frame(pid + 'f', cx, cy, w, h)
    s = f'<clipPath id="{pid}clip"><rect x="{x}" y="{y}" width="{cw}" height="{ch}"/></clipPath>'
    s += f
    s += f'<g clip-path="url(#{pid}clip)">'
    s += f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" fill="url(#{"paintBgDark" if dark_bg else "paintBg"})"/>'
    s += f'<ellipse cx="{x+cw*0.25}" cy="{y+ch*0.3}" rx="{cw*0.45}" ry="{ch*0.22}" fill="#3b6f93" opacity="0.28" filter="url(#blur40)"/>'
    s += f'<ellipse cx="{x+cw*0.8}" cy="{y+ch*0.7}" rx="{cw*0.4}" ry="{ch*0.2}" fill="#b4742a" opacity="0.25" filter="url(#blur40)"/>'
    sc = cw/380
    pcx, pcy = x+cw*0.5, y+ch*0.62
    if mode in ('young', 'both'): s += profile(pid + 'y', pcx, pcy, sc*1.05)
    if mode in ('aged', 'both'):
        s += f'<clipPath id="{pid}half"><rect x="{pcx+10*sc}" y="{y}" width="{cw}" height="{ch}"/></clipPath>' if mode == 'split' else ''
        s += f'<g id="{pid}ag" opacity="{1 if mode=="aged" else 0}">{profile(pid + 'a', pcx, pcy, sc*1.05, aged=True)}</g>'
    if mode == 'split':
        s += profile(pid + 'y', pcx, pcy, sc*1.05)
        s += f'<clipPath id="{pid}half"><rect x="{pcx+0*sc}" y="{y}" width="{cw}" height="{ch}"/></clipPath>'
        s += f'<g clip-path="url(#{pid}half)"><rect x="{pcx}" y="{y}" width="{cw}" height="{ch}" fill="url(#paintBgDark)"/>{profile(pid + 'a', pcx, pcy, sc*1.05, aged=True)}</g>'
    s += f'<rect id="{pid}dk" x="{x}" y="{y}" width="{cw}" height="{ch}" fill="#000" opacity="0"/>'
    s += cracks(pid + 'cr', x, y, cw, ch, seed=seed)
    s += f'<g id="{pid}eye" opacity="0"><circle cx="{pcx+22*sc}" cy="{pcy-48*sc}" r="{60*sc}" fill="url(#redG)"/></g>'
    s += '</g>'
    s += f'<rect id="{pid}tarn" x="{cx-w/2}" y="{cy-h/2}" width="{w}" height="{h}" rx="10" fill="url(#tarnG)" opacity="0"/>'
    return s

def candle(cid, x, y, h=130, glow=True):
    s = f'<g transform="translate({x},{y})">'
    if glow: s += f'<circle id="{cid}g" cx="0" cy="{-h-30}" r="150" fill="url(#warm)"/>'
    s += f'<rect x="-15" y="{-h}" width="30" height="{h}" rx="4" fill="url(#waxG)"/>'
    s += f'<path d="M-15,{-h} q6,18 10,0 q6,26 12,0 q5,12 8,0" fill="#fff3d6"/>'
    s += f'<line x1="0" y1="{-h}" x2="0" y2="{-h-10}" stroke="#222" stroke-width="2"/>'
    s += f'<g id="{cid}fl"><path d="M0,{-h-6} C14,{-h-30} 10,{-h-52} 0,{-h-76} C-10,{-h-52} -14,{-h-30} 0,{-h-6} Z" fill="url(#flame)"/><ellipse cx="0" cy="{-h-26}" rx="4" ry="12" fill="#fffef0"/></g>'
    return s + '</g>'

def chandelier(cid, cx, cy, s=1.0):
    o = f'<g id="{cid}" transform="translate({cx},{cy}) scale({s})">'
    o += '<circle cx="0" cy="200" r="380" fill="url(#warm)" opacity="0.8"/>'
    o += '<line x1="0" y1="-400" x2="0" y2="20" stroke="#8a6a2a" stroke-width="6"/>'
    o += '<path d="M-26,20 C-30,60 30,60 26,20 Z" fill="url(#goldG)"/>'
    for tier, (r, yy, n) in enumerate([(130, 100, 9), (230, 210, 13), (330, 320, 17)]):
        o += f'<ellipse cx="0" cy="{yy}" rx="{r}" ry="{r*0.16}" fill="none" stroke="#c8963a" stroke-width="5"/>'
        o += f'<line x1="0" y1="40" x2="{-r}" y2="{yy}" stroke="#8a6a2a" stroke-width="3"/><line x1="0" y1="40" x2="{r}" y2="{yy}" stroke="#8a6a2a" stroke-width="3"/>'
        for k in range(n):
            a = math.pi*(k+0.5)/n; px = -r*math.cos(a); py = yy + r*0.16*math.sin(a)
            L = 34 + (k*7) % 22
            o += f'<path d="M{px},{py} l-7,{L*0.5} l7,{L*0.5} l7,{-L*0.5} Z" fill="#fff6dc" opacity="0.9"/><circle cx="{px}" cy="{py+L+6}" r="6" fill="#fff" opacity="0.9"/>'
            if k % 2 == 0: o += f'<circle cx="{px}" cy="{py-14}" r="12" fill="url(#flame)"/>'
    return o + '</g>'

def bokeh(i, n=18, warm=True, y0=200, y1=1500):
    r = random.Random(900+i); s = '<g filter="url(#blur6)">'
    for k in range(n):
        x = r.randint(0, 1080); y = r.randint(y0, y1); rad = r.randint(18, 70)
        col = r.choice(['#ffc063', '#ffe3a8', '#ff9d2e', '#8ec6e6']) if warm else r.choice(['#8ec6e6', '#ffc063', '#5aa0c8'])
        s += f'<circle cx="{x}" cy="{y}" r="{rad}" fill="{col}" opacity="{r.uniform(0.10, 0.28):.2f}"/>'
    return s + '</g>'

def man(mid, x, y, s=1.0, hat=True, phone=False, fill='#05070a', rim='#d9a85a', flip=False):
    d = ("M-34,-492 L34,-492 C70,-486 82,-460 80,-410 L70,-300 C66,-250 52,-215 40,-200 L46,-170 L40,0 L8,0 L4,-160 L-8,-160 "
         "L-12,0 L-44,0 L-42,-170 L-50,-200 C-70,-220 -76,-260 -78,-330 L-82,-410 C-84,-460 -66,-486 -34,-492 Z")
    o = f'<g transform="translate({x},{y}) scale({-s if flip else s},{s})"><g id="{mid}">'
    o += f'<path d="M-50,-205 L-112,-70 L-60,-120 Z" fill="{fill}"/>'
    o += f'<path d="{d}" fill="{fill}" stroke="{rim}" stroke-width="3" opacity="1"/>'
    o += f'<ellipse cx="2" cy="-524" rx="26" ry="32" fill="{fill}" stroke="{rim}" stroke-width="2.5"/>'
    o += f'<path d="M-20,-492 L0,-466 L20,-492 Z" fill="#e9e4d6" opacity="0.9"/>'
    if hat: o += f'<rect x="-30" y="-590" width="60" height="50" fill="{fill}" stroke="{rim}" stroke-width="2.5"/><ellipse cx="0" cy="-546" rx="46" ry="8" fill="{fill}" stroke="{rim}" stroke-width="2.5"/>'
    if phone: o += f'<path d="M66,-450 L122,-416 L112,-520" fill="none" stroke="{fill}" stroke-width="26" stroke-linecap="round" stroke-linejoin="round"/><rect x="98" y="-566" width="26" height="42" rx="4" fill="#fff" opacity="0.95" transform="rotate(8 111 -545)"/><circle cx="112" cy="-546" r="60" fill="url(#whiteG)"/>'
    return o + '</g></g>'

def woman(wid, x, y, s=1.0, phone=False, fill='#05070a', rim='#d9a85a', flip=False):
    d = ("M-34,-480 L34,-480 C60,-476 70,-440 56,-380 C50,-340 44,-300 40,-262 C90,-230 150,-150 190,-40 C195,-20 190,-6 170,0 "
         "L-170,0 C-190,-6 -195,-20 -190,-40 C-150,-150 -90,-230 -40,-262 C-44,-300 -50,-340 -56,-380 C-70,-440 -60,-476 -34,-480 Z")
    o = f'<g transform="translate({x},{y}) scale({-s if flip else s},{s})"><g id="{wid}">'
    o += f'<path d="{d}" fill="{fill}" stroke="{rim}" stroke-width="3"/>'
    o += f'<ellipse cx="2" cy="-512" rx="25" ry="30" fill="{fill}" stroke="{rim}" stroke-width="2.5"/><circle cx="-14" cy="-546" r="19" fill="{fill}" stroke="{rim}" stroke-width="2"/>'
    o += f'<path d="M-40,-476 C-60,-440 -60,-420 -50,-400 M40,-476 C60,-440 62,-420 52,-400" fill="none" stroke="#e9e4d6" stroke-width="5" opacity="0.7"/>'
    if phone: o += f'<path d="M58,-440 L112,-410 L104,-500" fill="none" stroke="{fill}" stroke-width="24" stroke-linecap="round" stroke-linejoin="round"/><rect x="90" y="-546" width="24" height="40" rx="4" fill="#fff" opacity="0.95"/><circle cx="102" cy="-526" r="56" fill="url(#whiteG)"/>'
    return o + '</g></g>'

def coin(cid, x, y, r=22):
    return (f'<g transform="translate({x},{y})"><g id="{cid}"><ellipse cx="0" cy="0" rx="{r}" ry="{r}" fill="url(#goldF)" stroke="#5a3a10" stroke-width="3"/>'
            f'<ellipse cx="0" cy="0" rx="{r*0.62}" ry="{r*0.62}" fill="none" stroke="#fbe5a0" stroke-width="2"/></g></g>')
