"""Jesal–Toral v2 (25 Dec): Canva paintings + parallax cut-out layers + motion graphics. Writes comp.html.
Every scene change happens at a line start. Parallax rule: the cut-out (fg) always scales a little more than the
painting (bg) from the same anchor, so it covers its own ghost."""
import pathlib
HERE = pathlib.Path(__file__).parent
V = 'img/v2/'

def scene(id_, img, fg=True, flip=False):
    f = ' style="transform:scaleX(-1)"' if flip else ''
    s = f'<div class="sc" id="{id_}"><div class="lay"{f}><img class="bg" src="{V}{img}.png">'
    if fg: s += f'<img class="fg" src="{V}fg_{img}.png">'
    return s + '</div><div class="grade"></div></div>'

STYLE = '''
#world{position:absolute;left:0;top:0;width:1080px;height:1920px;overflow:hidden;background:#0d0814}
.sc{position:absolute;inset:0;opacity:0;overflow:hidden}
.lay{position:absolute;inset:0}
.bg,.fg{position:absolute;left:0;top:0;width:1080px;height:1920px;transform-origin:50% 100%}
.grade{position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,6,18,.55) 0%,rgba(10,6,18,0) 28%,rgba(10,6,18,0) 62%,rgba(10,6,18,.6) 100%)}
.flash{position:absolute;inset:0;background:#fff3d6;opacity:0;mix-blend-mode:screen}
.tint{position:absolute;inset:0;opacity:0}
.hl{position:absolute;left:80px;font:760 104px/1.08 'Anek Gujarati';font-stretch:86%;color:#FFF4E0;opacity:0;white-space:nowrap;text-shadow:0 6px 28px rgba(0,0,0,.85)}
.hl em{font-style:normal;color:#FFC857}
#h10 em{color:#a3200f}
.hl .ln{display:block;line-height:1.2}
.en{position:absolute;left:86px;font:700 26px/1.3 'Inter';letter-spacing:5px;color:#F3E6CC;opacity:0;white-space:nowrap;text-shadow:0 3px 12px rgba(0,0,0,.95)}
.chip{position:absolute;padding:10px 28px 4px;border-radius:40px;background:#8f1f1c;color:#fff;font:700 48px/1.25 'Anek Gujarati';opacity:0;white-space:nowrap;box-shadow:0 16px 34px rgba(0,0,0,.5);border:3px solid #FFC857}
.stampx{position:absolute;opacity:0;padding:14px 34px 6px;border:7px solid #E8343A;border-radius:16px;color:#fff;background:rgba(120,14,18,.88);font:760 80px/1.1 'Anek Gujarati';font-stretch:90%;white-space:nowrap}
.card{position:absolute;opacity:0;padding:30px 44px 24px;background:#F4E6C8;border-radius:10px;box-shadow:0 26px 50px rgba(0,0,0,.55);white-space:nowrap;background-image:repeating-linear-gradient(180deg,transparent 0 58px,rgba(140,80,30,.18) 58px 60px)}
.card b{display:block;font:760 62px/1.2 'Anek Gujarati';color:#5a1012}
.card small{display:block;font:700 24px/1.6 'Inter';letter-spacing:4px;color:#8a5a28}
.tagill{position:absolute;left:80px;top:1340px;opacity:0;padding:6px 16px;border-radius:8px;background:rgba(15,10,25,.8);font:700 20px 'Inter';letter-spacing:3px;color:#FFC857;white-space:nowrap}
.place{position:absolute;opacity:0;display:flex;align-items:center;gap:14px;padding:10px 22px 6px 14px;border-radius:12px;background:rgba(15,10,25,.82);border:2px solid rgba(255,200,87,.6);font:700 40px/1.2 'Anek Gujarati';color:#fff;white-space:nowrap}
.place i{font:700 22px 'Inter';letter-spacing:3px;color:#FFC857;font-style:normal}
.p{position:absolute;border-radius:50%;opacity:0;pointer-events:none}
.ember{width:7px;height:7px;background:#ffb347;box-shadow:0 0 14px 3px #ff7a1a}
.dust{width:26px;height:26px;background:radial-gradient(closest-side,rgba(230,190,140,.55),transparent)}
.spark{width:10px;height:10px;background:#fff6d0;box-shadow:0 0 18px 6px rgba(255,230,160,.9)}
.note{position:absolute;opacity:0;filter:drop-shadow(0 0 12px rgba(255,190,60,.9))}
.glow{position:absolute;border-radius:50%;opacity:0;mix-blend-mode:screen;background:radial-gradient(closest-side,rgba(255,200,110,.95),rgba(255,140,40,.35) 50%,transparent)}
.aura{position:absolute;border-radius:50%;opacity:0;mix-blend-mode:screen;background:radial-gradient(closest-side,rgba(255,236,170,.9),rgba(255,200,90,.35) 55%,transparent)}
.ring{position:absolute;border-radius:50%;border:4px solid rgba(255,214,120,.85);opacity:0;box-shadow:0 0 24px rgba(255,190,80,.7)}
.rays{position:absolute;left:-460px;top:-60px;width:2000px;height:2000px;opacity:0;mix-blend-mode:screen;
 background:repeating-conic-gradient(from 0deg at 50% 50%,rgba(255,236,180,.22) 0deg 5deg,transparent 5deg 15deg);-webkit-mask:radial-gradient(closest-side,#000 10%,transparent 70%);mask:radial-gradient(closest-side,#000 10%,transparent 70%)}
.opt{position:absolute;left:80px;opacity:0;display:flex;align-items:center;gap:22px;padding:14px 34px 10px 16px;border-radius:60px;background:rgba(255,244,224,.95);box-shadow:0 18px 36px rgba(0,0,0,.45);white-space:nowrap}
.opt b{display:inline-flex;align-items:center;justify-content:center;width:74px;height:74px;border-radius:50%;background:#8f1f1c;color:#fff;font:760 46px 'Anek Gujarati'}
.opt span{font:760 58px/1.1 'Anek Gujarati';color:#3a1010}
.kick{background:rgba(40,12,20,.9);padding:6px 16px 6px 6px;border-radius:12px}
'''

