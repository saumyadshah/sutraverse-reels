"""OTLO Illustrated · code-drawn character rigs (Studio 3.0, 25 Dec 2026). First set: Jesal and Toral.
Each rig is an SVG <g> built from layered paths (skin planes, soft shading, ink contours) with named parts that GSAP can move:
  #<id>-lidL/#<id>-lidR (eyelids: scaleY 0→1 to blink/close), #<id>-browL/#<id>-browR (brow lift/frown), #<id>-mouth,
  #<id>-head (head tilt), #<id>-eyes (gaze shift).
Variants: jesal(outlaw | sadhu, mood fierce|calm), toral(), shadow() for a silhouette of any rig.
Style: stylised Gujarati folk-painting look, thin dark contours with weight variation, airbrushed shading in flat planes,
rim light from the scene's light source (warm for fire/lamps)."""

INK = '#1e130d'

def defs(uid):
    return f'''<defs>
<radialGradient id="{uid}-skin" cx="42%" cy="38%" r="70%"><stop offset="0" stop-color="#c99067"/><stop offset=".65" stop-color="#a86d47"/><stop offset="1" stop-color="#7d4b2e"/></radialGradient>
<radialGradient id="{uid}-skinF" cx="55%" cy="38%" r="70%"><stop offset="0" stop-color="#d9a37b"/><stop offset=".65" stop-color="#bd8259"/><stop offset="1" stop-color="#8e5a37"/></radialGradient>
<linearGradient id="{uid}-pagdi" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#c0362c"/><stop offset=".55" stop-color="#8f1f1c"/><stop offset="1" stop-color="#5a1012"/></linearGradient>
<linearGradient id="{uid}-cloth" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f3e9d6"/><stop offset="1" stop-color="#cdbb9b"/></linearGradient>
<linearGradient id="{uid}-saffron" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f08a2a"/><stop offset="1" stop-color="#b8531a"/></linearGradient>
<linearGradient id="{uid}-odhni" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#a3243a"/><stop offset=".6" stop-color="#701628"/><stop offset="1" stop-color="#4a0d1b"/></linearGradient>
<linearGradient id="{uid}-choli" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2f7a5a"/><stop offset="1" stop-color="#174a37"/></linearGradient>
<radialGradient id="{uid}-blush" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#c0503a" stop-opacity=".35"/><stop offset="1" stop-color="#c0503a" stop-opacity="0"/></radialGradient>
<filter id="{uid}-soft" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="6"/></filter>
<pattern id="{uid}-dots" width="18" height="18" patternUnits="userSpaceOnUse"><circle cx="9" cy="9" r="2.2" fill="#f7e9cf" opacity=".85"/></pattern>
<pattern id="{uid}-mirror" width="34" height="34" patternUnits="userSpaceOnUse"><circle cx="17" cy="17" r="4.2" fill="#e8d9a8"/><circle cx="17" cy="17" r="2" fill="#fff8e0"/></pattern>
</defs>'''

def _eye(uid, side, cx, cy, w, h, iris='#3a2216', lid_col='#a86d47', kajal=False):
    """almond eye with sclera, iris, pupil, catch-light, an upper-lid line, and a separate lid for blinking"""
    l, r, t, b = cx - w / 2, cx + w / 2, cy - h / 2, cy + h / 2
    almond = f'M{l},{cy} Q{cx - w * .15},{t - h * .15} {r},{cy - h * .1} Q{cx + w * .1},{b + h * .1} {l},{cy} Z'
    k = 3.6 if kajal else 2.6
    return f'''<g id="{uid}-eye{side}">
<path d="{almond}" fill="#f4ead8"/>
<clipPath id="{uid}-ec{side}"><path d="{almond}"/></clipPath>
<g clip-path="url(#{uid}-ec{side})"><g class="{uid}-gaze"><circle cx="{cx}" cy="{cy}" r="{h * .48}" fill="{iris}"/><circle cx="{cx}" cy="{cy}" r="{h * .22}" fill="#0b0705"/>
<circle cx="{cx + h * .16}" cy="{cy - h * .16}" r="{h * .1}" fill="#fff"/></g>
<path id="{uid}-lid{side}" d="M{l - 4},{t - h * .6} L{r + 4},{t - h * .6} L{r + 4},{b + 4} L{l - 4},{b + 4} Z" fill="{lid_col}" style="transform-box:fill-box;transform-origin:50% 0%;transform:scaleY(0)"/></g>
<path d="M{l},{cy} Q{cx - w * .15},{t - h * .15} {r},{cy - h * .1}" fill="none" stroke="{INK}" stroke-width="{k}" stroke-linecap="round"/>
<path d="M{l + w * .2},{b - h * .05} Q{cx + w * .1},{b + h * .12} {r - w * .05},{cy + h * .12}" fill="none" stroke="{INK}" stroke-width="1.2" opacity=".55"/>
</g>'''

