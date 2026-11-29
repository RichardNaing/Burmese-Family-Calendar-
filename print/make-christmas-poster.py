"""Christmas poster template: the original A3 2027 poster (poster.html), unchanged,
scaled onto a pine-green frame that carries the holiday decoration.
Writes poster-xmas.html (then: TPL=poster-xmas.html OUT=out-xmas.html node gen.mjs)."""
import math, random

s = open('poster.html').read()
random.seed(7)

W, H = 297, 420          # mm, A3 portrait
SC = 0.905               # original poster scale on the frame
CW, CH = W * SC, H * SC  # card size
CX = (W - CW) / 2
CY = 24                  # room above for the lights

css = f'''
/* ---- Christmas frame (the poster itself is unchanged) ---- */
html,body{{background:#123528 !important;background-image:none !important}}
.xframe{{position:relative;width:{W}mm;height:{H}mm;overflow:hidden;
  background:radial-gradient(120% 75% at 50% 0%,#2b6149 0%,#18432f 48%,#0d2a1e 100%)}}
.xframe>svg{{position:absolute;left:0;top:0;width:{W}mm;height:{H}mm}}
.xcard{{position:absolute;left:{CX:.2f}mm;top:{CY}mm;width:{CW:.2f}mm;height:{CH:.2f}mm;
  background-color:var(--paper);box-shadow:0 1.2mm 4mm rgba(0,0,0,.45),0 0 0 .35mm rgba(196,154,44,.85),0 0 0 1.4mm rgba(196,154,44,.18)}}
.xcard .page{{transform:scale({SC});transform-origin:0 0;background-color:var(--paper);
  background-image:linear-gradient(135deg,rgba(255,255,255,.55) 0%,rgba(255,255,255,0) 45%,rgba(60,52,40,.06) 100%)}}
.xgreet{{position:absolute;left:0;right:0;top:{CY + CH + 4.2:.1f}mm;text-align:center;color:#f3e3b8}}
.xgreet .en{{font-size:11pt;font-weight:500;font-stretch:100%;letter-spacing:.42em}}
.xgreet .my{{font-size:13pt;line-height:1.5;color:#f3e3b8;margin-left:4mm}}
'''
s = s.replace('</style></head>', css + '</style></head>', 1)


def bulb(x, y, c):
    return (f'<circle cx="{x:.2f}" cy="{y + 3.2:.2f}" r="3.4" fill="{c}" opacity=".55" filter="url(#gl)"/>'
            f'<rect x="{x - 1:.2f}" y="{y:.2f}" width="2" height="1.6" rx=".3" fill="#2a2a2a"/>'
            f'<ellipse cx="{x:.2f}" cy="{y + 3.4:.2f}" rx="1.55" ry="2.15" fill="{c}"/>'
            f'<ellipse cx="{x - .5:.2f}" cy="{y + 2.7:.2f}" rx=".45" ry=".7" fill="#fff" opacity=".55"/>')


def bauble(x, y, r, g):
    return (f'<line x1="{x:.2f}" y1="0" x2="{x:.2f}" y2="{y - r - 1.6:.2f}" stroke="#e9d9a8" stroke-opacity=".6" stroke-width=".25"/>'
            f'<rect x="{x - r * .3:.2f}" y="{y - r - 1.8:.2f}" width="{r * .6:.2f}" height="2" rx=".4" fill="#d6b25a"/>'
            f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="url(#{g})"/>'
            f'<ellipse cx="{x - r * .35:.2f}" cy="{y - r * .4:.2f}" rx="{r * .28:.2f}" ry="{r * .17:.2f}" fill="#fff" opacity=".5" transform="rotate(-30 {x - r * .35:.2f} {y - r * .4:.2f})"/>')


def flake(x, y, r, o):
    arms = ''.join(f'<line x1="{x:.2f}" y1="{y:.2f}" x2="{x + r * math.cos(a):.2f}" y2="{y + r * math.sin(a):.2f}"/>'
                   for a in [i * math.pi / 3 for i in range(6)])
    tips = ''.join(f'<line x1="{x + r * .6 * math.cos(a) + r * .25 * math.cos(a + 1):.2f}" y1="{y + r * .6 * math.sin(a) + r * .25 * math.sin(a + 1):.2f}" '
                   f'x2="{x + r * .6 * math.cos(a):.2f}" y2="{y + r * .6 * math.sin(a):.2f}"/>'
                   f'<line x1="{x + r * .6 * math.cos(a) + r * .25 * math.cos(a - 1):.2f}" y1="{y + r * .6 * math.sin(a) + r * .25 * math.sin(a - 1):.2f}" '
                   f'x2="{x + r * .6 * math.cos(a):.2f}" y2="{y + r * .6 * math.sin(a):.2f}"/>'
                   for a in [i * math.pi / 3 for i in range(6)])
    return f'<g stroke="#fff" stroke-opacity="{o}" stroke-width=".32" stroke-linecap="round">{arms}{tips}</g>'


