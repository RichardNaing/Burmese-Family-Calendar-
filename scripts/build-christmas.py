"""Christmas edition of the tactile calendar.

Built from src/tactile.html (same board, dimples, ball physics and Myanmar
calendar data) with a holiday skin: pine backdrop with falling snow, a ribbon
across the top of the board, a red glass bauble with a gold band instead of the
black ball, a star on 25 December and a countdown to Christmas.

Writes christmas/index.html and docs/christmas/index.html.
"""
import base64, os, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
F = os.environ.get('FONTS_DIR', '/tmp/fnt/')


def must_replace(s, old, new, count=1):
    n = s.count(old)
    if n < count:
        raise SystemExit(f'pattern not found ({n}x): {old[:70]!r}')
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

# ---- title
s = must_replace(s, '<title>Burmese Calendar · ပြက္ခဒိန်</title>',
                 '<title>Christmas Calendar · ခရစ္စမတ် ပြက္ခဒိန်</title>')

# ---- palette: warmer paper, gold highlight
s = must_replace(s, '--paper:#eceae6; --ink:#141413; --soft:#8b8983; --mark:#f2c81a;',
                 '--paper:#f2ede3; --ink:#141413; --soft:#8a857b; --mark:#e9b93c; --pine:#1d4a38; --gold:#c49a2c;')

# ---- pine backdrop
s = must_replace(s, '''  background:#d8d5cf;
  background-image:radial-gradient(120% 80% at 30% 0%,#e3e0da 0%,#cfccc5 100%);''',
                 '''  background:#173d2f;
  background-image:radial-gradient(120% 80% at 30% 0%,#2a5e48 0%,#163a2c 55%,#0f2a20 100%);''')

XMAS_CSS = r'''
/* ---------- Christmas skin ---------- */
#snow{position:fixed;inset:0;width:100%;height:100%;pointer-events:none;z-index:0}
.stage{position:relative;z-index:1}
.xmas-ribbon{
  position:absolute;left:0;right:0;top:0;height:20px;z-index:1;
  display:flex;align-items:center;justify-content:center;gap:8px;
  color:#fff6e0;background:linear-gradient(180deg,#c12f24,#9e2219);
  box-shadow:inset 0 -1.5px 0 var(--gold),0 1px 2px rgba(60,20,10,.25);
}
.xmas-ribbon .en{font:500 9px/1 var(--mono);font-stretch:100%;letter-spacing:.18em}
.xmas-ribbon .my{font-family:var(--mm);font-size:10.5px;line-height:1;letter-spacing:0}
.bb-day.xmas .bb-dimple{background:linear-gradient(135deg,#b9c8b8 8%,#d3dfd1 34%,#e9f0e6 60%,#fbfdf9 92%)}
.bb-star{display:inline-block;width:11px;height:11px;margin-left:1px;vertical-align:-1px;
  background:var(--gold);clip-path:polygon(50% 0,61% 35%,98% 35%,68% 57%,79% 91%,50% 70%,21% 91%,32% 57%,2% 35%,39% 35%)}
.bb-tag.xmas{color:#fff;background:linear-gradient(135deg,#c12f24,#9e2219);box-shadow:1px 1px 2px rgba(80,20,10,.3)}
.bb-tag.pine{color:var(--pine)}
.hint,.hint *{color:#cfe0d2 !important}
'''
s = must_replace(s, '\n.bb-foot{position:absolute;left:32px;right:32px}', XMAS_CSS + '\n.bb-foot{position:absolute;left:32px;right:32px}')

s = must_replace(s, '<div class="bb" id="bb">', '<div class="bb" id="bb">\n   <div class="xmas-ribbon" aria-hidden="true"><span class="en">MERRY CHRISTMAS</span><span>·</span><span class="my">ခရစ္စမတ်ပွဲတော် မင်္ဂလာပါ</span></div>')

# ---- star + green dimple on 25 December
s = must_replace(s, "if(th)marks.push('<i class=\"bb-th\" aria-hidden=\"true\"></i>');",
                 "if(th)marks.push('<i class=\"bb-th\" aria-hidden=\"true\"></i>');\n  if(m===12&&d===25)marks.push('<i class=\"bb-star\" aria-hidden=\"true\"></i>');")
s = must_replace(s, "${i.mp===1?' full':''}${k===key(ty,tm,td)?' today':''}",
                 "${i.mp===1?' full':''}${m===12&&d===25?' xmas':''}${k===key(ty,tm,td)?' today':''}")

