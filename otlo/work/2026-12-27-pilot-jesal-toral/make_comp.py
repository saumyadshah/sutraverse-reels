"""Builds comp.html for the Illustrated pilot (Jesal–Toral): painted plates (img/plate_*.png) + code-drawn rigs
(otlo/toolkit/characters/jesal_toral.py) inlined as SVG, animated with the shell's GSAP helpers.
Scenes are full-frame layers on one world zone; every scene change happens at the next line's start (Studio 3.0 timing rule)."""
import sys, pathlib, os
HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE.parents[1] / 'toolkit' / 'characters'))
from jesal_toral import jesal, toral, svg
real = (HERE / 'img' / 'samadhi_real.jpg').exists()

def plate(id_, name, extra=''):
    return f'<div class="plate" id="{id_}"><img src="img/plate_{name}.png" class="pimg"{extra}></div>'
J_OUT = svg(jesal('jo', 'outlaw', 'fierce', rim='#ff8a2a'), cls='rig', style='')
J_SAD_F = svg(jesal('jf', 'sadhu', 'fierce', rim='#ffb15c'), cls='rig')
J_SAD_C = svg(jesal('jc', 'sadhu', 'calm', rim='#ffd27a'), cls='rig')
T_A = svg(toral('ta', rim='#ffb45c'), cls='rig')
T_B = svg(toral('tb', rim='#ffcf7a', eyes='lowered'), cls='rig')
SHADOW = svg(jesal('sh', 'outlaw', 'fierce'), cls='rig shadow')

STYLE = '''
#world{position:absolute;left:0;top:0;width:1080px;height:1920px}
.plate{position:absolute;left:0;top:0;width:1080px;height:1920px;overflow:hidden;opacity:0}
.pimg{position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover}
.tint{position:absolute;inset:0;opacity:0}
.char{position:absolute;opacity:0}
.char svg.rig{width:100%;height:auto;display:block;filter:drop-shadow(0 18px 30px rgba(0,0,0,.55))}
.shadow svg, svg.shadow{filter:brightness(0) blur(6px) !important;opacity:.85}
.glowL{position:absolute;border-radius:50%;opacity:0;background:radial-gradient(closest-side,rgba(255,170,60,.75),rgba(255,120,30,.25) 55%,transparent)}
.aura{position:absolute;border-radius:50%;opacity:0;background:radial-gradient(closest-side,rgba(255,230,160,.85),rgba(255,200,90,.35) 50%,transparent)}
.hl{position:absolute;font:760 104px/1.06 'Anek Gujarati';font-stretch:86%;color:var(--sand);opacity:0;white-space:nowrap;text-shadow:0 6px 26px rgba(0,0,0,.8)}
.hl em{font-style:normal;color:#FFC857}
.hl .ln{display:block;line-height:1.2}
.en{position:absolute;font:700 26px/1.3 'Inter';letter-spacing:5px;color:#F3E6CC;opacity:0;white-space:nowrap;text-shadow:0 3px 12px rgba(0,0,0,.9)}
.chip{position:absolute;padding:10px 28px 4px;border-radius:40px;background:#8f1f1c;color:#fff;font:700 50px/1.25 'Anek Gujarati';opacity:0;white-space:nowrap;box-shadow:0 16px 34px rgba(0,0,0,.5);border:3px solid #FFC857}
.stampx{position:absolute;opacity:0;padding:14px 34px 6px;border:7px solid #E8343A;border-radius:16px;color:#fff;background:rgba(120,14,18,.85);font:760 84px/1.1 'Anek Gujarati';font-stretch:90%;white-space:nowrap}
.card{position:absolute;opacity:0;padding:34px 44px 26px;background:#F4E6C8;border-radius:10px;box-shadow:0 26px 50px rgba(0,0,0,.5);background-image:repeating-linear-gradient(180deg,transparent 0 58px,rgba(140,80,30,.18) 58px 60px);white-space:nowrap}
.card b{display:block;font:760 64px/1.2 'Anek Gujarati';color:#5a1012}
.card small{display:block;font:700 24px/1.6 'Inter';letter-spacing:4px;color:#8a5a28}
.tagill{position:absolute;opacity:0;padding:6px 16px;border-radius:8px;background:rgba(15,10,25,.8);font:700 20px 'Inter';letter-spacing:3px;color:#FFC857;white-space:nowrap}
.photo{position:absolute;opacity:0;background:#fff;padding:14px 14px 56px;box-shadow:0 24px 50px rgba(0,0,0,.6)}
.photo img{display:block;width:100%;height:100%;object-fit:cover}
.photo b{position:absolute;left:0;right:0;bottom:12px;text-align:center;font:700 34px 'Anek Gujarati';color:#3a2414}
.ember{position:absolute;width:8px;height:8px;border-radius:50%;background:#ffb347;box-shadow:0 0 12px #ff8a2a;opacity:0}
.kick{background:rgba(40,12,20,.9);padding:6px 16px 6px 6px;border-radius:12px}
.bhajan{position:absolute;opacity:0}
'''

