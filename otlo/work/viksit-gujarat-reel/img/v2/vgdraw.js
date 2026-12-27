// Viksit Gujarat v2 · drawing kit: Gujarat map (from district GeoJSON), stepwell section, GIFT City skyline, ornaments, grain.
// Everything is drawn as SVG paths with pathLength=1 so any line can be animated by stroke-dashoffset 1 -> 0.
const NS = 'http://www.w3.org/2000/svg';
const el = (tag, a = {}, parent) => { const e = document.createElementNS(NS, tag); for (const k in a) e.setAttribute(k, a[k]); if (parent) parent.appendChild(e); return e; };
const VG = {};
VG.grain = (host, seed = 3) => { const s = el('svg', {class: 'grain', width: 1080, height: 1920}, host);
  const f = el('filter', {id: 'gr' + seed}, el('defs', {}, s));
  el('feTurbulence', {type: 'fractalNoise', baseFrequency: '0.9', numOctaves: 3, seed}, f);
  el('feColorMatrix', {values: '0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .55 0'}, f);
  el('rect', {width: 1080, height: 1920, filter: `url(#gr${seed})`}, s); return s; };
VG.frame = host => { host.insertAdjacentHTML('beforeend', '<div class="grid"></div><div class="border"></div>');
  const s = el('svg', {width: 1080, height: 1920, style: 'position:absolute;left:0;top:0'}, host);
  // corner ornaments: small jali-like lozenges
  [[44, 44, 1, 1], [1036, 44, -1, 1], [44, 1876, 1, -1], [1036, 1876, -1, -1]].forEach(([x, y, sx, sy]) => {
    const g = el('g', {transform: `translate(${x} ${y}) scale(${sx} ${sy})`, fill: 'none', stroke: '#D4A24C', 'stroke-width': 1.5}, s);
    el('path', {d: 'M0 30 L30 0 M0 52 L52 0 M14 14 L22 22', opacity: .8}, g); el('rect', {x: 8, y: 8, width: 12, height: 12, transform: 'rotate(45 14 14)', fill: '#D4A24C', stroke: 'none'}, g); });
  VG.grain(host); };

// ---------- Gujarat map
VG.geo = () => window.OTLO_GEO;
VG.proj = (box, bounds) => { // equirectangular with cos(lat) correction, fitted into box {x,y,w,h}
  const [x0, y0, x1, y1] = bounds, k = Math.cos((y0 + y1) / 2 * Math.PI / 180);
  const sx = box.w / ((x1 - x0) * k), sy = box.h / (y1 - y0), s = Math.min(sx, sy);
  const ox = box.x + (box.w - (x1 - x0) * k * s) / 2, oy = box.y + (box.h - (y1 - y0) * s) / 2;
  return ([lon, lat]) => [ox + (lon - x0) * k * s, oy + (y1 - lat) * s]; };
VG.pathOf = (geom, P) => { const polys = geom.type === 'Polygon' ? [geom.coordinates] : geom.coordinates; let d = '';
  for (const poly of polys) for (const ring of poly) { if (ring.length < 6) continue; ring.forEach((c, i) => { const [x, y] = P(c); d += (i ? 'L' : 'M') + x.toFixed(1) + ' ' + y.toFixed(1); }); d += 'Z'; }
  return d; };
VG.map = (svg, box, opt = {}) => { const G = VG.geo(), B = opt.bounds || [68.0, 20.0, 74.6, 24.8], P = VG.proj(box, B);
  const g = el('g', {class: 'map'}, svg);
  const nb = el('g', {class: 'nb', fill: 'rgba(243,234,219,.035)', stroke: 'rgba(212,162,76,.22)', 'stroke-width': 1.2}, g);
  const ds = el('g', {class: 'districts', fill: 'rgba(212,162,76,.06)', stroke: 'rgba(212,162,76,.42)', 'stroke-width': 1}, g);
  const st = el('g', {class: 'state', fill: 'none', stroke: '#D4A24C', 'stroke-width': 3, 'stroke-linejoin': 'round'}, g);
  const out = {g, P, districts: {}};
  for (const f of G.features) { const k = f.properties.kind, n = f.properties.name, d = VG.pathOf(f.geometry, P);
    if (k === 'state' && n === 'Gujarat') out.state = el('path', {d, pathLength: 1}, st);
    else if (k === 'state') el('path', {d}, nb);
    else out.districts[n] = el('path', {d}, ds); }
  return out; };
