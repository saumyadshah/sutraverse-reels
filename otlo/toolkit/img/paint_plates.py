"""Code-painted background plates (free fallback when Gemini image quota is 0).
Gouache look: flat layered shapes, soft gradients, ink contours, feTurbulence paper grain + vignette.
usage: python3 paint_plates.py <workdir> [ids...]   -> <workdir>/img/plate_<id>.png (1080x1920)"""
import sys, pathlib, asyncio, random
W, H = 1080, 1920
CHROME = '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'

def defs():
    return '''<defs>
<filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="3" seed="7"/>
<feColorMatrix values="0 0 0 0 .5  0 0 0 0 .42  0 0 0 0 .32  0 0 0 .22 0"/><feComposite in2="SourceGraphic" operator="in"/></filter>
<filter id="wash" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".012" numOctaves="3" seed="3" result="n"/>
<feDisplacementMap in="SourceGraphic" in2="n" scale="18"/></filter>
<filter id="blur8"><feGaussianBlur stdDeviation="8"/></filter><filter id="blur30"><feGaussianBlur stdDeviation="30"/></filter>
<filter id="blur80"><feGaussianBlur stdDeviation="80"/></filter>
<radialGradient id="vig" cx="50%" cy="48%" r="75%"><stop offset="55%" stop-color="#000" stop-opacity="0"/><stop offset="100%" stop-color="#05030c" stop-opacity=".78"/></radialGradient>
<radialGradient id="lampg"><stop offset="0" stop-color="#ffe2a0"/><stop offset=".25" stop-color="#ffb347" stop-opacity=".7"/><stop offset="1" stop-color="#ff8a2a" stop-opacity="0"/></radialGradient>
<pattern id="bandh" width="26" height="26" patternUnits="userSpaceOnUse"><rect width="26" height="26" fill="#b0221d"/><circle cx="6" cy="6" r="2.6" fill="#ffd98a"/><circle cx="19" cy="19" r="2.6" fill="#ffd98a"/></pattern>
<pattern id="marig" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="11" cy="11" r="9" fill="#f2911b"/><circle cx="11" cy="11" r="5" fill="#ffb53a"/><circle cx="8" cy="8" r="2" fill="#ffd36b"/></pattern>
</defs>'''

def finish(body, tint=None):
    t = f'<rect width="{W}" height="{H}" fill="{tint}" opacity=".45" style="mix-blend-mode:soft-light"/>' if tint else ''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{defs()}'
            f'<g filter="url(#wash)">{body}</g>{t}<rect width="{W}" height="{H}" fill="#fff" filter="url(#grain)" style="mix-blend-mode:multiply"/>'
            f'<rect width="{W}" height="{H}" fill="url(#vig)"/></svg>')

def lamp(x, y, s=1.0):
    return (f'<circle cx="{x}" cy="{y-20*s}" r="{120*s}" fill="url(#lampg)" opacity=".85"/>'
            f'<path d="M{x-26*s},{y} Q{x},{y+22*s} {x+26*s},{y} Z" fill="#c8922e" stroke="#3a2210" stroke-width="3"/>'
            f'<path d="M{x},{y-4*s} C{x-9*s},{y-22*s} {x-3*s},{y-34*s} {x},{y-44*s} C{x+4*s},{y-32*s} {x+9*s},{y-22*s} {x},{y-4*s}Z" fill="#ffe08a"/>')

def stars(n, y1, seed=1):
    r = random.Random(seed)
    return ''.join(f'<circle cx="{r.randint(0,W)}" cy="{r.randint(0,y1)}" r="{r.choice([1.5,2,2.5,3.5])}" fill="#fff6d8" opacity="{r.uniform(.4,1):.2f}"/>' for _ in range(n))