def world():
    w = ['<div id="world">']
    w += [plate('pS', 'samadhi'), plate('pK', 'kutch_night'), plate('pV', 'village_dusk'), plate('pA', 'ashram_night'), plate('pR', 'rann_dawn')]
    w += ['<div class="tint" id="tRed" style="background:radial-gradient(ellipse at 50% 60%,rgba(160,20,20,.15),rgba(60,0,0,.65))"></div>',
          '<div class="tint" id="tDark" style="background:rgba(5,3,10,.72)"></div>']
    # s1/s2/s9: two arrows closing in between the tombs
    w += ['<div id="arL" style="position:absolute;left:250px;top:1060px;width:200px;height:90px;opacity:0"></div>',
          '<div id="arR" style="position:absolute;left:630px;top:1060px;width:200px;height:90px;opacity:0;transform:scaleX(-1)"></div>',
          '<div id="arL2" style="position:absolute;left:250px;top:1060px;width:200px;height:90px;opacity:0"></div>',
          '<div id="arR2" style="position:absolute;left:630px;top:1060px;width:200px;height:90px;opacity:0;transform:scaleX(-1)"></div>',
          '<div class="hl" id="h1" style="left:80px;top:380px"><span class="ln">બે સમાધિ…</span><span class="ln"><em>દર વર્ષે નજીક?</em></span></div>',
          '<div class="en" id="e1" style="left:86px;top:620px">TWO TOMBS THAT MOVE CLOSER EVERY YEAR?</div>']
    w += [f'<svg class="hw" id="tt" width="900" height="200" style="left:90px;top:360px"><text x="0" y="160" font-size="170">જેસલ–તોરલ</text></svg>',
          '<div class="en" id="e2" style="left:96px;top:580px">A KUTCH LEGEND · 14TH CENTURY</div>']
    if real:
        w += ['<div class="photo" id="ph" style="left:560px;top:700px;width:420px;height:420px;transform:rotate(4deg)"><img src="img/samadhi_real.jpg"><b>અંજાર · સાચી સમાધિ</b></div>']
    # s3 outlaw
    w += ['<div class="glowL" id="gK" style="left:180px;top:760px;width:900px;height:900px"></div>',
          f'<div class="char" id="cJo" style="left:300px;top:640px;width:760px">{J_OUT}</div>',
          '<div class="chip" id="c3" style="left:80px;top:420px">બહારવટિયો · OUTLAW</div>']
    w += [f'<div class="ember" id="em{i}" style="left:{180 + i * 97 % 760}px;top:{1300 + (i * 53) % 200}px"></div>' for i in range(14)]
    # s4/s5 Toral + shadow
    w += [f'<div class="char" id="cTa" style="left:40px;top:640px;width:740px">{T_A}</div>',
          '<div id="nt1" style="position:absolute;left:690px;top:560px;width:180px;height:180px;opacity:0"></div>',
          '<div id="nt2" style="position:absolute;left:820px;top:780px;width:140px;height:140px;opacity:0"></div>',
          '<div id="nt3" style="position:absolute;left:740px;top:980px;width:120px;height:120px;opacity:0"></div>',
          '<div class="chip" id="c4a" style="left:80px;top:400px">ભક્તિ</div>', '<div class="chip" id="c4b" style="left:330px;top:400px">ભજન</div>',
          '<div class="chip" id="c4c" style="left:560px;top:400px">સુંદરતા</div>',
          f'<div class="char shadow" id="cSh" style="left:520px;top:520px;width:860px">{SHADOW}</div>',
          '<div class="stampx" id="x5" style="left:120px;top:420px">ફાવ્યો નહીં!</div>']
    # s6/s7 ashram
    w += ['<div class="glowL" id="gA" style="left:90px;top:900px;width:900px;height:900px"></div>',
          f'<div class="char" id="cJf" style="left:280px;top:640px;width:760px">{J_SAD_F}</div>',
          '<div class="chip" id="c6" style="left:80px;top:400px">સાધુનો વેશ</div>',
          '<div class="stampx" id="x6" style="left:120px;top:540px">પકડાઈ ગયો!</div>',
          '<div class="card" id="k6" style="left:90px;top:420px"><small>THE CONDITION · શરત</small><b>તોરલ જોઈએ? તો,</b><b>સાચો સાધુ બન.</b></div>',
          f'<div class="char" id="cTb" style="left:0px;top:700px;width:560px">{T_B}</div>',
          '<div class="aura" id="au7" style="left:-160px;top:560px;width:880px;height:880px"></div>',
          '<div class="stampx" id="x7" style="left:140px;top:420px">તોરલ ડગી નહીં</div>']
    # s8 dawn
    w += ['<div class="aura" id="au8" style="left:90px;top:560px;width:900px;height:900px"></div>',
          f'<div class="char" id="cJc" style="left:160px;top:640px;width:760px">{J_SAD_C}</div>',
          '<svg class="hw" id="bh" width="980" height="150" style="left:60px;top:400px"><text x="0" y="110" font-size="92">પાપ તારું પરકાશ, જાડેજા</text></svg>',
          '<div class="en" id="e8" style="left:66px;top:540px;color:#5a1012;text-shadow:none">"REVEAL YOUR SINS, JADEJA" · THE BHAJAN STILL SUNG</div>',
          '<div id="sp1" style="position:absolute;left:120px;top:700px;width:110px;height:110px;opacity:0"></div>',
          '<div id="sp2" style="position:absolute;left:860px;top:760px;width:90px;height:90px;opacity:0"></div>']
    # s9/s10
    w += ['<div class="hl" id="h9" style="left:80px;top:420px"><span class="ln">જે દિવસે</span><span class="ln"><em>બંને અડી જશે…</em></span></div>',
          '<div class="hl" id="h10" style="left:80px;top:520px;font-size:130px"><span class="ln"><em>દુનિયાનો અંત?</em></span></div>',
          '<div class="en" id="e10" style="left:86px;top:690px">SO GOES THE LEGEND · લોકવાયકા</div>',
          '<div class="chip" id="c10" style="left:80px;top:1240px;background:#0f5c5f">તમે આ સમાધિ જોઈ છે? કૉમેન્ટ કરો 👇</div>',
          '<div class="tagill" id="ill" style="left:80px;top:1340px">ચિત્રાંકન · ILLUSTRATED · લોકકથા</div>']
    w += ['</div>']
    return '\n'.join(w)