VG.pin = (svg, xy, label, sub, side = 'r', opt = {}) => { const [x, y] = xy, g = el('g', {class: 'pin'}, svg);
  el('circle', {cx: x, cy: y, r: 26, fill: 'none', stroke: '#E9C987', 'stroke-width': 1.5, opacity: .6, class: 'ring'}, g);
  el('circle', {cx: x, cy: y, r: 9, fill: opt.color || '#C2573A', stroke: '#F3EADB', 'stroke-width': 3}, g);
  const dx = side === 'r' ? 1 : -1, lx = x + dx * (opt.reach || 90), ly = y - (opt.rise || 110);
  el('path', {d: `M${x + dx * 14} ${y - 14} L${lx} ${ly} H${lx + dx * 40}`, fill: 'none', stroke: '#E9C987', 'stroke-width': 1.5, pathLength: 1, class: 'leader'}, g);
  const t = el('text', {x: lx + dx * 52, y: ly + 4, 'text-anchor': side === 'r' ? 'start' : 'end', fill: '#F3EADB', 'font-family': 'NSG', 'font-weight': 700, 'font-size': opt.size || 52, 'paint-order': 'stroke', stroke: '#0D1626', 'stroke-width': 10, 'stroke-linejoin': 'round'}, g); t.textContent = label;
  if (sub) { const u = el('text', {x: lx + dx * 54, y: ly + 50, 'text-anchor': side === 'r' ? 'start' : 'end', fill: '#D4A24C', 'font-family': 'IN', 'font-weight': 600, 'font-size': 19, 'letter-spacing': 4, 'paint-order': 'stroke', stroke: '#0D1626', 'stroke-width': 8}, g); u.textContent = sub.toUpperCase(); }
  return g; };
VG.arc = (svg, a, b, bend = .35, opt = {}) => { const mx = (a[0] + b[0]) / 2, my = (a[1] + b[1]) / 2, dx = b[0] - a[0], dy = b[1] - a[1];
  const cx = mx - dy * bend, cy = my + dx * bend;
  return el('path', {d: `M${a[0]} ${a[1]} Q${cx} ${cy} ${b[0]} ${b[1]}`, fill: 'none', stroke: opt.color || '#E9C987', 'stroke-width': opt.w || 3, 'stroke-dasharray': opt.dash || 'none', 'stroke-linecap': 'round', pathLength: 1, class: 'arc'}, svg); };