def jesal(uid='js', variant='outlaw', mood='fierce', rim='#ff9a3c'):
    """bust, three-quarter view facing screen-left; 600x800 box. variant outlaw (red Kutchi pagdi, white angarkha, maroon shawl)
    or sadhu (saffron cloth over the head, rudraksha, tilak). mood fierce (brows down) or calm (brows soft, eyes half-closed)."""
    skin = f'url(#{uid}-skin)'
    brow_l = 'M196,318 Q236,300 272,318' if mood == 'fierce' else 'M196,306 Q236,292 272,302'
    brow_r = 'M318,316 Q350,298 384,306' if mood == 'fierce' else 'M318,302 Q350,290 384,298'
    if mood == 'fierce': brow_l, brow_r = 'M198,300 Q240,304 274,324', 'M318,324 Q352,302 386,300'
    if variant == 'outlaw':
        body = f'''<path d="M70,800 C80,660 140,590 228,560 L258,548 L330,548 L370,560 C470,590 540,660 560,800 Z" fill="url(#{uid}-cloth)" stroke="{INK}" stroke-width="3"/>
<path d="M258,548 C270,600 290,640 300,700 C312,640 326,600 338,548" fill="none" stroke="#b8a37f" stroke-width="3"/>
<path d="M250,552 C262,600 284,646 300,706 C316,646 334,600 346,552" fill="none" stroke="#9b2b24" stroke-width="7" stroke-dasharray="2 10" stroke-linecap="round"/>
<path d="M430,600 C470,640 500,720 512,800 L560,800 C548,690 520,620 470,585 Z" fill="#7a1a1e" stroke="{INK}" stroke-width="3"/>
<path d="M90,800 C110,700 160,630 232,592 C210,660 196,740 190,800 Z" fill="#6e1619" stroke="{INK}" stroke-width="3"/>
<path d="M120,760 C150,700 180,660 214,630" fill="none" stroke="#a2342e" stroke-width="2" opacity=".7"/>
<path d="M370,566 C440,590 500,640 530,720" fill="none" stroke="{rim}" stroke-width="5" opacity=".55"/>'''
        head_top = f'''<path d="M150,300 C140,200 210,138 300,136 C392,134 452,196 448,288 C452,300 440,312 424,300 C410,250 370,226 300,226 C226,228 186,256 176,306 C166,318 150,314 150,300 Z" fill="url(#{uid}-pagdi)" stroke="{INK}" stroke-width="3"/>
<path d="M152,290 C178,220 240,186 300,186 C366,186 420,214 446,276" fill="none" stroke="#5a1012" stroke-width="4"/>
<path d="M160,262 C196,196 252,164 312,164 C370,166 416,196 440,240" fill="none" stroke="#e0584a" stroke-width="3" opacity=".7"/>
<path d="M170,236 C210,180 262,154 318,154" fill="none" stroke="#5a1012" stroke-width="3"/>
<path d="M150,300 C140,200 210,138 300,136 C392,134 452,196 448,288 C452,300 440,312 424,300 C410,250 370,226 300,226 C226,228 186,256 176,306 C166,318 150,314 150,300 Z" fill="url(#{uid}-dots)" opacity=".35"/>
<path d="M300,136 C330,110 380,104 412,124 C392,128 366,140 350,160 Z" fill="#a52a24" stroke="{INK}" stroke-width="3"/>
<path d="M412,124 C440,140 450,170 446,200" fill="none" stroke="{rim}" stroke-width="4" opacity=".6"/>'''
        extra = ''
    else:
        body = f'''<path d="M70,800 C80,660 140,590 228,560 L258,548 L330,548 L370,560 C470,590 540,660 560,800 Z" fill="url(#{uid}-saffron)" stroke="{INK}" stroke-width="3"/>
<path d="M150,800 C190,690 250,620 330,600 C410,620 470,700 500,800" fill="none" stroke="#9a4214" stroke-width="3" opacity=".7"/>
<g fill="#5a2f1a" stroke="{INK}" stroke-width="1.2">''' + ''.join(f'<circle cx="{300 + 70 * __import__("math").cos(a / 10)}" cy="{560 + 110 * abs(__import__("math").sin(a / 10))}" r="7"/>' for a in range(-14, 15, 2)) + f'''</g>
<path d="M370,566 C440,590 500,640 530,720" fill="none" stroke="{rim}" stroke-width="5" opacity=".55"/>'''
        head_top = f'''<path d="M138,330 C120,210 200,124 300,124 C404,124 476,206 462,330 C470,420 446,520 424,560 L400,470 C420,380 410,270 300,236 C196,262 176,370 196,470 L176,560 C150,520 130,420 138,330 Z" fill="url(#{uid}-saffron)" stroke="{INK}" stroke-width="3"/>
<path d="M170,250 C210,180 260,150 320,150" fill="none" stroke="#ffb15c" stroke-width="3" opacity=".7"/>
<path d="M420,250 C446,300 452,380 440,460" fill="none" stroke="{rim}" stroke-width="4" opacity=".6"/>'''
        extra = f'<path d="M282,240 L300,206 L318,240" fill="none" stroke="#f5efe0" stroke-width="5"/><path d="M300,214 L300,262" stroke="#c0362c" stroke-width="4"/>'
    hair = (f'<path d="M176,300 C172,340 178,370 190,392 C196,360 196,330 204,304 Z" fill="#1a0f0a"/><path d="M424,298 C430,330 426,360 414,382 C410,352 408,326 400,300 Z" fill="#1a0f0a"/>' if variant == 'outlaw' else '')
    lid_col = '#a86d47'
    mouth = ('M268,452 Q300,446 334,450' if mood == 'fierce' else 'M270,452 Q300,460 332,450')
    calm_lids = mood == 'calm'
    face = f'''<g id="{uid}-head" style="transform-origin:300px 520px">
<path d="M262,470 L262,560 C280,580 330,580 348,560 L348,470 Z" fill="#8e5a37" stroke="{INK}" stroke-width="3"/>
<path d="M178,300 C170,380 186,450 222,496 C248,528 280,540 304,540 C340,538 372,516 394,480 C418,440 428,380 422,300 C400,250 340,228 300,228 C246,230 196,252 178,300 Z" fill="{skin}" stroke="{INK}" stroke-width="3"/>
<path d="M408,330 C440,318 452,352 438,384 C430,402 414,406 404,398" fill="#a86d47" stroke="{INK}" stroke-width="2.6"/><path d="M418,346 C428,350 430,366 422,380" fill="none" stroke="{INK}" stroke-width="1.6"/>
<ellipse cx="236" cy="410" rx="36" ry="22" fill="url(#{uid}-blush)"/>
<path d="M392,312 C412,360 410,430 386,480" fill="none" stroke="{rim}" stroke-width="6" opacity=".5" stroke-linecap="round"/>
<g class="{uid}-beard" fill="#2a1a12" opacity=".55">''' + ''.join(f'<circle cx="{x}" cy="{y}" r="1.6"/>' for x in range(214, 392, 8) for y in range(452, 532, 8) if ((x - 303) / 90) ** 2 + ((y - 430) / 104) ** 2 < 1) + f'''</g>
<path d="M204,452 C218,500 260,538 304,540 C350,538 384,506 398,454 C380,500 350,522 304,524 C262,522 228,500 204,452 Z" fill="#2a1a12" opacity=".8"/>
{_eye(uid, 'L', 236, 344, 58, 24, lid_col=lid_col)}
{_eye(uid, 'R', 350, 342, 50, 22, lid_col=lid_col)}
<path id="{uid}-browL" d="{brow_l}" fill="none" stroke="#1a0f0a" stroke-width="10" stroke-linecap="round"/>
<path id="{uid}-browR" d="{brow_r}" fill="none" stroke="#1a0f0a" stroke-width="9" stroke-linecap="round"/>
<path d="M292,350 C288,380 282,404 276,416 C286,424 304,424 312,418" fill="none" stroke="{INK}" stroke-width="2.8" stroke-linecap="round"/>
<path d="M280,416 C276,412 274,418 280,420 M308,418 C312,414 314,420 308,422" fill="none" stroke="{INK}" stroke-width="1.6"/>
<path d="M300,428 C268,424 236,436 214,422 C202,414 196,398 206,392 C204,406 214,414 228,414 C252,414 276,410 300,414 C324,410 350,414 372,414 C386,414 396,406 394,392 C404,398 398,414 386,422 C364,436 332,424 300,428 Z" fill="#1a0f0a" stroke="{INK}" stroke-width="1.5"/>
<path id="{uid}-mouth" d="{mouth}" fill="none" stroke="#5a2a1e" stroke-width="4" stroke-linecap="round"/>
{hair}
{head_top}
{extra}
</g>'''
    lids = ''
    if calm_lids:
        lids = f'<style>#{uid}-lidL,#{uid}-lidR{{transform:scaleY(.55)!important}}</style>'
    return f'<g id="{uid}">{defs(uid)}{lids}{body}{face}</g>'

