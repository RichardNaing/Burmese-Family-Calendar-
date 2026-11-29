"""Christmas edition of the tactile calendar.

The board is the original from src/tactile.html, untouched: same paper,
dimples, black ball, physics and Myanmar calendar data. Only the page behind
it changes: a pine-green night sky, a string of lights across the top, baubles
hanging at the sides, falling snow and a snow bank, plus a greeting under the
board.

Writes christmas/index.html and docs/christmas/index.html.
"""
import base64, os, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
F = os.environ.get('FONTS_DIR', '/tmp/fnt/')


def must_replace(s, old, new):
    if old not in s:
        raise SystemExit(f'pattern not found: {old[:70]!r}')
    return s.replace(old, new)


app = open(ROOT / 'src/app.html').read()
shared = app[app.index('// ================= labels'):app.index('// ================= settings')]
b64 = lambda p: base64.b64encode(open(p, 'rb').read()).decode()
css = ''.join(
    f"@font-face{{font-family:'Noto Sans Myanmar';font-weight:{w};font-style:normal;font-display:swap;"
    f"src:url(data:font/woff2;base64,{b64(F + f'fontsource-noto-sans-myanmar-5.3.0/files/noto-sans-myanmar-myanmar-{w}-normal.woff2')}) format('woff2')}}\n"
    for w in (400, 500))
css += (f"@font-face{{font-family:'Martian Mono Variable';font-style:normal;font-display:swap;font-weight:100 800;"
        f"font-stretch:75% 112.5%;src:url(data:font/woff2;base64,{b64(F + 'mm/package/files/martian-mono-latin-wdth-normal.woff2')}) format('woff2-variations')}}\n")
src = open(ROOT / 'vendor/mmcal/ceMmDateTime.js').read()
src = src[:src.index('(() => {')] + src[src.index('})();', src.index('(() => {')) + 5:]
eng = src[:src.index('class ceMmChronicle {')].replace('</script', '<\\/script')

s = open(ROOT / 'src/tactile.html').read()

s = must_replace(s, '<title>Burmese Calendar · ပြက္ခဒိန်</title>',
                 '<title>Christmas Calendar · ခရစ္စမတ် ပြက္ခဒိန်</title>')

# ---- background only: night pine sky, room at the top for the lights
s = must_replace(s, '''  background:#d8d5cf;
  background-image:radial-gradient(120% 80% at 30% 0%,#e3e0da 0%,#cfccc5 100%);''',
                 '''  background:#123528;
  background-image:radial-gradient(120% 70% at 50% 0%,#2b6149 0%,#18432f 45%,#0d2a1e 100%);
  background-attachment:fixed;''')
s = must_replace(s, 'padding:max(16px,env(safe-area-inset-top)) 12px 24px;',
                 'padding:calc(max(16px,env(safe-area-inset-top)) + 58px) 12px 120px;')

XMAS_CSS = r'''
/* ---------- Christmas background (the board itself is unchanged) ---------- */
#snow,#decor{position:fixed;inset:0;width:100%;height:100%;pointer-events:none;z-index:0}
.stage{position:relative;z-index:1}
.hint,.hint *{color:#d6e6d9 !important}
.greet{margin:18px 0 0;text-align:center;color:#f6e7c1;font-family:var(--mono);font-stretch:100%;
  font-size:12px;letter-spacing:.2em;position:relative;z-index:1}
.greet{text-shadow:0 1px 3px rgba(0,20,10,.8)}
.greet .my{display:block;margin-top:4px;font-family:var(--mm);font-size:15px;letter-spacing:0}
@keyframes twinkle{0%,100%{opacity:1}50%{opacity:.35}}
#decor .bulb{animation:twinkle 2.4s ease-in-out infinite}
@media (prefers-reduced-motion: reduce){#decor .bulb{animation:none}}
'''
s = must_replace(s, '\n.bb-foot{position:absolute;left:32px;right:32px}',
                 XMAS_CSS + '\n.bb-foot{position:absolute;left:32px;right:32px}')

# greeting under the board, after the existing hint
s = must_replace(s, '<span class="my">ဘောလုံးကို ရက်တစ်ရက်ထဲ ဆွဲချပါ</span></p>',
                 '<span class="my">ဘောလုံးကို ရက်တစ်ရက်ထဲ ဆွဲချပါ</span></p>\n'
                 ' <p class="greet">MERRY CHRISTMAS<span class="my">ခရစ္စမတ်ပွဲတော် မင်္ဂလာပါ</span></p>')