// ---------- Stepwell longitudinal section (after the layout of Rani ki Vav: 7 terraces, pavilions rising to ground, the well)
VG.stepwell = (svg, o = {x: 90, y: 760, w: 900, h: 640}) => {
  const g = el('g', {class: 'sw'}, svg), L = 7, gold = '#D4A24C', ivory = '#F3EADB';
  const W = o.w * 0.78, wellW = o.w * 0.16, stepW = W / (L + 0.4), lvH = o.h / (L + 0.6);
  const X = i => o.x + i * stepW, Y = k => o.y + k * lvH;
  // earth hatching (clip below the cut)
  const id = 'hatch' + Math.round(o.x + o.y);
  const pat = el('pattern', {id, width: 14, height: 14, patternUnits: 'userSpaceOnUse', patternTransform: 'rotate(45)'}, el('defs', {}, svg));
  el('line', {x1: 0, y1: 0, x2: 0, y2: 14, stroke: 'rgba(212,162,76,.22)', 'stroke-width': 1.4}, pat);
  // the cut profile: ground, then terrace k at depth k (landing half, stair half)
  let d = `M${o.x - 60} ${Y(0)} L${X(0)} ${Y(0)}`;
  for (let k = 0; k < L; k++) { d += ` L${X(k) + stepW * .45} ${Y(k)}`; const n = 6; for (let i = 1; i <= n; i++) { d += ` L${X(k) + stepW * (.45 + .55 * (i - 1) / n)} ${Y(k) + lvH * i / n} L${X(k) + stepW * (.45 + .55 * i / n)} ${Y(k) + lvH * i / n}`; } }
  const wx = X(L) + stepW * .4; d += ` L${wx} ${Y(L)}`;
  const earth = el('path', {d: d + ` L${wx} ${Y(L) + 60} L${o.x - 60} ${Y(L) + 60} Z`, fill: `url(#${id})`, stroke: 'none', class: 'earth'}, g);
  el('path', {d, fill: 'none', stroke: gold, 'stroke-width': 2.6, 'stroke-linejoin': 'round', pathLength: 1, class: 'sw-cut'}, g);
  // the far side wall seen in elevation: rows of small arched niches with a figure in each, faint, behind everything
  const nw = el('g', {class: 'niches', stroke: 'rgba(233,201,135,.28)', 'stroke-width': 1, fill: 'none'}, g);
  for (let r = 0; r < L; r++) for (let x = o.x + 16; x < wx - 20; x += 26) { const top = Y(r) + lvH * .22, bot = Y(r) + lvH * .86; if (bot > Y(Math.min(L, Math.max(0, Math.floor((x - o.x) / stepW + .3))))) continue;
    el('path', {d: `M${x} ${bot} V${top + 8} Q${x + 9} ${top - 4} ${x + 18} ${top + 8} V${bot}`}, nw); el('circle', {cx: x + 9, cy: top + 16, r: 2.6, fill: 'rgba(233,201,135,.3)', stroke: 'none'}, nw); el('path', {d: `M${x + 9} ${top + 20} V${bot - 6}`, 'stroke-width': 2.2, stroke: 'rgba(233,201,135,.22)'}, nw); }
  // pavilions: on landing k, k storeys of columns + beams up to ground level
  const pav = el('g', {class: 'pav', stroke: ivory, 'stroke-width': 1.6, fill: 'none'}, g);
  for (let k = 1; k <= L; k++) { const cx = X(k) + stepW * .22, pw = stepW * .34, gk = el('g', {class: 'p' + k}, pav);
    for (let s = 0; s < k; s++) { const y0 = Y(k) - s * lvH, y1 = y0 - lvH;
      [cx - pw / 2, cx, cx + pw / 2].forEach(x => { el('path', {d: `M${x} ${y0} V${y1 + lvH * .18}`, 'stroke-width': 2.2, pathLength: 1}, gk); el('path', {d: `M${x - 6} ${y0} H${x + 6} M${x - 5} ${y1 + lvH * .22} H${x + 5} M${x - 4} ${y0 - lvH * .45} H${x + 4}`, 'stroke-width': 1.2}, gk); });
      [[cx - pw / 2, cx], [cx, cx + pw / 2]].forEach(([a, b]) => el('path', {d: `M${a} ${y1 + lvH * .3} Q${(a + b) / 2} ${y1 + lvH * .14} ${b} ${y1 + lvH * .3}`, 'stroke-width': 1.1, opacity: .8}, gk));
      el('path', {d: `M${cx - pw / 2 - 6} ${y1 + lvH * .16} H${cx + pw / 2 + 6} M${cx - pw / 2 - 6} ${y1 + lvH * .08} H${cx + pw / 2 + 6}`, pathLength: 1}, gk); } }
  // the well: a deep round shaft drawn in section with rings
  const wl = el('g', {class: 'well', stroke: gold, 'stroke-width': 2.2, fill: 'none'}, g);
  el('path', {d: `M${wx} ${Y(0)} V${Y(L) + 90} M${wx + wellW} ${Y(0)} V${Y(L) + 90}`, pathLength: 1}, wl);
  for (let r = 0; r <= L; r++) el('path', {d: `M${wx} ${Y(r)} Q${wx + wellW / 2} ${Y(r) + 16} ${wx + wellW} ${Y(r)}`, 'stroke-width': 1.2, opacity: .7, pathLength: 1}, wl);
  el('path', {d: `M${wx + 4} ${Y(L) + 50} Q${wx + wellW / 2} ${Y(L) + 62} ${wx + wellW - 4} ${Y(L) + 50}`, stroke: '#7FB2C4', 'stroke-width': 2.4, class: 'water'}, wl);
  // ground line and level markers
  el('path', {d: `M${o.x - 60} ${Y(0)} H${wx + wellW + 60}`, stroke: ivory, 'stroke-width': 1.4, opacity: .6, class: 'ground', pathLength: 1}, g);
  const mk = el('g', {class: 'levels'}, g);
  for (let k = 1; k <= L; k++) { const yy = Y(k) - lvH * .5, gm = el('g', {class: 'lv'}, mk);
    el('line', {x1: o.x - 52, y1: Y(k), x2: o.x - 26, y2: Y(k), stroke: gold, 'stroke-width': 1.4}, gm);
    const t = el('text', {x: o.x - 64, y: Y(k) + 8, 'text-anchor': 'end', fill: '#E9C987', 'font-family': 'NSG', 'font-weight': 700, 'font-size': 26}, gm); t.textContent = '૦૧૨૩૪૫૬૭'[k]; }
  el('path', {d: `M${o.x - 40} ${Y(0)} V${Y(L)}`, stroke: gold, 'stroke-width': 1.2, 'stroke-dasharray': '4 6', class: 'dim', pathLength: 1}, g);
  return {g, X, Y, wx, wellW, lvH, stepW}; };