def babul(x, y, s=1.0, col='#0e0a1c'):
    br = ''.join(f'<path d="M{x},{y-180*s} q{dx*s},{-60*s} {dx*2*s},{-40*s}" stroke="{col}" stroke-width="{7*s}" fill="none"/>' for dx in (-70, -35, 40, 75))
    return (f'<path d="M{x-8*s},{y} C{x-4*s},{y-90*s} {x+10*s},{y-150*s} {x},{y-190*s}" stroke="{col}" stroke-width="{16*s}" fill="none"/>{br}'
            f'<ellipse cx="{x}" cy="{y-250*s}" rx="{190*s}" ry="{52*s}" fill="{col}"/><ellipse cx="{x+60*s}" cy="{y-282*s}" rx="{110*s}" ry="{34*s}" fill="{col}"/>')

def bhunga(x, y, s=1.0, wall='#2a1d3a', roof='#140d22', lit=False):
    door = f'<path d="M{x-16*s},{y} v{-50*s} a{16*s},{16*s} 0 0 1 {32*s},0 v{50*s}Z" fill="{"#ffb347" if lit else "#0a0612"}"/>'
    return (f'<rect x="{x-70*s}" y="{y-90*s}" width="{140*s}" height="{90*s}" rx="{10*s}" fill="{wall}"/>'
            f'<path d="M{x-92*s},{y-84*s} L{x},{y-190*s} L{x+92*s},{y-84*s}Z" fill="{roof}"/>{door}')

def samadhi():
    b = [f'<rect width="{W}" height="{H}" fill="#24132a"/>',
         '<rect x="0" y="0" width="1080" height="700" fill="#3a1f2c"/>',
         # back wall + doorway with dusk sky
         '<rect x="0" y="380" width="1080" height="820" fill="#5a2f25"/>',
         '<path d="M400,1180 V640 a140,140 0 0 1 280,0 V1180Z" fill="#2b2350"/>',
         '<path d="M400,1180 V640 a140,140 0 0 1 280,0 V1180Z" fill="#f08a4b" opacity=".35" filter="url(#blur30)"/>',
         '<path d="M400,1180 V640 a140,140 0 0 1 280,0" fill="none" stroke="#2a140e" stroke-width="10"/>',
         # roof tiles + posts
         '<path d="M-20,420 L540,180 L1100,420 L1100,470 L540,240 L-20,470Z" fill="#7a2a1a" stroke="#2a110a" stroke-width="6"/>']
    b += [f'<path d="M{x},{300 - abs(540 - x) * .43 + 140} l40,0" stroke="#4a160d" stroke-width="5"/>' for x in range(40, 1060, 60)]
    b += ['<rect x="70" y="450" width="46" height="900" fill="#4a2a14" stroke="#1a0c06" stroke-width="5"/>',
          '<rect x="964" y="450" width="46" height="900" fill="#4a2a14" stroke="#1a0c06" stroke-width="5"/>',
          # floor
          '<path d="M0,1180 H1080 V1920 H0Z" fill="#6b3a22"/>',
          '<path d="M0,1180 H1080 V1920 H0Z" fill="#2a120a" opacity=".45"/>']
    b += [f'<path d="M{540 + (x - 540) * .35},{1180} L{x},1920" stroke="#3a1c10" stroke-width="3" opacity=".6"/>' for x in range(-600, 1700, 150)]
    for cx in (330, 750):  # two tombs, a hand-width apart
        b += [f'<path d="M{cx-185},1560 L{cx-160},1260 Q{cx},1200 {cx+160},1260 L{cx+185},1560Z" fill="#e8dcc0" stroke="#3a2416" stroke-width="6"/>',
              f'<path d="M{cx-170},1500 L{cx-150},1290 Q{cx},1235 {cx+150},1290 L{cx+170},1500Z" fill="#a8191c" stroke="#3a0a0a" stroke-width="5"/>',
              f'<path d="M{cx-120},1495 L{cx-108},1300 Q{cx},1262 {cx+108},1300 L{cx+120},1495Z" fill="#e8741c" opacity=".9"/>',
              f'<path d="M{cx-150},1330 Q{cx},1420 {cx+150},1330" stroke="url(#marig)" stroke-width="24" fill="none"/>',
              f'<path d="M{cx-160},1420 Q{cx},1510 {cx+160},1420" stroke="url(#marig)" stroke-width="24" fill="none"/>',
              f'<path d="M{cx-175},1500 H{cx+175}" stroke="#d4a23a" stroke-width="8"/>']
    b += [lamp(150, 1620, 1.1), lamp(540, 1640, .9), lamp(930, 1620, 1.1), lamp(330, 1250, .7), lamp(750, 1250, .7)]
    b += [f'<circle cx="{x}" cy="{1700 + (x * 7) % 90}" r="9" fill="#f2911b"/>' for x in range(180, 920, 70)]
    return finish(''.join(b), '#ff9a3c')