DECOR = r'''<svg id="decor" aria-hidden="true"></svg>
<canvas id="snow" aria-hidden="true"></canvas>
<script>
(()=>{
const NS='http://www.w3.org/2000/svg',svg=document.getElementById('decor');
const el=(n,a,p)=>{const e=document.createElementNS(NS,n);for(const k in a)e.setAttribute(k,a[k]);(p||svg).appendChild(e);return e};
const COLORS=['#e0332a','#f2c14e','#3fa35b','#f6f1e4','#2f7fd1'];
function bauble(g,x,y,r,c){
 el('line',{x1:x,y1:0,x2:x,y2:y-r-4,stroke:'rgba(240,220,170,.55)','stroke-width':1},g);
 el('rect',{x:x-r*.28,y:y-r-5,width:r*.56,height:6,rx:1.5,fill:'#d6b25a'},g);
 el('circle',{cx:x,cy:y,r,fill:`url(#b${c})`},g);
 el('ellipse',{cx:x-r*.35,cy:y-r*.38,rx:r*.28,ry:r*.18,fill:'rgba(255,255,255,.55)',transform:`rotate(-30 ${x-r*.35} ${y-r*.38})`},g);
}
function draw(){
 svg.innerHTML='';const W=innerWidth,H=innerHeight;svg.setAttribute('viewBox',`0 0 ${W} ${H}`);
 const defs=el('defs',{});
 ['#c62a22','#d9a933','#2e8a4c','#e9e4d6'].forEach((c,i)=>{const g=el('radialGradient',{id:'b'+i,cx:'35%',cy:'30%',r:'75%'},defs);
  el('stop',{offset:'0%','stop-color':'#fff','stop-opacity':.55},g);el('stop',{offset:'25%','stop-color':c},g);el('stop',{offset:'100%','stop-color':'#1a0d08'},g)});
 const glow=el('filter',{id:'glow',x:'-100%',y:'-100%',width:'300%',height:'300%'},defs);el('feGaussianBlur',{stdDeviation:3.5},glow);
 for(let i=0;i<Math.round(W*H/16000);i++)el('circle',{cx:Math.random()*W,cy:Math.random()*H*.7,r:Math.random()*.9+.3,fill:'rgba(255,248,220,.5)'});
 // string of lights: sagging swags across the top
 const swags=Math.max(2,Math.round(W/320)),sw=W/swags,top=8,sag=17;
 let d=`M0 ${top}`;for(let i=0;i<swags;i++){const x0=i*sw;d+=` Q${x0+sw/2} ${top+sag*4} ${x0+sw} ${top}`}
 el('path',{d,fill:'none',stroke:'#0b1f16','stroke-width':2});
 const n=Math.round(W/38);
 for(let i=0;i<=n;i++){const x=i*W/n,t=(x%sw)/sw,y=top+sag*4*t*(1-t)*2*.5*2;const c=COLORS[i%COLORS.length];
  const g=el('g',{class:'bulb',style:`animation-delay:${(i*0.37)%2.4}s`});
  el('circle',{cx:x,cy:y+9,r:7,fill:c,filter:'url(#glow)',opacity:.85},g);
  el('rect',{x:x-2.5,y:y+1,width:5,height:4,fill:'#2b2b2b'},g);
  el('ellipse',{cx:x,cy:y+10,rx:4,ry:5.5,fill:c},g);}
 // baubles hanging beside the board (smaller at the edges on phones)
 const side=Math.max(0,(W-560)/2);
 const hang=[[.18,140,20,0],[.55,230,15,1],[.82,175,18,2],[.36,300,12,3]];
 hang.forEach(([fx,y,r,c])=>{
  if(side>50){bauble(svg,side*fx,y,r,c);bauble(svg,W-side*fx,y+30,r,(c+2)%4)}
  else{bauble(svg,8+fx*8,y*.6+40,r*.55,c);bauble(svg,W-8-fx*8,y*.6+70,r*.55,(c+2)%4)}});
 // snow bank
 const step=W/8,bh=W<700?16:34,bs=W<700?.45:1;let b=`M0 ${H} L0 ${H-bh}`;
 for(let i=0;i<8;i++)b+=` Q${i*step+step/2} ${H-bh-(i%2?18:8)*bs} ${(i+1)*step} ${H-bh+4-(i%3)*4*bs}`;
 el('path',{d:b+` L${W} ${H} Z`,fill:'#eef3f0',opacity:.92});
}
addEventListener('resize',draw);draw();

const c=document.getElementById('snow'),x=c.getContext('2d');let W,H,f=[];
const still=matchMedia('(prefers-reduced-motion: reduce)').matches;
function size(){const dpr=devicePixelRatio||1;W=innerWidth;H=innerHeight;c.width=W*dpr;c.height=H*dpr;x.setTransform(dpr,0,0,dpr,0,0);
 const n=Math.round(Math.min(150,W*H/8500));f=Array.from({length:n},()=>({x:Math.random()*W,y:Math.random()*H,r:.6+Math.random()*2.3,s:12+Math.random()*30,w:Math.random()*6.28}))}
let last=performance.now();
function frame(t){const dt=Math.min(.05,(t-last)/1000);last=t;x.clearRect(0,0,W,H);
 for(const p of f){if(!still){p.y+=p.s*dt*(.6+p.r/3);p.w+=dt*.8;p.x+=Math.sin(p.w)*.35;if(p.y>H+4){p.y=-4;p.x=Math.random()*W}}
  x.beginPath();x.arc(p.x,p.y,p.r,0,6.283);x.fillStyle=`rgba(255,255,255,${.35+p.r/5})`;x.fill()}
 if(!still)requestAnimationFrame(frame)}
addEventListener('resize',size);size();requestAnimationFrame(frame);
})();
</script>
'''
s = must_replace(s, '<body>\n', '<body>\n' + DECOR)

s = s.replace('/*FONTS*/', css).replace('/*ENGINE*/', eng).replace('/*SHARED*/', shared)
for out in ('christmas/index.html', 'docs/christmas/index.html'):
    (ROOT / out).parent.mkdir(parents=True, exist_ok=True)
    (ROOT / out).write_text(s)
print('christmas', len(s))