// ---------- GIFT City style skyline (invented towers drawn as architectural elevations: setbacks, a curved tower, spires, cranes)
VG.skyline = (svg, o = {x: 90, base: 1300, w: 900}) => { const K = o.k || 1;
  const g = el('g', {class: 'sky'}, svg), gold = '#D4A24C', iv = 'rgba(243,234,219,.32)';
  el('path', {d: `M${o.x - 40} ${o.base} H${o.x + o.w + 40}`, stroke: '#F3EADB', 'stroke-width': 1.6, opacity: .7, pathLength: 1, class: 'base'}, g);
  // [x fraction, width fraction, height, type]
  const T = [[0.00, .075, 190, 'flat'], [0.08, .07, 270, 'step'], [0.16, .085, 360, 'slant'], [0.27, .09, 470, 'step'], [0.385, .095, 640, 'spire'],
             [0.50, .095, 600, 'twin'], [0.615, .1, 430, 'curve'], [0.735, .08, 330, 'step'], [0.83, .075, 250, 'slant'], [0.915, .07, 170, 'flat']];
  T.forEach(([fx, fw, h0, ty], i) => { const h = h0 * K, x = o.x + fx * o.w, w = fw * o.w, y = o.base - h, gt = el('g', {class: 'tw t' + i}, g);
    let d;
    if (ty === 'step') d = `M${x} ${o.base} V${y + h * .28} H${x + w * .12} V${y + h * .1} H${x + w * .24} V${y} H${x + w * .76} V${y + h * .1} H${x + w * .88} V${y + h * .28} H${x + w} V${o.base}`;
    else if (ty === 'slant') d = `M${x} ${o.base} V${y + h * .12} L${x + w} ${y} V${o.base}`;
    else if (ty === 'spire') d = `M${x} ${o.base} V${y + 40} L${x + w * .5} ${y - 10} L${x + w} ${y + 40} V${o.base} M${x + w * .5} ${y - 10} V${y - 90}`;
    else if (ty === 'twin') d = `M${x} ${o.base} V${y} H${x + w * .42} V${o.base} M${x + w * .58} ${o.base} V${y + 30} H${x + w} V${o.base} M${x + w * .42} ${y + h * .45} H${x + w * .58} M${x + w * .42} ${y + h * .5} H${x + w * .58}`;
    else if (ty === 'curve') d = `M${x} ${o.base} V${y + 20} Q${x + w * .5} ${y - 40} ${x + w} ${y + 20} V${o.base}`;
    else d = `M${x} ${o.base} V${y} H${x + w} V${o.base}`;
    el('path', {d, fill: 'rgba(212,162,76,.05)', stroke: gold, 'stroke-width': 2.2, 'stroke-linejoin': 'round', 'stroke-linecap': 'round', pathLength: 1, class: 'outline'}, gt);
    // glass facade: fine vertical mullions + a few floor bands
    const wg = el('g', {stroke: iv, 'stroke-width': 1, class: 'win', opacity: o.win === false ? 0 : 1}, gt), top = ty === 'step' ? y + h * .3 : y + 50;
    for (let xx = x + w / 6; xx < x + w - 3; xx += w / 6) el('line', {x1: xx, y1: top, x2: xx, y2: o.base}, wg);
    for (let yy = top + 60; yy < o.base - 20; yy += 90) el('line', {x1: x + 4, y1: yy, x2: x + w - 4, y2: yy, 'stroke-width': 1.6}, wg);
    const lit = el('g', {fill: '#E9C987', class: 'lit', opacity: 0}, gt);
    for (let yy = top + 16; yy < o.base - 12; yy += 18) for (let c = 0; c < 5; c++) if ((i * 11 + Math.floor(yy / 18) * 7 + c * 5) % 9 === 0) el('rect', {x: x + 4 + c * w / 6 + 3, y: yy, width: w / 6 - 6, height: 5}, lit); });
  // two cranes: still building
  const cr = el('g', {stroke: '#E9C987', 'stroke-width': 1.6, fill: 'none', class: 'cranes'}, g);
  [[o.x + o.w * .21, 300 * K], [o.x + o.w * .79, 360 * K]].forEach(([cx, hh]) => { const t = o.base - hh;
    el('path', {d: `M${cx} ${o.base - 150 * K} V${t} M${cx - 40} ${t} H${cx + 110} M${cx} ${t - 26} L${cx - 40} ${t} M${cx} ${t - 26} L${cx + 110} ${t} M${cx + 90} ${t} V${t + 60}`, pathLength: 1}, cr); });
  return g; };