# ---- countdown tag
s = must_replace(s, " const tags=[];\n",
                 """ const tags=[];
 { const xy=(m===12&&d>25)?y+1:y, days=Math.round((Date.UTC(xy,11,25)-Date.UTC(y,m-1,d))/864e5);
   if(days===0)tags.push('<span class="bb-tag xmas"><span class="my">ခရစ္စမတ် မင်္ဂလာပါ</span> · Merry Christmas</span>');
   else if(days<=60)tags.push(`<span class="bb-tag pine"><span class="my">ခရစ္စမတ်သို့ ${bn(days)} ရက်</span> · ${days} day${days>1?'s':''} to Christmas</span>`); }
""")

# ---- legend entry
s = must_replace(s, '<span><i style="width:5px;height:5px;background:#b08d1a;border-radius:50%"></i>Sabbath</span>',
                 '<span><i style="width:5px;height:5px;background:#b08d1a;border-radius:50%"></i>Sabbath</span>\n    <span><i class="bb-star" style="position:static"></i>Christmas</span>')

# ---- the bauble: red glass instead of the black ball
s = must_replace(s, "img.data[o]=i;img.data[o+1]=i;img.data[o+2]=i*1.03+1;img.data[o+3]=a*255;",
                 "const hi=sheen*190+rim*26;img.data[o]=clamp(52+i*1.7+hi,0,255);img.data[o+1]=clamp(6+i*.16+hi*.86,0,255);"
                 "img.data[o+2]=clamp(8+i*.2+hi*.82,0,255);img.data[o+3]=a*255;")
# gold band where the seam was
s = must_replace(s, "[[.45*K,'rgba(0,0,0,0.5)'],[-.3*K,'rgba(255,255,255,0.27)']]",
                 "[[.5*K,'rgba(92,58,8,0.6)'],[-.25*K,'rgba(244,201,92,0.95)']]")
s = must_replace(s, "ctx.strokeStyle=style;ctx.lineWidth=.55*K;ctx.stroke();",
                 "ctx.strokeStyle=style;ctx.lineWidth=1.5*K;ctx.stroke();")
# the two dots become white sparkles
s = must_replace(s, "ctx.fillStyle=`rgb(${Math.round(246*w)},${Math.round(204*w)},${Math.round(22*w)})`;",
                 "ctx.fillStyle=`rgb(${Math.round(255*w)},${Math.round(251*w)},${Math.round(240*w)})`;")

s = must_replace(s, 'Drag or flick the ball into a day', 'Drag or flick the bauble into a day')

# ---- snow
SNOW = r'''<canvas id="snow" aria-hidden="true"></canvas>
<script>
(()=>{const c=document.getElementById('snow'),x=c.getContext('2d');let W,H,f=[];
const still=matchMedia('(prefers-reduced-motion: reduce)').matches;
function size(){const d=devicePixelRatio||1;W=innerWidth;H=innerHeight;c.width=W*d;c.height=H*d;x.setTransform(d,0,0,d,0,0);
 const n=Math.round(Math.min(140,W*H/9000));f=Array.from({length:n},()=>({x:Math.random()*W,y:Math.random()*H,r:.6+Math.random()*2.2,s:12+Math.random()*30,w:Math.random()*6.28}))}
let last=performance.now();
function frame(t){const dt=Math.min(.05,(t-last)/1000);last=t;x.clearRect(0,0,W,H);
 for(const p of f){if(!still){p.y+=p.s*dt*(.6+p.r/3);p.w+=dt*.8;p.x+=Math.sin(p.w)*.35;if(p.y>H+4){p.y=-4;p.x=Math.random()*W}}
  x.beginPath();x.arc(p.x,p.y,p.r,0,6.283);x.fillStyle=`rgba(255,255,255,${.35+p.r/5})`;x.fill()}
 if(!still)requestAnimationFrame(frame)}
addEventListener('resize',size);size();requestAnimationFrame(frame)})();
</script>
'''
s = must_replace(s, '<body>\n', '<body>\n' + SNOW)

s = s.replace('/*FONTS*/', css).replace('/*ENGINE*/', eng).replace('/*SHARED*/', shared)
for out in ('christmas/index.html', 'docs/christmas/index.html'):
    (ROOT / out).parent.mkdir(parents=True, exist_ok=True)
    (ROOT / out).write_text(s)
print('christmas', len(s))
