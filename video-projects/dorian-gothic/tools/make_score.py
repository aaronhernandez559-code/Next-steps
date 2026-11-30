"""Synthesizes assets/score.wav (music + sound effects) from tools/timeline.json. Needs numpy + soundfile."""
import json, os, numpy as np, soundfile as sf
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT)
tm = json.load(open('tools/timeline.json')); total = tm['total']; marks = tm['marks']
title_t = [t for t,k in marks if k == 'boom'][0]
sr = 44100; n = int(total*sr); t = np.arange(n)/sr; rng = np.random.default_rng(11)
def lp(x, a):
    y = np.empty_like(x); s = 0.0
    for i,v in enumerate(x): s += a*(v-s); y[i] = s
    return y
def add(buf, sig, at, gain=1.0):
    i = int(at*sr); j = min(n, i+len(sig))
    if i < n: buf[i:j] += sig[:j-i]*gain
mix = np.zeros(n)
# --- bed: dark drone that slowly rises in brightness
saw = lambda f: 2*((f*t) % 1.0)-1
drone = 0.5*saw(55)+0.35*saw(55.5)+0.25*saw(82.4)+0.15*saw(110.3)
drone = lp(drone, 0.02)*(0.55+0.45*np.sin(2*np.pi*t/16))*np.clip(t/3,0,1)
drone *= np.where(t < title_t, 1.0, np.exp(-(t-title_t)*0.5))
mix += 0.4*drone
# --- pulse that accelerates (70 -> 128 BPM) until the title
tt = 0.0; k = 0
while tt < title_t-0.2:
    bpm = 70 + (128-70)*min(1, tt/(title_t-0.5)); beat = 60/bpm
    L = int(0.45*sr); x = np.arange(L)/sr
    thump = np.sin(2*np.pi*(52+34*np.exp(-x*22))*x)*np.exp(-x*8)*(1.0 if k % 4 == 0 else 0.7)
    add(mix, thump, tt, 0.9*min(1, 0.35+tt/30))
    tick = rng.standard_normal(int(0.05*sr))*np.exp(-np.arange(int(0.05*sr))/sr*70); tick -= lp(tick, 0.12)
    add(mix, tick, tt+beat/2, 0.16)
    tt += beat; k += 1
# --- riser into the title
rs = 3.0; L = int(rs*sr); x = np.arange(L)/sr
chirp = np.sin(2*np.pi*np.cumsum(180+1700*(x/rs)**2)/sr)*(x/rs)**2
noise = lp(rng.standard_normal(L), 0.35)*(x/rs)**3
add(mix, 0.5*chirp+0.5*noise, title_t-rs-0.05, 0.55)
def burst(dur, decay, hp=0.0):
    L = int(dur*sr); x = np.arange(L)/sr; s = rng.standard_normal(L)*np.exp(-x*decay)
    return s-lp(s, hp) if hp else s
def boom():
    L = int(3.2*sr); x = np.arange(L)/sr
    return (np.sin(2*np.pi*(78*np.exp(-x*1.4)+30)*x)*np.exp(-x*1.6)*1.3 + burst(3.2, 3.5, 0.03)*0.5)
for at,kind in marks:
    if kind == 'shutter':
        c = burst(0.03, 120, 0.25); add(mix, c, at, 0.55); add(mix, c, at+0.07, 0.4)
    elif kind == 'crack':
        add(mix, burst(0.25, 22, 0.1)*1.0, at, 0.7); add(mix, np.sin(2*np.pi*140*np.arange(int(0.2*sr))/sr)*np.exp(-np.arange(int(0.2*sr))/sr*18), at, 0.5)
    elif kind == 'glitch':
        g = burst(0.4, 4, 0.2); g = np.round(g*6)/6; g[::3] = 0; add(mix, g, at, 0.7)
    elif kind == 'whoosh':
        L = int(1.4*sr); x = np.arange(L)/sr; w = lp(rng.standard_normal(L), 0.5)*np.sin(np.pi*x/1.4)**2; add(mix, w, at, 0.9)
    elif kind == 'hit':
        add(mix, boom()[:int(1.6*sr)]*0.9, at, 0.8)
    elif kind == 'lock':
        c = burst(0.04, 90, 0.2); add(mix, c, at, 0.6); add(mix, np.sin(2*np.pi*620*np.arange(int(0.12*sr))/sr)*np.exp(-np.arange(int(0.12*sr))/sr*40), at+0.09, 0.4)
    elif kind == 'stab':
        L = int(1.2*sr); x = np.arange(L)/sr; s = (np.sin(2*np.pi*440*x)+np.sin(2*np.pi*466.2*x)+np.sin(2*np.pi*659*x))*np.exp(-x*3.5); add(mix, s, at, 0.35)
    elif kind == 'boom':
        add(mix, boom(), at, 1.0)
    elif kind == 'tail':
        L = int(3.6*sr); x = np.arange(L)/sr; add(mix, (np.sin(2*np.pi*55*x)+0.5*np.sin(2*np.pi*82.4*x))*np.exp(-x*0.9)*0.5, at, 0.8)
mix /= np.max(np.abs(mix)); 
fo = int(1.6*sr); mix[-fo:] *= np.linspace(1,0,fo)
sf.write('assets/score.wav', (mix*0.9).astype(np.float32), sr)
print('score', round(total,1), 's')
