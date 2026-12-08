import base64, random, sys
from pathlib import Path
from playwright.sync_api import sync_playwright

ENG = Path('/home/claude/socius-media/engine')
OUT = Path('/home/claude/xmas/out'); OUT.mkdir(parents=True, exist_ok=True)
b64 = lambda p: base64.b64encode((ENG / p).read_bytes()).decode()
MARK = f"data:image/png;base64,{b64('assets/mark.png')}"
WORD = f"data:image/png;base64,{b64('assets/wordmark.png')}"
FONTS = "".join(
    f"@font-face{{font-family:'{fam}';src:url(data:font/woff2;base64,{b64('fonts/'+f)}) format('woff2');font-weight:{w}}}"
    for fam, f, w in [("Poppins", "poppins-latin-600-normal.woff2", 600), ("Poppins", "poppins-latin-700-normal.woff2", 700),
                      ("Inter", "inter-latin-500-normal.woff2", 500), ("Serif", "instrument-serif-latin-400-italic.woff2", 400)])

BG = "#0C0F22"
GRAD = "linear-gradient(100deg,#B03BFF 0%,#6A5CFF 45%,#1BA6FF 100%)"

def snow(w, h, n, seed, rmin=1.5, rmax=5, keep_out=None):
    random.seed(seed)
    dots = []
    for _ in range(n):
        x, y = random.uniform(0, w), random.uniform(0, h)
        if keep_out and keep_out(x, y):
            continue
        r = random.uniform(rmin, rmax)
        o = random.uniform(.25, .9)
        dots.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="#fff" opacity="{o:.2f}"/>')
    return f'<svg class="fx" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{"".join(dots)}</svg>'

def flake(x, y, s, o=.5, rot=0):
    arms = "".join(
        f'<g transform="rotate({a})"><line x1="0" y1="0" x2="0" y2="-{s}"/><line x1="0" y1="-{s*.55:.1f}" x2="{s*.22:.1f}" y2="-{s*.78:.1f}"/>'
        f'<line x1="0" y1="-{s*.55:.1f}" x2="-{s*.22:.1f}" y2="-{s*.78:.1f}"/></g>' for a in range(0, 360, 60))
    return (f'<g transform="translate({x},{y}) rotate({rot})" stroke="#fff" stroke-width="{max(2, s/12):.1f}" '
            f'stroke-linecap="round" opacity="{o}">{arms}</g>')

# Overlays drawn in the mark's own 503x448 coordinate space
HAT = '''
<g transform="rotate(-24 150 20)">
  <path d="M70,28 C80,-60 150,-120 250,-95 C215,-75 190,-40 215,30 Z" fill="url(#red)"/>
  <path d="M250,-95 C285,-80 300,-40 292,-5" fill="none" stroke="url(#red)" stroke-width="34" stroke-linecap="round"/>
  <circle cx="292" cy="2" r="30" fill="#fff"/>
  <circle cx="284" cy="-6" r="10" fill="#E9ECF5"/>
  <rect x="52" y="10" width="182" height="46" rx="23" fill="#fff"/>
  <rect x="52" y="38" width="182" height="18" rx="9" fill="#E3E7F2"/>
</g>
<defs><linearGradient id="red" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FF4D5E"/><stop offset="1" stop-color="#C3122C"/></linearGradient></defs>
'''
SNOWCAP = '''
<path fill="#fff" d="M118,14 C118,-6 140,-14 160,-8 C175,-20 205,-18 215,-6 C232,-18 262,-16 272,-4
 C290,-16 322,-14 330,-2 C348,-12 378,-6 380,12 C380,22 372,24 366,22
 C360,36 350,44 344,30 C336,22 322,24 310,22 C304,40 292,50 286,30 C276,22 250,24 236,22
 C230,34 222,38 216,24 C200,22 170,24 156,22 C150,42 138,48 134,26 C124,26 118,22 118,14 Z"/>
<path fill="#E3E7F2" d="M134,26 C124,26 118,22 118,14 C130,20 150,20 160,18 C190,20 230,18 262,18 C300,20 340,18 380,12 C380,22 372,24 366,22
 C360,36 350,44 344,30 C336,22 322,24 310,22 C304,40 292,50 286,30 C276,22 250,24 236,22 C230,34 222,38 216,24 C200,22 170,24 156,22 C150,42 138,48 134,26 Z" opacity=".9"/>
'''

def avatar(kind):
    w = h = 1080
    mw = 600; mh = mw * 448 / 503
    mx = (w - mw) / 2; my = (h - mh) / 2 + (40 if kind == 'hat' else 20)
    over = HAT if kind == 'hat' else SNOWCAP
    # keep snow out of the logo box
    ko = lambda x, y: (mx - 30 < x < mx + mw + 30) and (my - 120 < y < my + mh + 30)
    flakes = "" if kind == 'hat' else (flake(205, 300, 34, .35, 10) + flake(880, 760, 28, .3, 25) + flake(860, 300, 22, .25) + flake(215, 790, 20, .25))
    return w, h, f'''
<div style="width:{w}px;height:{h}px;position:relative;overflow:hidden;
  background:radial-gradient(circle at 50% 45%, #1A1F4A 0%, {BG} 62%)">
  {snow(w, h, 110, 7 if kind == 'hat' else 11, 2, 6, ko)}
  <svg class="fx" viewBox="0 0 {w} {h}">{flakes}</svg>
  <img src="{MARK}" style="position:absolute;left:{mx}px;top:{my}px;width:{mw}px">
  <svg style="position:absolute;left:{mx}px;top:{my}px;width:{mw}px;height:{mh}px;overflow:visible" viewBox="0 0 503 448">{over}</svg>
</div>'''