def kutch_night():
    b = [f'<rect width="{W}" height="{H}" fill="#120d2e"/>',
         '<rect width="1080" height="1250" fill="#1c1748"/>', '<rect width="1080" height="700" fill="#0f0b2a" opacity=".7"/>',
         stars(160, 1100, 4), '<circle cx="760" cy="420" r="210" fill="#fff1c8" opacity=".18" filter="url(#blur80)"/>',
         '<circle cx="760" cy="420" r="96" fill="#fbf1d2"/><circle cx="730" cy="400" r="18" fill="#e6dab8"/><circle cx="790" cy="450" r="12" fill="#e6dab8"/>',
         '<path d="M0,1180 Q300,1120 560,1170 T1080,1150 V1920 H0Z" fill="#3a3460"/>',
         '<path d="M0,1300 Q400,1240 1080,1320 V1920 H0Z" fill="#5a5070"/>',
         '<path d="M0,1500 Q500,1430 1080,1520 V1920 H0Z" fill="#7a6a78"/>']
    r = random.Random(9)
    b += [f'<path d="M{r.randint(0,1080)},{r.randint(1520,1900)} l{r.randint(-80,80)},{r.randint(-30,30)} l{r.randint(-60,60)},{r.randint(-20,40)}" stroke="#3f3448" stroke-width="3" fill="none"/>' for _ in range(40)]
    b += [bhunga(200, 1190, .55, lit=True), bhunga(300, 1185, .45), bhunga(390, 1192, .5, lit=True)]
    b += [babul(880, 1330, 1.1), babul(90, 1310, .8), babul(640, 1200, .45)]
    b += ['<rect width="1080" height="1920" fill="#c9b8ff" opacity=".05" filter="url(#blur30)"/>']
    return finish(''.join(b))