def toral(uid='tr', rim='#ffb45c', eyes='open'):
    """bust, three-quarter view facing screen-right; 600x800 box. Maroon odhni with mirror-work over the head, green kanjari,
    silver hansdi necklace, gold nath with chain, bindi, jhumka; serene face."""
    skin = f'url(#{uid}-skinF)'
    return f'''<g id="{uid}">{defs(uid)}
<path d="M60,800 C70,670 130,600 220,566 L262,552 L338,552 L380,566 C470,600 530,670 540,800 Z" fill="url(#{uid}-choli)" stroke="{INK}" stroke-width="3"/>
<path d="M262,556 C280,600 300,610 320,600 C330,590 336,570 338,556" fill="#bd8259" stroke="{INK}" stroke-width="2"/>
<path d="M230,600 C260,640 340,640 372,600" fill="none" stroke="#d8dde2" stroke-width="12" stroke-linecap="round"/>
<path d="M230,600 C260,640 340,640 372,600" fill="none" stroke="#8d969e" stroke-width="2"/>
<g id="{uid}-head" style="transform-origin:300px 540px">
<path d="M254,470 L254,566 C276,584 326,584 346,566 L346,470 Z" fill="#a46d47" stroke="{INK}" stroke-width="3"/>
<path d="M188,300 C176,380 190,446 220,488 C244,520 276,534 302,534 C334,532 364,512 386,478 C414,436 426,378 418,300 C398,252 346,230 300,230 C248,232 204,254 188,300 Z" fill="{skin}" stroke="{INK}" stroke-width="3"/>
<path d="M150,330 C150,226 218,150 304,150 C392,150 456,224 452,330 C440,300 420,260 390,244 C356,226 326,232 300,236 C268,232 238,228 206,250 C180,270 164,300 150,330 Z" fill="#1a110c" stroke="{INK}" stroke-width="2"/>
<ellipse cx="360" cy="404" rx="34" ry="20" fill="url(#{uid}-blush)"/><ellipse cx="236" cy="404" rx="26" ry="16" fill="url(#{uid}-blush)"/>
<path d="M212,330 C204,370 206,420 222,456" fill="none" stroke="{rim}" stroke-width="6" opacity=".45" stroke-linecap="round"/>
{_eye(uid, 'L', 250, 344, 48, 22, lid_col='#bd8259', kajal=True)}
{_eye(uid, 'R', 360, 346, 58, 25, lid_col='#bd8259', kajal=True)}
<path id="{uid}-browL" d="M222,312 Q252,298 280,310" fill="none" stroke="#1a0f0a" stroke-width="6" stroke-linecap="round"/>
<path id="{uid}-browR" d="M324,310 Q360,294 394,308" fill="none" stroke="#1a0f0a" stroke-width="6.5" stroke-linecap="round"/>
<circle cx="304" cy="296" r="7" fill="#c0242a"/>
<path d="M310,352 C316,382 322,404 328,414 C318,422 302,422 294,416" fill="none" stroke="{INK}" stroke-width="2.6" stroke-linecap="round"/>
<path d="M296,416 C292,412 290,418 296,420 M324,416 C328,412 330,418 324,420" fill="none" stroke="{INK}" stroke-width="1.5"/>
<circle cx="333" cy="414" r="11" fill="none" stroke="#e6b84a" stroke-width="3.4"/><circle cx="342" cy="420" r="3" fill="#e8343a"/>
<path d="M342,420 C380,420 410,392 420,366" fill="none" stroke="#e6b84a" stroke-width="1.6" stroke-dasharray="3 3"/>
<path d="M276,458 Q302,450 330,458 Q304,474 276,458 Z" fill="#9c3a30" stroke="{INK}" stroke-width="1.6"/>
<path id="{uid}-mouth" d="M278,458 Q304,464 330,458" fill="none" stroke="#5a2018" stroke-width="2.4" stroke-linecap="round"/>
<path d="M412,360 C424,364 428,380 420,392" fill="#bd8259" stroke="{INK}" stroke-width="2"/>
<g fill="#e6b84a" stroke="{INK}" stroke-width="1.2"><circle cx="420" cy="398" r="7"/><path d="M408,404 L432,404 L428,428 L412,428 Z"/></g>
<path d="M120,560 C110,380 160,190 300,150 C450,140 520,330 500,560 C480,520 466,460 460,400 C452,300 420,226 352,196 C320,186 280,186 248,198 C180,230 150,310 146,420 C144,480 136,520 120,560 Z" fill="url(#{uid}-odhni)" stroke="{INK}" stroke-width="3"/>
<path d="M120,560 C110,380 160,190 300,150 C450,140 520,330 500,560 C480,520 466,460 460,400 C452,300 420,226 352,196 C320,186 280,186 248,198 C180,230 150,310 146,420 C144,480 136,520 120,560 Z" fill="url(#{uid}-mirror)" opacity=".55"/>
<path d="M146,420 C150,310 180,230 248,198 C280,186 320,186 352,196 C420,226 452,300 460,400" fill="none" stroke="#e6b84a" stroke-width="7"/>
<path d="M146,420 C150,310 180,230 248,198 C280,186 320,186 352,196 C420,226 452,300 460,400" fill="none" stroke="#a3243a" stroke-width="2" stroke-dasharray="4 6"/>
<path d="M470,300 C496,380 502,470 494,550" fill="none" stroke="{rim}" stroke-width="5" opacity=".55"/>
</g>
<path d="M60,800 C80,700 110,620 140,560 C200,600 230,680 236,800 Z" fill="url(#{uid}-odhni)" stroke="{INK}" stroke-width="3"/>
<path d="M60,800 C80,700 110,620 140,560 C200,600 230,680 236,800 Z" fill="url(#{uid}-mirror)" opacity=".45"/>
<path d="M140,560 C200,600 230,680 236,800" fill="none" stroke="#e6b84a" stroke-width="6"/>
</g>{'<style>#' + uid + '-lidL,#' + uid + '-lidR{transform:scaleY(.62)!important}</style>' if eyes == 'lowered' else ''}'''

