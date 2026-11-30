import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lux import *
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
body = wall(0) + bokeh(1) + chandelier('ch', 540, 80, 1.0)
body += portrait('pa', 300, 1100, 480, 640, 'young') + portrait('pb', 800, 1100, 380, 560, 'aged', dark_bg=True)
body += candle('c1', 520, 1500) + candle('c2', 600, 1560, 100)
body += man('m1', 160, 1800, 0.9, phone=True) + woman('w1', 900, 1850, 0.9) + man('m2', 540, 1850, 0.8)
html = f'''<!doctype html><html><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>*{{margin:0;padding:0}}html,body{{width:1080px;height:1920px;overflow:hidden;background:#000}}#root{{position:relative;width:1080px;height:1920px;overflow:hidden}}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="3" data-width="1080" data-height="1920">
<svg class="clip" data-start="0" data-duration="3" data-track-index="0" viewBox="0 0 1080 1920" style="position:absolute;left:0;top:0;width:1080px;height:1920px"><defs>{DEFS}</defs>{body}</svg>
</div><script>const tl=gsap.timeline({{paused:true}});window.__timelines=window.__timelines||{{}};window.__timelines["main"]=tl;tl.seek(0);</script></body></html>'''
open('index.html','w').write(html)