def village_dusk():
    b = [f'<rect width="{W}" height="{H}" fill="#3a1d4a"/>',
         '<rect width="1080" height="400" fill="#4a2a6a"/>', '<rect y="350" width="1080" height="400" fill="#c8507a" opacity=".55"/>',
         '<rect y="650" width="1080" height="400" fill="#f28a3c" opacity=".7" filter="url(#blur30)"/>',
         '<circle cx="250" cy="980" r="90" fill="#ffd27a" opacity=".9"/>',
         # temple
         '<path d="M540,520 L640,760 L440,760Z" fill="#efe3cc" stroke="#3a2416" stroke-width="6"/>',
         '<rect x="430" y="760" width="220" height="380" fill="#f4ead6" stroke="#3a2416" stroke-width="6"/>',
         '<path d="M500,1140 V940 a40,40 0 0 1 80,0 V1140Z" fill="#ff9a3c"/>',
         '<path d="M540,520 V420" stroke="#3a2416" stroke-width="6"/><path d="M540,420 L640,450 L540,480Z" fill="#ff7a1a"/>',
         # mud houses both sides
         '<rect x="-20" y="880" width="380" height="320" fill="#a8683e" stroke="#3a1c0c" stroke-width="6"/><path d="M-40,890 L170,770 L380,890Z" fill="#5a2e1a"/>',
         '<rect x="720" y="860" width="380" height="340" fill="#b0703f" stroke="#3a1c0c" stroke-width="6"/><path d="M700,870 L910,740 L1120,870Z" fill="#5a2e1a"/>',
         '<rect x="110" y="1000" width="110" height="200" fill="#2a1208"/><rect x="104" y="994" width="122" height="14" fill="#e4c070"/>',
         '<rect x="860" y="980" width="110" height="220" fill="#2a1208"/><rect x="854" y="974" width="122" height="14" fill="#e4c070"/>']
    b += [f'<circle cx="{x}" cy="1001" r="5" fill="#fff"/>' for x in range(112, 226, 14)] + [f'<circle cx="{x}" cy="981" r="5" fill="#fff"/>' for x in range(862, 976, 14)]
    b += ['<path d="M0,1200 H1080 V1920 H0Z" fill="#8a4a2a"/>', '<path d="M260,1200 H820 L900,1380 H180Z" fill="#c07a48" stroke="#3a1c0c" stroke-width="6"/>',
          '<path d="M180,1380 H900 V1430 H180Z" fill="#7a3e1e"/>',
          '<rect x="500" y="1250" width="80" height="90" fill="#c8504a" stroke="#3a1c0c" stroke-width="5"/><path d="M540,1250 l-30,-70 M540,1250 l30,-70 M540,1250 v-80" stroke="#2f6a2a" stroke-width="10"/>',
          lamp(330, 1330, .8), lamp(750, 1330, .8),
          '<path d="M0,1500 H1080 V1920 H0Z" fill="#5a2e1a" opacity=".6"/>']
    return finish(''.join(b), '#ff7a4a')

def ashram_night():
    b = [f'<rect width="{W}" height="{H}" fill="#140c22"/>', '<rect width="1080" height="560" fill="#1d1846"/>', stars(70, 520, 11),
         '<circle cx="180" cy="230" r="60" fill="#fbf1d2"/>',
         '<path d="M0,560 H1080 V1250 H0Z" fill="#5a3826"/>', '<path d="M0,560 H1080 V600 H0Z" fill="#3a2214"/>',
         '<path d="M0,1250 H1080 V1920 H0Z" fill="#3a2418"/>',
         '<ellipse cx="540" cy="1520" rx="620" ry="420" fill="#ff8a2a" opacity=".35" filter="url(#blur80)"/>',
         '<ellipse cx="540" cy="1000" rx="420" ry="380" fill="#ff9a3c" opacity=".25" filter="url(#blur80)"/>',
         # trident stand
         '<path d="M860,1300 V720" stroke="#2a1a10" stroke-width="12"/><path d="M800,780 Q800,720 860,700 Q920,720 920,780 M860,700 V650" stroke="#2a1a10" stroke-width="10" fill="none"/>',
         '<path d="M840,760 h40" stroke="#b0221d" stroke-width="16"/>',
         # dhuni pit + fire
         '<ellipse cx="540" cy="1560" rx="230" ry="70" fill="#2a1a12" stroke="#120a06" stroke-width="8"/>',
         '<ellipse cx="540" cy="1545" rx="190" ry="48" fill="#ff6a1a"/>',
         '<path d="M440,1550 C450,1440 500,1420 490,1330 C540,1400 560,1380 560,1290 C610,1380 640,1440 640,1550Z" fill="#ff8a2a"/>',
         '<path d="M480,1550 C490,1470 520,1450 515,1390 C550,1440 570,1430 575,1380 C600,1450 610,1490 605,1550Z" fill="#ffd36b"/>',
         '<path d="M450,1580 l180,-50 M460,1530 l170,60" stroke="#3a1c0c" stroke-width="18"/>',
         '<path d="M150,1700 l12,0 M220,1750 l10,6 M900,1720 l12,-3" stroke="#f2911b" stroke-width="10"/>',
         '<circle cx="240" cy="1660" r="26" fill="#c8922e" stroke="#3a2210" stroke-width="4"/>']
    return finish(''.join(b), '#ff7a2a')