def ektaro_hand(uid='ek'):
    """insert: Toral's hand plucking an ektaro (one-string drone instrument), bangles; 600x800"""
    return f'''<g id="{uid}">{defs(uid)}
<path d="M300,20 L300,560" stroke="#6b3f1f" stroke-width="16" stroke-linecap="round"/><path d="M300,20 L300,560" stroke="#a46a35" stroke-width="5"/>
<path d="M290,40 L310,40 L310,70 L290,70 Z" fill="#4a2a14"/>
<ellipse cx="300" cy="640" rx="130" ry="120" fill="#b88442" stroke="{INK}" stroke-width="3"/><ellipse cx="300" cy="640" rx="96" ry="88" fill="#8a5a28" opacity=".6"/>
<path d="M210,600 C240,560 360,560 390,600" fill="none" stroke="#e0b070" stroke-width="3" opacity=".7"/>
<path id="{uid}-string" d="M314,50 L314,640" stroke="#f5e9c8" stroke-width="2"/>
<g id="{uid}-hand" style="transform-origin:420px 470px">
<path d="M560,560 C520,520 470,500 430,488 C406,482 384,486 372,476 C360,466 366,452 380,452 C400,452 420,458 436,456" fill="url(#{uid}-skinF)" stroke="{INK}" stroke-width="3"/>
<path d="M436,456 C410,440 378,430 352,428 C338,428 334,442 346,448 C366,456 392,462 412,468" fill="url(#{uid}-skinF)" stroke="{INK}" stroke-width="2.6"/>
<path d="M418,440 C394,424 366,412 344,410 C330,410 328,424 340,430 C360,438 384,446 404,452" fill="url(#{uid}-skinF)" stroke="{INK}" stroke-width="2.6"/>
<path d="M346,448 C340,450 338,444 342,440 M340,430 C334,432 332,426 336,422" fill="none" stroke="#f0d0b0" stroke-width="2"/>
<path d="M560,560 C540,600 520,640 500,700 L600,760 L600,560 Z" fill="url(#{uid}-skinF)" stroke="{INK}" stroke-width="3"/>
<g stroke="{INK}" stroke-width="1.5"><path d="M548,520 C560,560 560,600 548,640" stroke-width="11" stroke="#c0242a"/><path d="M566,518 C578,560 578,600 566,640" stroke-width="11" stroke="#e6b84a"/><path d="M584,516 C596,560 596,600 584,640" stroke-width="11" stroke="#2f7a5a"/></g>
</g></g>'''