def holly(x, y, flip):
    f = -1 if flip else 1
    leaf = lambda dx, dy, rot: (f'<path transform="translate({x + dx * f:.2f} {y + dy:.2f}) rotate({rot * f})" '
                                'd="M0 0 C2 -2.2 5 -2.4 8 -1.4 C7 -.4 7.6 .6 8.6 1.2 C6.2 2.6 3 2.4 0 0 Z" fill="#2f7a46" stroke="#1d5130" stroke-width=".3"/>')
    berries = ''.join(f'<circle cx="{x + bx * f:.2f}" cy="{y + by:.2f}" r="1.25" fill="#c62a22"/><circle cx="{x + bx * f - .35:.2f}" cy="{y + by - .4:.2f}" r=".35" fill="#fff" opacity=".6"/>'
                      for bx, by in ((-.6, -.4), (1.3, .5), (.2, 1.6)))
    return leaf(0, 0, -20) + leaf(0, 0, 35) + leaf(0, 0, 160) + berries


svg = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><defs>'
       '<filter id="gl" x="-150%" y="-150%" width="400%" height="400%"><feGaussianBlur stdDeviation="1.3"/></filter>']
for gid, c in (('br', '#c62a22'), ('bg', '#d9a933'), ('bn', '#2e8a4c'), ('bw', '#e9e4d6')):
    svg.append(f'<radialGradient id="{gid}" cx="35%" cy="30%" r="75%"><stop offset="0" stop-color="#fff" stop-opacity=".55"/>'
               f'<stop offset=".25" stop-color="{c}"/><stop offset="1" stop-color="#1a0d08"/></radialGradient>')
svg.append('</defs>')

# stars and snow dots on the green border only (never over the calendar)
def on_border(x, y):
    return not (CX - 2 < x < CX + CW + 2 and CY - 2 < y < CY + CH + 2)

for _ in range(520):
    x, y = random.uniform(0, W), random.uniform(0, H)
    if on_border(x, y):
        svg.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{random.uniform(.18, .62):.2f}" fill="#fff" opacity="{random.uniform(.35, .85):.2f}"/>')
for _ in range(34):
    x, y = random.uniform(3, W - 3), random.uniform(3, H - 3)
    if on_border(x, y) and y > 16:
        svg.append(flake(x, y, random.uniform(1.4, 2.8), round(random.uniform(.45, .8), 2)))

# string of lights across the top
swags, top, sag = 4, 4.5, 9.0
sw = W / swags
d = f'M0 {top}' + ''.join(f' Q{i * sw + sw / 2:.2f} {top + sag * 2} {(i + 1) * sw:.2f} {top}' for i in range(swags))
svg.append(f'<path d="{d}" fill="none" stroke="#0a1d14" stroke-width=".6"/>')
COL = ['#e0332a', '#f2c14e', '#3fa35b', '#f6f1e4', '#2f7fd1']
n = 30
for i in range(n + 1):
    x = i * W / n
    t = (x % sw) / sw
    y = top + sag * 2 * 2 * t * (1 - t)
    svg.append(bulb(x, y, COL[i % len(COL)]))

# baubles in the side margins near the top
for x, y, r, g in ((9, 15.5, 3.6, 'br'), (19, 18, 2.6, 'bg'), (W - 9, 15.5, 3.6, 'bn'), (W - 19, 18, 2.6, 'br')):
    svg.append(bauble(x, y, r, g))

# snow bank along the bottom edge
step = W / 7
bank = f'M0 {H} L0 {H - 6}' + ''.join(f' Q{i * step + step / 2:.2f} {H - 6 - (3.4 if i % 2 else 1.6):.2f} {(i + 1) * step:.2f} {H - 5.4 - (i % 3) * .8:.2f}' for i in range(7)) + f' L{W} {H} Z'
svg.append(f'<path d="{bank}" fill="#eef3f0" opacity=".95"/>')
# holly at the bottom corners, on the snow beside the greeting
gy = H - 9
svg.append(holly(20, gy, False))
svg.append(holly(W - 20, gy, True))
svg.append('</svg>')

s = s.replace('<body><div class="page">', '<body><div class="xframe">' + ''.join(svg) + '<div class="xcard"><div class="page">', 1)
s = s.replace('</div>\n<script>// Render the dimple once',
              '</div></div>\n<div class="xgreet"><span class="en">MERRY CHRISTMAS</span><span class="my">ခရစ္စမတ်ပွဲတော် မင်္ဂလာပါ</span></div></div>\n'
              '<script>// Render the dimple once', 1)
assert '<div class="xframe">' in s and 'class="xgreet"' in s
open('poster-xmas.html', 'w').write(s)
print('ok')