def particles(cls, n, x0, x1, y0, y1, pre):
    import random
    r = random.Random(hash(pre) & 0xffff)
    return ''.join(f'<div class="p {cls} {pre}" style="left:{r.randint(x0, x1)}px;top:{r.randint(y0, y1)}px"></div>' for _ in range(n))

def world():
    w = ['<div id="world">',
         scene('A', 'closeup', fg=False), scene('B', 'toral'), scene('C', 'ride'), scene('D', 'toral'), scene('E', 'force'),
         scene('F', 'disguise'), scene('G', 'confess'), scene('H', 'force', flip=True), scene('I', 'saint'), scene('J', 'shrine', fg=False),
         '<div class="tint" id="tRed" style="background:radial-gradient(ellipse at 50% 55%,rgba(120,10,10,.1),rgba(70,0,0,.6))"></div>',
         '<div class="tint" id="tDark" style="background:rgba(8,4,14,.62)"></div>',
         '<div class="rays" id="rays"></div>']
    # glows sit on light sources of each painting
    w += ['<div class="glow" id="gA1" style="left:-140px;top:900px;width:520px;height:900px"></div>',
          '<div class="glow" id="gC1" style="left:-40px;top:-80px;width:420px;height:420px"></div>',
          '<div class="glow" id="gD1" style="left:250px;top:1500px;width:300px;height:300px"></div>',
          '<div class="glow" id="gD2" style="left:900px;top:1700px;width:240px;height:240px"></div>',
          '<div class="glow" id="gF1" style="left:840px;top:820px;width:260px;height:260px"></div>',
          '<div class="glow" id="gG1" style="left:600px;top:1250px;width:620px;height:700px"></div>',
          '<div class="aura" id="auE" style="left:330px;top:620px;width:760px;height:1100px"></div>',
          '<div class="aura" id="auH" style="left:-10px;top:620px;width:760px;height:1100px"></div>',
          '<div class="aura" id="auI" style="left:140px;top:220px;width:800px;height:800px"></div>',
          '<div class="glow" id="gJ1" style="left:-60px;top:1060px;width:400px;height:400px"></div>',
          '<div class="glow" id="gJ2" style="left:760px;top:1060px;width:400px;height:400px"></div>']
    w += [f'<div class="ring" id="rg{i}" style="left:{340 - i * 0}px;top:{1040}px;width:380px;height:380px"></div>' for i in range(3)]
    w += [particles('ember', 18, 40, 1040, 1300, 1900, 'emA'), particles('dust', 22, 80, 1000, 1500, 1880, 'duC'),
          particles('ember', 16, 500, 1060, 1300, 1900, 'emG'), particles('spark', 16, 120, 960, 300, 1300, 'spI')]
    notes = '♪♫♪♬♪♫'
    w += [f'<div class="note nt" style="left:{560 + (k % 3) * 140}px;top:{900 + (k // 3) * 170}px"><svg width="70" height="90" viewBox="0 0 70 90"><path d="M24 70a14 11 0 1 1-2-12V8l40-8v58a14 11 0 1 1-4-10V16L28 22v48z" fill="#FFD76A"/></svg></div>' for k in range(6)]
    w += ['<div class="flash" id="fl"></div>']
    # words
    w += ['<div class="hl" id="h1" style="top:380px"><span class="ln">જેને <em>કોઈ રાજા</em></span><span class="ln">રોકી ન શક્યો…</span></div>',
          '<div class="en" id="e1" style="top:640px">THE OUTLAW NO KING COULD STOP</div>',
          '<div class="hl" id="h2" style="top:380px"><span class="ln">…એને રોક્યો</span><span class="ln"><em>એક ભજને!</em></span></div>',
          '<div class="en" id="e2" style="top:640px">STOPPED BY ONE WOMAN\'S BHAJAN</div>',
          '<div class="place" id="pl3" style="left:80px;top:390px"><i>KUTCH · 14TH C.</i>કચ્છ · ચૌદમી સદી</div>',
          '<svg class="hw" id="nm3" width="900" height="170" style="left:80px;top:1150px"><text x="0" y="135" font-size="132">જેસલ જાડેજા</text></svg>',
          '<div class="chip" id="c4" style="left:80px;top:400px">તોરલ · કાઠી ભક્ત</div>',
          '<div class="en" id="e4" style="top:500px">TORAL · A DEVOTEE AND BHAJAN SINGER</div>',
          '<div class="stampx" id="x5" style="left:100px;top:400px">ફાવ્યો નહીં!</div>',
          '<div class="chip" id="c6" style="left:80px;top:400px">સાધુનો વેશ 🎭</div>',
          '<div class="stampx" id="x6" style="left:100px;top:520px">પકડાઈ ગયો!</div>',
          '<div class="hl" id="h7" style="top:380px;font-size:92px"><span class="ln">પહેલી વાર</span><span class="ln"><em>પાપ કબૂલ્યાં</em></span></div>',
          '<div class="card" id="k8" style="left:90px;top:400px"><small>THE CONDITION · શરત</small><b>તોરલ જોઈએ? તો,</b><b>સાચો સાધુ બન.</b></div>',
          '<div class="stampx" id="x9" style="left:100px;top:420px;border-color:#FFC857;background:rgba(60,30,10,.88)">તોરલ ડગી નહીં</div>',
          '<div class="hl" id="h10" style="top:330px;font-size:96px;color:#5a1012;text-shadow:0 2px 18px rgba(255,240,210,.9)"><span class="ln">બહારવટિયો → <em>સંત</em></span></div>',
          '<svg class="hw" id="bh" width="980" height="140" style="left:60px;top:470px"><text x="0" y="105" font-size="84">પાપ તારું પરકાશ, જાડેજા</text></svg>',
          '<div class="en" id="e10" style="top:600px;color:#5a1012;text-shadow:none">"REVEAL YOUR SINS, JADEJA" · STILL SUNG</div>',
          '<div class="place" id="pl11" style="left:80px;top:390px"><i>ANJAR · TODAY</i>અંજાર · આજે</div>',
          '<div id="arL" style="position:absolute;left:250px;top:1000px;width:200px;height:90px;opacity:0"></div>',
          '<div id="arR" style="position:absolute;left:630px;top:1000px;width:200px;height:90px;opacity:0;transform:scaleX(-1)"></div>',
          '<div class="hl" id="h11" style="top:480px;font-size:84px"><span class="ln">દર વર્ષે <em>થોડી નજીક?</em></span></div>',
          '<div class="hl" id="h12" style="top:360px;font-size:92px"><span class="ln">જેસલને <em>શેણે</em> બદલ્યો?</span></div>',
          '<div class="opt" id="o1" style="top:560px"><b>૧</b><span>ભક્તિ 🙏</span></div>',
          '<div class="opt" id="o2" style="top:690px"><b>૨</b><span>પ્રેમ ❤️</span></div>',
          '<div class="opt" id="o3" style="top:820px"><b>૩</b><span>પસ્તાવો 😔</span></div>',
          '<div class="tagill" id="ill">ચિત્રાંકન · ILLUSTRATED · લોકકથા</div>',
          '</div>']
    return '\n'.join(w)