def namaste(uid='nm', robe='saffron'):
    """insert: folded hands (Jesal the saint), rudraksha on the wrist; 600x800"""
    return f'''<g id="{uid}">{defs(uid)}
<path d="M120,800 C150,660 210,600 260,560 L340,560 C390,600 450,660 480,800 Z" fill="url(#{uid}-saffron)" stroke="{INK}" stroke-width="3"/>
<path d="M300,240 C270,250 246,300 240,380 C236,440 250,520 280,560 L300,560 Z" fill="url(#{uid}-skin)" stroke="{INK}" stroke-width="3"/>
<path d="M300,240 C330,250 354,300 360,380 C364,440 350,520 320,560 L300,560 Z" fill="url(#{uid}-skin)" stroke="{INK}" stroke-width="3"/>
<path d="M300,250 L300,560" stroke="{INK}" stroke-width="2.4"/>
<path d="M262,300 L288,296 M256,340 L288,336 M252,380 L288,378" stroke="{INK}" stroke-width="1.5" opacity=".6"/>
<path d="M338,300 L312,296 M344,340 L312,336 M348,380 L312,378" stroke="{INK}" stroke-width="1.5" opacity=".6"/>
<g fill="#5a2f1a" stroke="{INK}" stroke-width="1">''' + ''.join(f'<circle cx="{246 + i * 14}" cy="{520 + (abs(i - 4) ** 1.4) * 2}" r="7"/>' for i in range(9)) + '</g></g>'

def svg(inner, w=600, h=800, cls='', style=''):
    return f'<svg class="{cls}" viewBox="0 0 {w} {h}" width="{w}" height="{h}" style="{style}" xmlns="http://www.w3.org/2000/svg">{inner}</svg>'

if __name__ == '__main__':
    import sys
    sheet = ''.join(f'<div style="display:inline-block;margin:8px;background:#2a1d3a">{svg(x)}</div>' for x in
                    [jesal('a'), jesal('b', mood='calm'), jesal('c', 'sadhu', 'fierce'), jesal('d', 'sadhu', 'calm'), toral('e'), toral('f', eyes='lowered'), ektaro_hand('g'), namaste('h')])
    open(sys.argv[1] if len(sys.argv) > 1 else 'model_sheet.html', 'w').write(f'<html><body style="margin:0;background:#111">{sheet}</body></html>')