def banner(w, h, safe_left=0, title="Merry Christmas", sub="& a Happy New Year from the Socius team", align='right', scale=1.0, show_mark=True, tag=True):
    s = scale
    mark_html = (f'<img src="{MARK}" style="height:{110*s:.0f}px;margin-right:{28*s:.0f}px">' if show_mark else '')
    tagline = (f'<div style="font:500 {24*s:.0f}px Inter;letter-spacing:.14em;text-transform:uppercase;color:rgba(255,255,255,.55);margin-top:{18*s:.0f}px">'
               f'Partners in building the future</div>') if tag else ''
    just = 'flex-end' if align == 'right' else 'center'
    txt_align = 'right' if align == 'right' else 'center'
    if align == 'right':
        ko = lambda x, y: x > w * .36 and h * .14 < y < h * .86
        flakes = flake(w * .08, h * .28, 26 * s, .22, 12) + flake(w * .29, h * .78, 18 * s, .18) + flake(w * .22, h * .16, 14 * s, .16, 30)
    else:
        ko = lambda x, y: w * .16 < x < w * .84 and h * .24 < y < h * .76
        flakes = flake(w * .08, h * .28, 26 * s, .22, 12) + flake(w * .92, h * .72, 22 * s, .18) + flake(w * .88, h * .16, 14 * s, .16, 30)
    return w, h, f'''
<div style="width:{w}px;height:{h}px;position:relative;overflow:hidden;
  background:radial-gradient(ellipse at 75% 40%, #1E2356 0%, {BG} 60%)">
  {snow(w, h, int(w * h / 3600), w + h, 1.5 * s, 4.5 * s, ko)}
  <svg class="fx" viewBox="0 0 {w} {h}">{flakes}</svg>
  <div style="position:absolute;left:0;right:0;bottom:-2px;height:{h*.16:.0f}px;
     background:linear-gradient(180deg,rgba(255,255,255,0),rgba(255,255,255,.08))"></div>
  <div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:{just};padding:0 {w*.06:.0f}px 0 {safe_left}px">
    {mark_html if align == 'right' else ''}
    <div style="text-align:{txt_align}">
      <div style="font:700 {84*s:.0f}px/1 Poppins;letter-spacing:-.02em;color:#fff">{title.replace('Christmas', '<span class=g>Christmas</span>')}</div>
      <div style="font:400 {44*s:.0f}px/1.2 Serif;font-style:italic;color:rgba(255,255,255,.85);margin-top:{14*s:.0f}px">{sub}</div>
      {tagline}
    </div>
  </div>
</div>'''

PAGE = """<html><head><style>{fonts}*{{margin:0;padding:0;box-sizing:border-box}}body{{background:#000}}
.fx{{position:absolute;inset:0;width:100%;height:100%}}
.g{{background:{grad};-webkit-background-clip:text;background-clip:text;color:transparent}}</style></head><body>{body}</body></html>"""

JOBS = {
    # name: (builder, args)
    'logo-option-A-santa-hat': (avatar, ('hat',)),
    'logo-option-B-snow': (avatar, ('snow',)),
    # X header 1500x500: avatar overlaps bottom-left ~ (0-260, 330-500) on desktop
    'banner-x-socius-1500x500': (banner, (1500, 500), dict(safe_left=340, scale=1.0)),
    'banner-x-jordan-1500x500': (banner, (1500, 500), dict(safe_left=340, scale=1.0, sub="& a Happy New Year from Jordan at Socius")),
    # LinkedIn company cover 1128x191: logo overlaps bottom-left; keep text right
    'banner-linkedin-socius-1128x191': (banner, (1128, 191), dict(safe_left=260, scale=.5)),
    # LinkedIn personal 1584x396: photo overlaps bottom-left (~0-430)
    'banner-linkedin-jordan-1584x396': (banner, (1584, 396), dict(safe_left=480, scale=.85, sub="& a Happy New Year from Jordan at Socius")),
    # Facebook cover 1640x624 (mobile crops sides): centred
    'banner-facebook-socius-1640x624': (banner, (1640, 624), dict(align='center', scale=1.25)),
}

def main(only=None):
    with sync_playwright() as p:
        b = p.chromium.launch()
        for name, job in JOBS.items():
            if only and name not in only:
                continue
            fn, args = job[0], job[1]
            kw = job[2] if len(job) > 2 else {}
            w, h, body = fn(*args, **kw)
            pg = b.new_page(viewport={'width': w, 'height': h})
            pg.set_content(PAGE.format(fonts=FONTS, grad=GRAD, body=body))
            pg.wait_for_timeout(250)
            pg.screenshot(path=str(OUT / f'{name}.png'))
            pg.close()
            print('ok', name)
        b.close()

if __name__ == '__main__':
    main(sys.argv[1:] or None)