BUILD = r'''
const D = id => L[id].e - L[id].s, s = id => L[id].s, at = (id, f) => L[id].s + f * D(id);
const show = (sel, t, d = .45) => tl.fromTo(sel, {opacity: 0}, {opacity: 1, duration: d}, t);
const out = (sel, t, d = .35) => tl.to(sel, {opacity: 0, duration: d}, t);
// parallax: painting z0->z1, cut-out a bit more (covers its ghost), optional drift x
const para = (id, t, dur, z0 = 1, z1 = 1.06, fz = .05, dx = 0) => {
  tl.fromTo('#' + id + ' .bg', {scale: z0, x: 0}, {scale: z1, x: dx * .5, duration: dur, ease: 'none'}, t);
  if (document.querySelector('#' + id + ' .fg')) tl.fromTo('#' + id + ' .fg', {scale: z0 + .005, x: 0}, {scale: z1 + fz, x: dx, duration: dur, ease: 'none'}, t); };
// scene change: new scene dissolves in over the old with a soft light bloom, at the line start
let cur = null; const go = (id, t, d = .5) => { show('#' + id, t, d); if (cur) out('#' + cur, t + d, .01); tl.fromTo('#fl', {opacity: .0}, {opacity: .18, duration: d * .5, yoyo: true, repeat: 1}, t); cur = id; };
const flick = (sel, t, dur, lo = .45, hi = .9) => { for (let k = 0; k < dur / .16; k++) tl.to(sel, {opacity: lo + ((k * 37) % 10) / 10 * (hi - lo), duration: .16, ease: 'none'}, t + k * .16); };
const rise = (sel, t, dy = -520, dur = 2.4, rep = 2) => document.querySelectorAll(sel).forEach((e, i) => tl.fromTo(e, {opacity: 0, y: 0, x: 0}, {opacity: .95, y: dy - (i % 5) * 60, x: ((i * 37) % 90) - 45, duration: dur, ease: 'none', repeat: rep, immediateRender: false}, t + (i % 8) * .22));

kicker(.2); show('#ill', .3, .3);
// s1 · the outlaw's eyes, embers, slow push
tl.set('#A', {opacity: 1}, 0); cur = 'A'; para('A', 0, D('s1') + .6, 1.02, 1.12, 0);
show('#gA1', 0, .2); flick('#gA1', .2, D('s1')); rise('.emA', 0, -700, 2.2, 1);
words('#h1', .15, .16); show('#e1', .9, .4); sfx('whoosh', 0); sfx('impact', at('s1', .55));
// s2 · cut to Toral singing: light rings ripple out of the ektaro
out(['#h1', '#e1', '#gA1', '.emA'], s('s2'), .2); go('B', s('s2'), .35); para('B', s('s2'), D('s2') + .6, 1.08, 1.12, .03, -10);
slam('#h2', s('s2') + .15); show('#e2', s('s2') + .6, .4); sfx('bell', s('s2') + .2);
[0, 1, 2].forEach(i => tl.fromTo('#rg' + i, {opacity: .9, scale: .3}, {opacity: 0, scale: 2.6, duration: 1.6, ease: 'power1.out', immediateRender: false}, s('s2') + .2 + i * .45));
// s3 · night ride: horse surges forward, dust, torch flicker, place + name
out(['#h2', '#e2'], s('s3'), .25); go('C', s('s3'));
tl.fromTo('#C .bg', {scale: 1.0}, {scale: 1.05, duration: D('s3') + .6, ease: 'none'}, s('s3'));
tl.fromTo('#C .fg', {scale: .9, y: 60}, {scale: 1.1, y: 0, duration: D('s3') + .6, ease: 'power1.out'}, s('s3'));
tl.to('#C .fg', {y: '-=10', duration: .22, yoyo: true, repeat: Math.floor(D('s3') / .22), ease: 'sine.inOut'}, s('s3') + .3);
show('#gC1', s('s3') + .2, .3); flick('#gC1', s('s3') + .5, D('s3')); rise('.duC', s('s3') + .3, -260, 1.6, 2);
sfx('rise', s('s3')); show('#pl3', s('s3') + .2, .4); handwrite('#nm3', at('s3', .25), 1.0, '#FFC857'); tl.set('#nm3', {opacity: 0}, 0); tl.set('#nm3', {opacity: 1}, at('s3', .25));
// s4 · Toral at dusk: notes float up, lamps breathe
out(['#pl3', '#nm3', '#gC1', '.duC'], s('s4'), .3); go('D', s('s4')); para('D', s('s4'), D('s4') + .6, 1.0, 1.05, .05, 8);
show(['#gD1', '#gD2'], s('s4') + .3, .4); flick('#gD1', s('s4') + .7, D('s4'), .5, .95); flick('#gD2', s('s4') + .8, D('s4'), .5, .95);
pop('#c4', at('s4', .1)); show('#e4', at('s4', .2), .4);
document.querySelectorAll('.nt').forEach((e, i) => tl.fromTo(e, {opacity: 0, y: 40, rotation: -10}, {opacity: 1, y: -220, rotation: 10, duration: 2.4, ease: 'sine.out', immediateRender: false}, at('s4', .25) + i * .3)); tl.set('.nt', {opacity: 0}, s('s5') + .4);
// s5 · force: he lunges, she glows; it fails
out(['#c4', '#e4', '#gD1', '#gD2', '.nt'], s('s5'), .3); go('E', s('s5'), .4); show('#tRed', s('s5'), .4);
tl.fromTo('#E .bg', {scale: 1.0}, {scale: 1.05, duration: D('s5') + .5, ease: 'none'}, s('s5'));
tl.fromTo('#E .fg', {scale: 1.0, x: -30}, {scale: 1.08, x: 0, duration: D('s5') * .6, ease: 'power2.out'}, s('s5'));
show('#auE', at('s5', .45), .5); tl.to('#auE', {scale: 1.12, duration: .8, yoyo: true, repeat: 2, ease: 'sine.inOut'}, at('s5', .6));
out('#tRed', at('s5', .6), .5); hush(at('s5', .62), .25); stamp('#x5', at('s5', .66), -5); sfx('bell', at('s5', .66));
// s6 · the disguise: a lamp-lit reveal, then caught
out(['#x5', '#auE'], s('s6'), .3); go('F', s('s6')); para('F', s('s6'), D('s6') + .6, 1.0, 1.05, .05, -12);
show('#gF1', s('s6') + .2, .3); flick('#gF1', s('s6') + .5, D('s6'));
pop('#c6', at('s6', .12)); out('#c6', at('s6', .5)); tl.fromTo('#fl', {opacity: 0}, {opacity: .55, duration: .08, yoyo: true, repeat: 1}, at('s6', .52)); stamp('#x6', at('s6', .54), -4); sfx('impact', at('s6', .54));
// s7 · confession by the fire
out(['#x6', '#gF1'], s('s7'), .3); go('G', s('s7'), .6); para('G', s('s7'), D('s7') + D('s8') + .8, 1.0, 1.07, .04, 0);
show('#gG1', s('s7') + .3, .4); flick('#gG1', s('s7') + .7, D('s7') + D('s8'), .5, .9); rise('.emG', s('s7') + .2, -620, 2.6, 2);
words('#h7', at('s7', .3), .16); sfx('rise', at('s7', .3));
// s8 · the condition, on a paper card
out('#h7', s('s8'), .3); tl.fromTo('#k8', {opacity: 0, y: 60, rotation: -3}, {opacity: 1, y: 0, rotation: -1, duration: .5, ease: E}, s('s8') + .15); sfx('paper', s('s8') + .17);
// s9 · force again (mirrored, red), her calm aura holds
out(['#k8', '#gG1', '.emG'], s('s9'), .3); go('H', s('s9'), .4); show('#tRed', s('s9'), .3);
tl.fromTo('#H .bg', {scale: 1.04}, {scale: 1.0, duration: D('s9') + .4, ease: 'none'}, s('s9'));
tl.fromTo('#H .fg', {scale: 1.1, x: 20}, {scale: 1.04, x: 0, duration: D('s9') * .6, ease: 'power2.out'}, s('s9'));
show('#auH', at('s9', .5), .5); tl.to('#auH', {scale: 1.12, duration: .8, yoyo: true, repeat: 1, ease: 'sine.inOut'}, at('s9', .6));
out('#tRed', at('s9', .55), .5); stamp('#x9', at('s9', .62), -3); sfx('bell', at('s9', .64));
// s10 · dawn: the saint, turning rays, sparkles, the bhajan line written
out(['#x9', '#auH'], s('s10'), .3); go('I', s('s10'), .8); para('I', s('s10'), D('s10') + .8, 1.0, 1.05, .03, 0);
show('#rays', s('s10') + .4, 1.0); tl.fromTo('#rays', {rotation: 0}, {rotation: 14, duration: D('s10') + 1, ease: 'none'}, s('s10'));
show('#auI', s('s10') + .3, .8); tl.to('#auI', {scale: 1.1, duration: 1.4, yoyo: true, repeat: 2, ease: 'sine.inOut'}, s('s10') + 1.1); rise('.spI', s('s10') + .4, -300, 3, 1);
words('#h10', s('s10') + .2, .16); sfx('rise', s('s10') + .2);
handwrite('#bh', at('s10', .5), 1.5, '#7a1418'); tl.set('#bh', {opacity: 0}, 0); tl.set('#bh', {opacity: 1}, at('s10', .5)); show('#e10', at('s10', .7), .4);
// s11 · back to Anjar: the two tombs, arrows closing
out(['#h10', '#bh', '#e10', '#rays', '#auI', '.spI'], s('s11'), .4); go('J', s('s11'), .7); para('J', s('s11'), D('s11') + D('s12') + 1.5, 1.0, 1.12, 0, 0);
show(['#gJ1', '#gJ2'], s('s11') + .3, .5); flick('#gJ1', s('s11') + .8, D('s11') + D('s12'), .4, .8); flick('#gJ2', s('s11') + .9, D('s11') + D('s12'), .4, .8);
show('#pl11', s('s11') + .2, .4);
sketch('#arL', 'arrow', at('s11', .5), {dur: .4, col: '#FFC857', w: 9, sfx: false}); sketch('#arR', 'arrow', at('s11', .55), {dur: .4, col: '#FFC857', w: 9});
tl.to('#arL', {x: 40, duration: .9, yoyo: true, repeat: 2, ease: 'sine.inOut'}, at('s11', .65)); tl.to('#arR', {x: -40, duration: .9, yoyo: true, repeat: 2, ease: 'sine.inOut'}, at('s11', .65));
words('#h11', at('s11', .55), .16);
// s12 · the riddle: 1 · 2 · 3
out(['#pl11', '#h11', '#arL', '#arR'], s('s12'), .3); show('#tDark', s('s12'), .4);
words('#h12', s('s12') + .1, .16); pop('#o1', at('s12', .3)); pop('#o2', at('s12', .45)); pop('#o3', at('s12', .6)); sfx('pop', at('s12', .3)); sfx('pop', at('s12', .45)); sfx('pop', at('s12', .6));
out(['#h12', '#o1', '#o2', '#o3', '#ill'], L.s12.e + .1, .4);
'''

html = f"""<!-- OTLO ILLUSTRATED PILOT 1 v2 · Jesal–Toral (25 Dec 2026). Canva paintings (labelled illustration), parallax cut-outs, motion graphics.
 Story: hook 'the outlaw no king could stop… stopped by one woman's bhajan' -> Gazetteer 1880 legend -> Anjar tombs belief -> 1/2/3 comment riddle. -->
<!--STYLE-->{STYLE}<!--/STYLE-->
<!--WORLD-->{world()}<!--/WORLD-->
<!--HUD--><div class="kick"><span class="tag">લોકકથા</span>Kutch legend</div><!--/HUD-->
<!--BUILD-->{BUILD}<!--/BUILD-->
"""
open(HERE / 'comp.html', 'w').write(html); print('comp.html v2 written')