def rann_dawn():
    b = [f'<rect width="{W}" height="{H}" fill="#f4c7b0"/>', '<rect width="1080" height="500" fill="#c9a8d6"/>',
         '<rect y="380" width="1080" height="500" fill="#f2b6a8" filter="url(#blur30)"/>',
         '<circle cx="540" cy="900" r="300" fill="#fff0c8" opacity=".6" filter="url(#blur80)"/>',
         '<circle cx="540" cy="930" r="150" fill="#fff4d6"/>',
         '<rect y="960" width="1080" height="960" fill="#f2ece4"/>', '<rect y="960" width="1080" height="80" fill="#f6d8c8" opacity=".8" filter="url(#blur30)"/>']
    for row in range(14):  # hexagon salt crust receding
        y = 1000 + row ** 1.65 * 14; s = 10 + row * 6
        for k in range(-2, int(1080 / (s * 1.8)) + 3):
            x = k * s * 1.8 + (row % 2) * s * .9
            b.append(f'<path d="M{x-s},{y} l{s*.5},{-s*.35} h{s} l{s*.5},{s*.35} l{-s*.5},{s*.35} h{-s} Z" fill="none" stroke="#cbb8b0" stroke-width="{1 + row * .25:.1f}" opacity=".8"/>')
    b += ['<rect y="980" width="1080" height="140" fill="#fff" opacity=".35" filter="url(#blur30)"/>']
    return finish(''.join(b), '#ffb070')

def anjar_lane():
    b = [f'<rect width="{W}" height="{H}" fill="#3a2a3a"/>', '<path d="M380,0 H700 L620,900 H460Z" fill="#f2a060"/>',
         '<path d="M0,0 H400 L470,1000 L0,1500Z" fill="#a87a52" stroke="#2a1a10" stroke-width="6"/>',
         '<path d="M1080,0 H680 L610,1000 L1080,1500Z" fill="#9a6c48" stroke="#2a1a10" stroke-width="6"/>',
         '<path d="M0,1500 L470,1000 H610 L1080,1500 V1920 H0Z" fill="#7a5a44"/>',
         '<path d="M90,620 L300,700 L300,1100 L90,1180Z" fill="#4a2a14" stroke="#1a0c06" stroke-width="6"/>',
         '<path d="M990,620 L780,700 L780,1100 L990,1180Z" fill="#4a2a14" stroke="#1a0c06" stroke-width="6"/>',
         '<path d="M60,420 L330,520 L330,580 L60,500Z" fill="#5a3a1a"/>',
         '<path d="M250,300 Q540,380 830,300" stroke="#2a1a10" stroke-width="3" fill="none"/>']
    b += [f'<rect x="{x}" y="{318 + abs(540 - x) * -.1 + 40}" width="56" height="110" fill="url(#bandh)"/>' for x in (330, 420, 600, 690)]
    b += [lamp(880, 1050, .7)]
    return finish(''.join(b), '#ff9a50')

PLATES = dict(samadhi=samadhi, kutch_night=kutch_night, village_dusk=village_dusk, ashram_night=ashram_night, rann_dawn=rann_dawn, anjar_lane=anjar_lane)

async def render(wd, ids):
    from playwright.async_api import async_playwright
    out = pathlib.Path(wd) / 'img'; out.mkdir(parents=True, exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        pg = await b.new_page(viewport={'width': W, 'height': H})
        for i in ids:
            await pg.set_content(f'<html><body style="margin:0">{PLATES[i]()}</body></html>')
            await pg.screenshot(path=str(out / f'plate_{i}.png'))
            print('painted', i)
        await b.close()

if __name__ == '__main__':
    asyncio.run(render(sys.argv[1], sys.argv[2:] or list(PLATES)))
