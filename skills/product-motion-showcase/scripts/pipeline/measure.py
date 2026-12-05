# Reference implementation (Componova test, 960x540). Measures how much of each scene's native time is visible, so exit and entry windows can be set from numbers. Adapt the paths. See references/render-pipeline.md.
import sys,json,io
import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
# measure per scene: coverage over native scene time (content pixels vs a magenta backdrop)
css='''#rp{top:0!important;padding:0!important;z-index:999!important;background:#ff00ff!important}.rpx,#rpcap{display:none!important}
.rpb{width:960px!important;height:540px!important;margin:0!important;border:0!important;border-radius:0!important;aspect-ratio:auto!important;background:#ff00ff!important}.rsc,.rsc *{animation:none!important;transition:none!important}.rsc{background:transparent!important}'''
html=open('/mnt/user-data/outputs/storyboard.html').read()
import re
spec=[]
for m in re.finditer(r'<section class="card"([^>]*)><h2>([^<]*)</h2><p class="when">([0-9.]+) to ([0-9.]+) s</p>',html):
    at,h,a,b=m.groups();ids=re.findall(r'[0-9]+\.[0-9]+',re.search(r'\(([^)]*)\)',h).group(1)) if re.search(r'\(([0-9][^)]*)\)',h) else []
    off=re.search(r'data-off="([0-9.]+)"',at);rate=re.search(r'data-rate="([0-9.]+)"',at)
    spec.append(dict(a=float(a),b=float(b),ids=ids,off=float(off.group(1)) if off else 0,rate=float(rate.group(1)) if rate else 1,title=re.sub(r'\s*\(.*$','',h)))
CFG=json.load(open('/home/claude/work/draft/cfg.json'))
STEP=.04
out={}
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':960,'height':540})
    pg.goto('file:///mnt/user-data/outputs/storyboard.html');pg.wait_for_timeout(1200)
    pg.add_style_tag(content=css)
    pg.evaluate("document.fonts.load('700 40px \"Space Grotesk\"');document.fonts.load('400 40px \"Space Grotesk\"');document.fonts.load('500 40px \"Space Grotesk\"')");pg.wait_for_timeout(800)
    pg.evaluate("s=>window.__real(s)",spec)
    pg.evaluate("([w,c])=>window.__rpplan(w,c,5.72)",[[0]+[.5]*5,CFG['cfg']])
    pg.evaluate("window.__rpfit()");pg.wait_for_timeout(300)
    for i,(c,sp) in enumerate(zip(CFG['cfg'],CFG['range'])):
        if sp is None or (len(sys.argv)>1 and str(i) not in sys.argv[1].split(',')):continue
        s=sp[0];cov=[];ts=[]
        while s<=sp[1]+1e-9:
            pg.evaluate("([i,s])=>window.__rpscene(i,s)",[i,s])
            im=np.asarray(Image.open(io.BytesIO(pg.screenshot())).convert('RGB').resize((160,90))).astype(int)
            m=(np.abs(im-np.array([255,0,255])).sum(2)>60)&(np.abs(im-np.array([244,244,246])).sum(2)>25)
            cov.append(round(float(m.mean()),4));ts.append(round(s,3));s+=STEP
        out[i]=dict(t=ts,c=cov)
        print(i,'first',next((t for t,v in zip(ts,cov) if v>.003),None),'last',next((t for t,v in reversed(list(zip(ts,cov))) if v>.003),None),'max',max(cov))
json.dump(out,open('/tmp/cov.json','w'))
