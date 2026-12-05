# Reference implementation. Opens the storyboard page, plans the overlaps with window.__rpplan, and renders frames with Playwright (draft 960x540, final 1920x1080). Paths for fonts, logo frames and cfg.json are hardcoded for the test project: adapt them. See references/render-pipeline.md.
import sys,os,re
from playwright.sync_api import sync_playwright
FPS=25;T=38.3
spec=[]
html=open('/mnt/user-data/outputs/storyboard.html').read()
# build spec from cards
for m in re.finditer(r'<section class="card"([^>]*)><h2>([^<]*)</h2><p class="when">([0-9.]+) to ([0-9.]+) s</p>',html):
    at,h,a,b=m.groups();a=float(a) if False else m.group(3);b=m.group(4)
    ids=re.findall(r'[0-9]+\.[0-9]+',re.search(r'\(([^)]*)\)',h).group(1)) if '(' in h and re.search(r'\(([0-9][^)]*)\)',h) else []
    off=re.search(r'data-off="([0-9.]+)"',at);off=float(off.group(1)) if off else 0
    rate=re.search(r'data-rate="([0-9.]+)"',at);rate=float(rate.group(1)) if rate else 1
    spec.append(dict(a=float(m.group(3)),b=float(b),ids=ids,off=off,rate=rate,title=re.sub(r'\s*\(.*$','',h)))
a0,a1=int(sys.argv[1]),int(sys.argv[2]);out=sys.argv[3];os.makedirs(out,exist_ok=True)
css='''@font-face{font-family:"Space Grotesk";font-weight:300;src:url(file:///tmp/npm/node_modules/@fontsource/space-grotesk/files/space-grotesk-latin-300-normal.woff2)}
@font-face{font-family:"Space Grotesk";font-weight:400;src:url(file:///tmp/npm/node_modules/@fontsource/space-grotesk/files/space-grotesk-latin-400-normal.woff2)}
@font-face{font-family:"Space Grotesk";font-weight:500;src:url(file:///tmp/npm/node_modules/@fontsource/space-grotesk/files/space-grotesk-latin-500-normal.woff2)}
@font-face{font-family:"Space Grotesk";font-weight:600;src:url(file:///tmp/npm/node_modules/@fontsource/space-grotesk/files/space-grotesk-latin-600-normal.woff2)}
@font-face{font-family:"Space Grotesk";font-weight:700;src:url(file:///tmp/npm/node_modules/@fontsource/space-grotesk/files/space-grotesk-latin-700-normal.woff2)}
#rp{top:0!important;padding:0!important;z-index:999!important;background:#F4F4F6!important}.rpx,#rpcap{display:none!important}
.rpb{background:#F4F4F6!important;width:960px!important;height:540px!important;margin:0!important;border:0!important;border-radius:0!important;aspect-ratio:auto!important}
.rsc,.rsc *{animation:none!important;transition:none!important}'''
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':960,'height':540})
    pg.goto('file:///mnt/user-data/outputs/storyboard.html');pg.wait_for_timeout(1200)
    pg.add_style_tag(content=css)
    pg.evaluate("document.fonts.load('700 40px \"Space Grotesk\"');document.fonts.load('400 40px \"Space Grotesk\"');document.fonts.load('500 40px \"Space Grotesk\"')")
    pg.wait_for_timeout(800)
    import json
    pg.evaluate("s=>window.__real(s)",spec)
    import json as _k;_C=_k.load(open('/home/claude/work/draft/cfg.json'));CFG=_C['cfg'];WS=_C['W']
    pg.evaluate("([w,c])=>{window.__rpplan(w,c,5.72)}",[WS,CFG])
    pg.evaluate("document.fonts.ready.then(()=>window.__rpfit())");pg.wait_for_timeout(300)
    TOT=pg.evaluate("window.__rpT")
    import json as _j;_j.dump(pg.evaluate("window.__rpA"),open('/tmp/A.json','w'))
    print("total",TOT)
    pg.evaluate("""()=>{const it=window.__rpitems;const L='<div style="position:absolute;inset:0;background:#0A090C;display:grid;place-items:center"><img class="lg" style="height:100%"><div style="position:absolute;left:0;right:0;top:399px;height:34px;overflow:hidden"><div class="urlr" style="text-align:center;font:600 18px/26px system-ui;letter-spacing:.01em;color:rgba(244,244,246,.72)">www.componova.design</div></div></div>';it[it.length-1].w.innerHTML=L;window.__poster=1;document.querySelectorAll('.lgp').forEach(i=>i.src='file:///tmp/logo/f0143.png')}""")

    pg.wait_for_timeout(500)
    A_LOGO=pg.evaluate('window.__rpitems[window.__rpitems.length-1].A');A_DESK=1e9;T=TOT
    for n in range(a0,a1):
        t=n/FPS
        li=143 if t<A_LOGO else min(143,int((t-A_LOGO)*FPS)+1)
        pg.evaluate("([t,li,al])=>{const it=window.__rpitems;const g1=it[it.length-1].w.querySelector('.lg');g1.src='file:///tmp/logo/f'+String(li).padStart(4,'0')+'.png'}",[t,li,A_LOGO])
        pg.evaluate("()=>Promise.all([...document.querySelectorAll('.lg,.lgp')].map(i=>i.decode().catch(()=>0)))")
        pg.evaluate("t=>window.__rpdet(t)",t)
        _A=_j.load(open('/tmp/A.json'));_t0=_A[5]+.5+(2.7-2.6)/spec[5]['rate'];_li=max(1,min(143,int((t-_t0)*FPS)+1))
        pg.evaluate("([li])=>{const st=document.getElementById('x1');let im=st.querySelector('.lga');if(!im){const el=[...st.querySelectorAll('div')].find(d=>d.children.length===0&&/^Componova A$/.test(d.textContent));if(!el)return;el.parentElement.style.background='#0A090C';el.style.display='block';el.innerHTML='<img class=lga style=position:absolute;left:-12%;top:50%;width:124%;transform:translateY(-50%)>';im=el.firstChild}im.src='file:///tmp/logo/f'+String(li).padStart(4,'0')+'.png'}",[_li])
        pg.evaluate("()=>Promise.all([...document.querySelectorAll('.lga')].map(i=>i.decode().catch(()=>0)))")
        pg.evaluate("([t,al])=>{const e=document.querySelector('.urlr');if(e){const v=Math.min(1,Math.max(0,(t-al-.9)/.5));const k=v<.5?4*v*v*v:1-Math.pow(-2*v+2,3)/2;e.style.transform='translateY('+((1-k)*35)+'px)'}}",[t,A_LOGO])
        pg.evaluate("""([t,ad])=>{const e80=v=>{v=Math.min(1,Math.max(0,v));return v<.5?4*v*v*v:1-Math.pow(-2*v+2,3)/2};const lt=t-ad;const off=lt<.5?0:308*e80((lt-.5)/2);const im=document.getElementById('shot');if(im)im.style.top=(-off)+'px'}""",[t,A_DESK])
        pg.screenshot(path=f'{out}/f{n:04d}.jpg',type='jpeg',quality=92)
print('done',a0,a1)