BUILD = r'''
const D = id => L[id].e - L[id].s, at = (id, f) => L[id].s + f * D(id), s = id => L[id].s;
const out = (sel, t, d = .3) => tl.to(sel, {opacity: 0, duration: d}, t);
const show = (sel, t, d = .4) => tl.fromTo(sel, {opacity: 0}, {opacity: 1, duration: d}, t);
const push = (sel, t, dur, z0 = 1.0, z1 = 1.08, x = 0, y = 0) => tl.fromTo(sel + ' .pimg', {scale: z0, x: 0, y: 0}, {scale: z1, x, y, duration: dur, ease: 'none'}, t);
const blink = (u, t) => { tl.to(`#${u}-lidL,#${u}-lidR`, {scaleY: 1, duration: .07, yoyo: true, repeat: 1, ease: 'none'}, t); };
const breathe = (sel, t, dur) => tl.to(sel, {y: '-=6', duration: 1.6, yoyo: true, repeat: Math.max(1, Math.floor(dur / 1.6)), ease: 'sine.inOut'}, t);
const flicker = (sel, t, dur, lo = .55, hi = .95) => { for (let k = 0; k < dur / .18; k++) tl.to(sel, {opacity: lo + ((k * 37) % 10) / 10 * (hi - lo), duration: .18, ease: 'none'}, t + k * .18); };

cut(0, 540, 960, 1.0); kicker(.2); show('#ill', .3, .3);
// s1 · frame 0: the shrine already lit, camera pushing in; arrows draw toward each other; the question
tl.set('#pS', {opacity: 1}, 0); push('#pS', 0, D('s1') + D('s2') + 1.5, 1.04, 1.16, 0, -40);
sketch('#arL', 'arrow', .35, {dur: .5, col: '#FFC857', w: 9, sfx: false}); sketch('#arR', 'arrow', .5, {dur: .5, col: '#FFC857', w: 9});
tl.to('#arL', {x: 30, duration: .8, yoyo: true, repeat: 3, ease: 'sine.inOut'}, 1.0); tl.to('#arR', {x: -30, duration: .8, yoyo: true, repeat: 3, ease: 'sine.inOut'}, 1.0);
words('#h1', .1, .14); show('#e1', .8, .4); sfx('bell', .1);
// s2 · title + the real shrine photo
out(['#h1', '#e1'], s('s2')); handwrite('#tt', s('s2') + .15, 1.1, '#FFC857'); tl.set('#tt', {opacity: 0}, 0); tl.set('#tt', {opacity: 1}, s('s2') + .15); show('#e2', s('s2') + .9, .4);
if (document.querySelector('#ph')) { tl.fromTo('#ph', {opacity: 0, y: -60, rotation: 12}, {opacity: 1, y: 0, rotation: 4, duration: .55, ease: E}, at('s2', .45)); sfx('paper', at('s2', .47)); }
// s3 · the outlaw, by torchlight
out(['#tt', '#e2', '#ph', '#arL', '#arR'], s('s3')); out('#pS', s('s3') + .1, .4);
tl.set('#pK', {opacity: 0}, 0); show('#pK', s('s3'), .5); push('#pK', s('s3'), D('s3') + 1, 1.0, 1.07, -30, 0);
show('#gK', s('s3') + .2, .4); flicker('#gK', s('s3') + .6, D('s3'));
tl.fromTo('#cJo', {opacity: 0, x: 160}, {opacity: 1, x: 0, duration: .7, ease: E}, s('s3') + .2); sfx('whoosh', s('s3') + .2); sfx('impact', s('s3') + .75);
tl.to('#jo-browL', {y: 6, duration: .25, yoyo: true, repeat: 1}, at('s3', .45)); tl.to('#jo-browR', {y: 6, duration: .25, yoyo: true, repeat: 1}, at('s3', .45));
blink('jo', at('s3', .7)); pop('#c3', at('s3', .3));
document.querySelectorAll('.ember').forEach((e, i) => tl.fromTo(e, {opacity: 0, y: 0}, {opacity: .9, y: -500 - (i % 5) * 80, x: ((i * 29) % 80) - 40, duration: 2.2, ease: 'none', repeat: 1}, s('s3') + (i % 7) * .25));
// s4 · Toral at the village shrine, her hymns drawn as notes
out(['#cJo', '#gK', '#c3', '.ember'], s('s4')); out('#pK', s('s4') + .1, .4);
show('#pV', s('s4'), .5); push('#pV', s('s4'), D('s4') + D('s5') + 1.2, 1.0, 1.08, 20, -20);
tl.fromTo('#cTa', {opacity: 0, x: -140}, {opacity: 1, x: 0, duration: .7, ease: E}, s('s4') + .2); breathe('#cTa', s('s4') + .9, D('s4') + D('s5'));
blink('ta', at('s4', .5)); blink('ta', at('s4', .9));
pop('#c4a', at('s4', .3)); pop('#c4b', at('s4', .45)); pop('#c4c', at('s4', .62));
sketch('#nt1', 'sparkle', at('s4', .4), {dur: .5, col: '#FFC857', w: 7, sfx: false}); sketch('#nt2', 'wave', at('s4', .5), {dur: .5, col: '#FFC857', w: 6, sfx: false}); sketch('#nt3', 'sparkle', at('s4', .62), {dur: .5, col: '#FFC857', w: 6, sfx: false});
tl.to('#nt1,#nt2,#nt3', {y: -30, duration: 1.4, yoyo: true, repeat: 2, ease: 'sine.inOut'}, at('s4', .7));
// s5 · his shadow creeps over the wall; he fails
out(['#c4a', '#c4b', '#c4c', '#nt1', '#nt2', '#nt3'], s('s5'));
show('#tRed', s('s5'), .5);
tl.fromTo('#cSh', {opacity: 0, x: 260, skewX: -12}, {opacity: .8, x: -120, skewX: -6, duration: D('s5') * .7, ease: 'power1.in'}, s('s5') + .1); sfx('whoosh', s('s5') + .2);
tl.to('#ta-browL,#ta-browR', {y: -4, duration: .3}, at('s5', .5));
hush(at('s5', .7), .3); stamp('#x5', at('s5', .74), -5); tl.to('#cSh', {opacity: 0, x: 200, duration: .4}, at('s5', .76));
// s6 · the disguise at the ashram fire; caught; the condition
out(['#cTa', '#cSh', '#x5', '#tRed'], s('s6')); out('#pV', s('s6') + .1, .4);
show('#pA', s('s6'), .5); push('#pA', s('s6'), D('s6') + D('s7') + 1.2, 1.0, 1.08, 0, -30);
show('#gA', s('s6') + .2, .4); flicker('#gA', s('s6') + .6, D('s6') + D('s7'));
tl.fromTo('#cJf', {opacity: 0, y: 120}, {opacity: 1, y: 0, duration: .7, ease: E}, s('s6') + .2); pop('#c6', at('s6', .15));
out('#c6', at('s6', .4)); stamp('#x6', at('s6', .42), -4); sfx('impact', at('s6', .42)); blink('jf', at('s6', .5));
out('#x6', at('s6', .62)); tl.fromTo('#k6', {opacity: 0, y: 60, rotation: -3}, {opacity: 1, y: 0, rotation: -1, duration: .5, ease: E}, at('s6', .64)); sfx('paper', at('s6', .66));
// s7 · force again; Toral, eyes lowered, does not waver
out('#k6', s('s7')); show('#tRed', s('s7'), .3);
tl.to('#cJf', {x: 120, duration: .5, ease: 'power2.out'}, s('s7') + .1); tl.to('#cJf', {x: 136, duration: .06, yoyo: true, repeat: 7, ease: 'none'}, s('s7') + .6);
tl.fromTo('#cTb', {opacity: 0, x: -100}, {opacity: 1, x: 0, duration: .6, ease: E}, at('s7', .3)); show('#au7', at('s7', .35), .6);
tl.to('#au7', {scale: 1.08, duration: 1, yoyo: true, repeat: 2, ease: 'sine.inOut'}, at('s7', .5));
out('#tRed', at('s7', .55), .6); stamp('#x7', at('s7', .68), -3); sfx('bell', at('s7', .7));
// s8 · dawn on the Rann: the outlaw becomes a saint; the bhajan line
out(['#cJf', '#cTb', '#au7', '#x7', '#gA'], s('s8')); out('#pA', s('s8') + .1, .5);
show('#pR', s('s8'), .6); push('#pR', s('s8'), D('s8') + 1, 1.0, 1.06, 0, -20);
show('#au8', s('s8') + .3, .8); tl.to('#au8', {scale: 1.1, duration: 1.4, yoyo: true, repeat: 3, ease: 'sine.inOut'}, s('s8') + 1.1);
tl.fromTo('#cJc', {opacity: 0, y: 60}, {opacity: 1, y: 0, duration: .9, ease: E}, s('s8') + .3); breathe('#cJc', s('s8') + 1.2, D('s8'));
tl.to('#jc-lidL,#jc-lidR', {scaleY: 1, duration: 1.2, ease: 'sine.inOut'}, at('s8', .35)); sfx('rise', at('s8', .35));
handwrite('#bh', at('s8', .55), 1.6, '#7a1418'); tl.set('#bh', {opacity: 0}, 0); tl.set('#bh', {opacity: 1}, at('s8', .55)); show('#e8', at('s8', .75), .4);
sketch('#sp1', 'sparkle', at('s8', .6), {dur: .4, col: '#FFE7A8', w: 6, sfx: false}); sketch('#sp2', 'sparkle', at('s8', .7), {dur: .4, col: '#FFE7A8', w: 6, sfx: false});
// s9 · back to the tombs; the arrows close
out(['#cJc', '#au8', '#bh', '#e8', '#sp1', '#sp2'], s('s9')); out('#pR', s('s9') + .1, .5);
tl.set('#pS', {opacity: 0}, s('s9') - .01); show('#pS', s('s9'), .6); push('#pS', s('s9'), D('s9') + D('s10') + 2, 1.16, 1.3, 0, -80);
sketch('#arL2', 'arrow', s('s9') + .3, {dur: .4, col: '#FFC857', w: 9, sfx: false}); sketch('#arR2', 'arrow', s('s9') + .4, {dur: .4, col: '#FFC857', w: 9});
tl.to('#arL2', {x: 70, duration: D('s9') * .8, ease: 'power1.in'}, s('s9') + .6); tl.to('#arR2', {x: -70, duration: D('s9') * .8, ease: 'power1.in'}, s('s9') + .6);
words('#h9', s('s9') + .3, .14); sfx('clock', s('s9') + .4);
// s10 · the payoff and the question
out(['#h9'], s('s10')); show('#tDark', s('s10'), .25); hush(s('s10'), .35); sfx('impact', s('s10') + .05);
slam('#h10', s('s10') + .05); show('#e10', s('s10') + .5, .4);
pop('#c10', at('s10', .45)); sfx('pop', at('s10', .45));
out(['#h10', '#e10', '#c10', '#arL2', '#arR2', '#ill'], L.s10.e + .1, .4);
'''

html = f"""<!-- OTLO ILLUSTRATED PILOT 1 · Jesal–Toral (25 Dec 2026). Painted plates (Gemini image, empty environments) + code-drawn rigs.
 Hook: two tombs that move closer every year (local belief) → the legend (Gazetteer of the Bombay Presidency 1880 version) → payoff: the day they touch.
 Every scene change starts at the next line's start. -->
<!--STYLE-->{STYLE}<!--/STYLE-->
<!--WORLD-->{world()}<!--/WORLD-->
<!--HUD--><div class="kick"><span class="tag">લોકકથા</span>Kutch legend · Anjar</div><!--/HUD-->
<!--BUILD-->{BUILD}<!--/BUILD-->
"""
open(HERE / 'comp.html', 'w').write(html); print('comp.html written', 'with real photo' if real else 'no real photo')
