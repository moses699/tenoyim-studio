/* Studio EDITOR (Moshe, Dec 7 2026): "Edit this design" - drag any line, change words / font / size / colour, effects
   (gold foil, emboss, shadow...), the standard words for each simcha, undo/redo, download JPG/PNG/PDF, and SAVE back to
   GitHub. Every save writes designs/<ID>/design.json + a row per change in changes.md + designs/<ID>/edits/<time>_<WHO>.json
   (before -> after), so Claude learns how Moshe and the designer change things.
   Idea taken (only these parts) from the designer's poster maker. Uses helpers from index.html:
   renderCanvas, arcRadius, fontFace, familyOf, weightOf, catalog, getTok, getWho, getLogin, REPO_API, b64, toast, esc, $ */
(function () {
  const EFFECTS = [
    ['flat', 'Plain'], ['foil', 'Gold foil'], ['silver', 'Silver foil'], ['gradient', 'Two-colour gradient'],
    ['emboss', 'Emboss (raised)'], ['engraved', 'Engraved (pressed in)'], ['shadow', 'Soft shadow'], ['glow', 'Glow'], ['outline', 'Outline']];
  const MIN = { small: 22, english: 27, big: 32, name: 34, headline: 110 };   // check_text.py minimums (warn only)
  const clone = o => JSON.parse(JSON.stringify(o));
  const pxOf = v => (v === undefined || v === null || v === '' || v === 0) ? 0 : (typeof v === 'number' ? v : parseFloat(v) || 0);

  // one effect -> the CSS fields renderCanvas already understands (shadow / gradient / filter / stroke)
  function applyEffect(L, eff, c2) {
    delete L.shadow; delete L.gradient; delete L.filter; delete L.stroke;
    L.effect = eff; if (c2) L.color2 = c2;
    const k = Math.max(1, L.size / 60);
    if (eff === 'foil') { L.gradient = 'linear-gradient(180deg,#f8e9a8 0%,#e0b955 38%,#a8771f 52%,#d9ad4b 70%,#f3d886 100%)'; L.filter = `drop-shadow(0 ${k.toFixed(1)}px ${k.toFixed(1)}px rgba(0,0,0,.35))`; }
    else if (eff === 'silver') { L.gradient = 'linear-gradient(180deg,#ffffff 0%,#d6d9de 40%,#8e949c 52%,#c9cdd3 70%,#f4f5f7 100%)'; L.filter = `drop-shadow(0 ${k.toFixed(1)}px ${k.toFixed(1)}px rgba(0,0,0,.35))`; }
    else if (eff === 'gradient') L.gradient = `linear-gradient(180deg,${L.color} 0%,${L.color2 || '#b08a3c'} 100%)`;
    else if (eff === 'emboss') L.shadow = `-${k.toFixed(1)}px -${k.toFixed(1)}px 0 rgba(255,255,255,.75), ${k.toFixed(1)}px ${k.toFixed(1)}px ${k.toFixed(1)}px rgba(0,0,0,.35)`;
    else if (eff === 'engraved') L.shadow = `0 ${k.toFixed(1)}px 0 rgba(255,255,255,.65), 0 -${k.toFixed(1)}px 0 rgba(0,0,0,.35)`;
    else if (eff === 'shadow') L.shadow = `0 ${(3 * k).toFixed(1)}px ${(7 * k).toFixed(1)}px rgba(0,0,0,.45)`;
    else if (eff === 'glow') L.shadow = `0 0 ${(8 * k).toFixed(1)}px ${L.color2 || 'rgba(255,240,200,.95)'}, 0 0 ${(18 * k).toFixed(1)}px ${L.color2 || 'rgba(255,240,200,.7)'}`;
    else if (eff === 'outline') L.stroke = `${Math.max(1, Math.round(k * 1.5))}px ${L.color2 || '#ffffff'}`;
    if (eff === 'flat') { delete L.effect; delete L.color2; }
  }
  const effectOf = L => L.effect || (L.gradient ? 'gradient' : L.shadow ? 'shadow' : L.stroke ? 'outline' : 'flat');

  /* ---------- drawing to a real picture (download) - same placement as the page ---------- */
  function parseShadows(s) {
    if (!s) return [];
    return s.split(/,(?![^(]*\))/).map(p => {
      const col = (p.match(/rgba?\([^)]*\)|#[0-9a-f]{3,8}/i) || ['rgba(0,0,0,.4)'])[0];
      const n = p.replace(col, '').trim().split(/\s+/).map(parseFloat).filter(v => !isNaN(v));
      return { x: n[0] || 0, y: n[1] || 0, blur: n[2] || 0, color: col };
    });
  }
  function parseGradient(g) {
    const stops = [...g.matchAll(/(rgba?\([^)]*\)|#[0-9a-f]{3,8})\s*([\d.]+%)?/gi)].map((m, i, a) => [m[1], m[2] ? parseFloat(m[2]) / 100 : i / Math.max(1, a.length - 1)]);
    return stops;
  }
  async function drawDesign(d, scale) {
    const c = document.createElement('canvas'); c.width = Math.round(1080 * scale); c.height = Math.round(1440 * scale);
    const x = c.getContext('2d'); x.scale(scale, scale);
    const img = await new Promise((res, rej) => { const i = new Image(); i.crossOrigin = 'anonymous'; i.onload = () => res(i); i.onerror = rej; i.src = d.background + '?t=' + Date.now(); });
    x.drawImage(img, 0, 0, 1080, 1440);
    for (const L of d.lines) {
      fontFace(L.font);
      const fam = familyOf(L.font), wt = weightOf(L.font, L.italic ? 500 : 400);
      const font = `${L.italic ? 'italic ' : ''}${wt} ${L.size}px ${fam}`;
      try { await document.fonts.load(font, L.text); } catch (e) {}
      x.font = font; x.direction = L.dir === 'ltr' ? 'ltr' : 'rtl';
      try { x.letterSpacing = pxOf(L.letter_spacing) + 'px'; } catch (e) {}
      const rows = String(L.text).split('\n'), lh = L.size * (L.line_height || 1.2), top = L.y - rows.length * lh / 2;
      const m0 = x.measureText('אבגabc'), asc = m0.fontBoundingBoxAscent || L.size * .8, des = m0.fontBoundingBoxDescent || L.size * .25;
      x.textAlign = L.align === 'right' ? 'right' : 'center';
      x.save();
      if (L.rotate) { x.translate(L.x, L.y); x.rotate(L.rotate * Math.PI / 180); x.translate(-L.x, -L.y); }
      if (L.arc && rows.length === 1 && !L.gradient) {           // a curved line (index.html arcRadius): letter by letter on the circle
        const chars = [...rows[0]], ws = chars.map(ch => x.measureText(ch).width), w = ws.reduce((a, b) => a + b, 0);
        const R = arcRadius(w, +L.arc), sg = Math.sign(+L.arc), base = top + (lh - (asc + des)) / 2 + asc;
        const ltr = L.dir === 'ltr'; let run = 0; x.textAlign = 'center'; x.fillStyle = L.color;
        chars.forEach((ch, i) => {
          const dx = ltr ? run + ws[i] / 2 - w / 2 : w / 2 - run - ws[i] / 2, a = dx / R; run += ws[i];
          x.save(); x.translate(L.x + R * Math.sin(a), base + sg * R * (1 - Math.cos(a))); x.rotate(sg * a); x.fillText(ch, 0, 0); x.restore();
        });
        x.restore(); continue;
      }
      rows.forEach((t, i) => {
        const base = top + i * lh + (lh - (asc + des)) / 2 + asc;
        let fill = L.color;
        if (L.gradient) {
          const g = x.createLinearGradient(0, base - asc, 0, base + des * .4);
          parseGradient(L.gradient).forEach(([col, at]) => { try { g.addColorStop(Math.min(1, Math.max(0, at)), col); } catch (e) {} });
          fill = g;
        }
        const shadows = parseShadows(L.shadow).concat(L.filter && /drop-shadow/.test(L.filter) ? parseShadows(L.filter.replace(/drop-shadow\(|\)$/g, '')) : []);
        for (const s of shadows) { x.save(); x.shadowColor = s.color; x.shadowOffsetX = s.x * scale; x.shadowOffsetY = s.y * scale; x.shadowBlur = s.blur * scale; x.fillStyle = fill; x.fillText(t, L.x, base); x.restore(); }
        if (L.stroke) { const m = L.stroke.match(/([\d.]+)px\s+(.+)/); if (m) { x.save(); x.lineWidth = parseFloat(m[1]) * 2; x.strokeStyle = m[2]; x.lineJoin = 'round'; x.strokeText(t, L.x, base); x.restore(); } }
        x.fillStyle = fill; x.fillText(t, L.x, base);
      });
      x.restore();
    }
    return c;
  }
  // tiny PDF writer (no outside library): one page, the picture as a JPEG
  function jpegToPdf(dataUrl, pxW, pxH, inW, inH) {
    const bin = atob(dataUrl.split(',')[1]); const img = new Uint8Array(bin.length); for (let i = 0; i < bin.length; i++) img[i] = bin.charCodeAt(i);
    const W = inW * 72, H = inH * 72, enc = new TextEncoder(), parts = [], offs = []; let len = 0;
    const put = x => { const b = typeof x === 'string' ? enc.encode(x) : x; parts.push(b); len += b.length; };
    const obj = (n, body) => { offs[n] = len; put(`${n} 0 obj\n`); body(); put('\nendobj\n'); };
    put('%PDF-1.4\n%\xff\xff\n');
    obj(1, () => put('<< /Type /Catalog /Pages 2 0 R >>'));
    obj(2, () => put('<< /Type /Pages /Kids [3 0 R] /Count 1 >>'));
    obj(3, () => put(`<< /Type /Page /Parent 2 0 R /MediaBox [0 0 ${W} ${H}] /Resources << /XObject << /Im0 4 0 R >> >> /Contents 5 0 R >>`));
    obj(4, () => { put(`<< /Type /XObject /Subtype /Image /Width ${pxW} /Height ${pxH} /ColorSpace /DeviceRGB /BitsPerComponent 8 /Filter /DCTDecode /Length ${img.length} >>\nstream\n`); put(img); put('\nendstream'); });
    const cs = `q ${W} 0 0 ${H} 0 0 cm /Im0 Do Q`;
    obj(5, () => put(`<< /Length ${cs.length} >>\nstream\n${cs}\nendstream`));
    const xref = len; put(`xref\n0 6\n0000000000 65535 f \n`); for (let n = 1; n <= 5; n++) put(String(offs[n]).padStart(10, '0') + ' 00000 n \n');
    put(`trailer\n<< /Size 6 /Root 1 0 R >>\nstartxref\n${xref}\n%%EOF`);
    return new Blob(parts, { type: 'application/pdf' });
  }
  async function download(d, kind) {
    const name = ((d.title || '').startsWith(d.id) ? '' : (d.id || 'design') + '-') + (d.title || '').replace(/[^\w\- ]+/g, '').trim().replace(/\s+/g, '-').slice(0, 40);
    const save = (url, fn) => { const a = document.createElement('a'); a.href = url; a.download = fn; document.body.appendChild(a); a.click(); a.remove(); };
    toast('Making the file...');
    if (kind === 'pdf') {
      const c = await drawDesign(d, 2400 / 1440);                     // 6 x 8 inch at 300 dpi
      const url = URL.createObjectURL(jpegToPdf(c.toDataURL('image/jpeg', 0.95), c.width, c.height, 6, 8)); save(url, name + '.pdf'); setTimeout(() => URL.revokeObjectURL(url), 5000);
    } else {
      const c = await drawDesign(d, kind === 'png' ? 2 : 1);
      save(c.toDataURL(kind === 'png' ? 'image/png' : 'image/jpeg', 0.93), name + (kind === 'png' ? '.png' : '.jpg'));
    }
    toast('Downloaded ✓');
  }

  /* ---------- GitHub save ---------- */
  async function ghGet(path) {
    const r = await fetch(`${REPO_API}/contents/${path.split('/').map(encodeURIComponent).join('/')}?ref=main&t=${Date.now()}`, { headers: { Authorization: 'Bearer ' + getTok(), Accept: 'application/vnd.github+json' } });
    if (r.status === 404) return null; if (!r.ok) throw new Error('GitHub said ' + r.status);
    const j = await r.json(); return { sha: j.sha, text: decodeURIComponent(escape(atob(j.content.replace(/\n/g, '')))) };
  }
  async function ghPut(path, text, message, sha) {
    const body = { message, content: b64(text) }; if (sha) body.sha = sha;
    const r = await fetch(`${REPO_API}/contents/${path.split('/').map(encodeURIComponent).join('/')}`, { method: 'PUT', headers: { Authorization: 'Bearer ' + getTok(), Accept: 'application/vnd.github+json' }, body: JSON.stringify(body) });
    if (!r.ok) throw new Error('GitHub said ' + r.status);
  }
  const FIELDS = ['text', 'font', 'size', 'color', 'x', 'y', 'letter_spacing', 'line_height', 'effect', 'color2'];
  function changesOf(before, after) {
    const rows = [], bm = Object.fromEntries(before.map(l => [l.id, l]));
    for (const a of after) {
      const b = bm[a.id];
      if (!b) { rows.push([a.id, `new line "${a.text.replace(/\n/g, ' / ')}" (${a.font} ${a.size}px ${a.color} at x ${a.x}, y ${a.y})`]); continue; }
      const parts = [];
      for (const f of FIELDS) {
        const bv = b[f] === undefined ? '' : b[f], av = a[f] === undefined ? '' : a[f];
        if (String(bv) !== String(av)) parts.push(f === 'text' ? `text "${String(bv).replace(/\n/g, ' / ')}" -> "${String(av).replace(/\n/g, ' / ')}"` : `${f === 'color' ? 'colour' : f} ${bv || '-'} -> ${av || '-'}`);
      }
      if (parts.length) rows.push([a.id, parts.join(', ')]);
    }
    const am = new Set(after.map(l => l.id));
    before.filter(b => !am.has(b.id)).forEach(b => rows.push([b.id, `line removed ("${b.text.replace(/\n/g, ' / ')}")`]));
    return rows;
  }

  /* ---------- the editor ---------- */
  window.openEditor = async function (opts) {
    // opts: { d0, d (with the option on screen), optLabel, host (element), onClose }
    const { d0, host } = opts;
    let lines = clone(opts.d.lines), sel = null, undo = [], redo = [], dirty = false;
    const startLines = clone(lines);
    let wordsets = {}; try { wordsets = await fetch('wordsets.json?t=' + Date.now()).then(r => r.json()); } catch (e) {}
    const cat = d0.category || 'tenoyim';
    let mzKind = {}; try { (await fetch('fonts/mz/mz_catalog.json?t=' + Date.now()).then(r => r.json())).forEach(f => { mzKind[f.name] = f.kind; }); } catch (e) {}
    const fontNames = Object.keys(catalog).sort((a, b) => (a.startsWith('MZ ') - b.startsWith('MZ ')) || a.localeCompare(b));
    const lay = d0.layout || {}; const cx = lay.cx || 540;

    host.innerHTML = `
      <div class="panel" style="margin-bottom:12px;border-color:#1a73e8">
        <div class="row" style="justify-content:space-between">
          <b style="font-size:16px">✏ Editing ${esc(d0.id)}${opts.optLabel ? ` <span class="muted">(started from option: ${esc(opts.optLabel)})</span>` : ''}</b>
          <span class="row">
            <button id="eUndo" title="Undo (Ctrl+Z)">↶ Undo</button><button id="eRedo" title="Redo (Ctrl+Y)">↷ Redo</button>
            <select id="eDl"><option value="">⬇ Download...</option><option value="jpg">JPG for WhatsApp</option><option value="png">PNG, sharp (2x)</option><option value="pdf">PDF for print (6x8 in, 300 dpi)</option></select>
            <button class="primary" id="eSave">💾 Save</button><button id="eClose">Close</button>
          </span>
        </div>
        <div id="eState" class="state"></div>
        <p class="muted" style="margin:4px 0 0">Tap a line to pick it. To pick a whole section: drag a box over those lines, starting on an empty spot (or press "All lines"). Drag to move (it snaps to the centre line). Change it on the right. <b>Save</b> keeps it and writes down what you changed.</p>
      </div>
      <div class="pair" style="align-items:flex-start">
        <div id="eStage" style="position:relative;touch-action:none"></div>
        <div style="flex:1;min-width:300px;max-width:420px">
          <div class="panel" id="eLine"><h3>Pick a line</h3><p class="muted">Tap any text on the design.</p></div>
          <div class="panel"><h3>Words</h3>
            <div class="row" style="margin-bottom:8px">
              <button id="eStd">Use the standard words for ${esc(cat)}</button>
              <button id="eSaveStd" title="Make these words the standard for this simcha">★ Make these the standard</button>
            </div>
            <div id="eWords" style="max-height:360px;overflow:auto"></div>
          </div>
        </div>
      </div>`;
    const setState = (t, cls) => { const s = $('#eState'); s.textContent = t; s.className = 'state ' + (cls || ''); };
    const scaleOf = () => Math.min(640, Math.max(360, (host.clientWidth || 1000) - 460)) / 1080;

    function push() { undo.push(clone(lines)); if (undo.length > 80) undo.shift(); redo = []; dirty = true; }
    function doUndo() { if (!undo.length) return; redo.push(clone(lines)); lines = undo.pop(); dirty = true; draw(); panel(); words(); }
    function doRedo() { if (!redo.length) return; undo.push(clone(lines)); lines = redo.pop(); dirty = true; draw(); panel(); words(); }
    let sels = new Set(), multi = false;               // several lines picked at once (Moshe Dec 7: "click on a few to move a few at a time")
    const cur = () => lines.find(l => l.id === sel);
    const picked = () => lines.filter(l => sels.has(l.id));
    function pick(id, add) {
      if (add) { if (sels.has(id) && sels.size > 1) { sels.delete(id); if (sel === id) sel = [...sels].pop(); } else { sels.add(id); sel = id; } }
      else if (!sels.has(id) || sels.size === 1) { sels = new Set([id]); sel = id; }
      else sel = id;
    }

    function draw() {
      const st = $('#eStage'), s = scaleOf(); st.innerHTML = '';
      const view = renderCanvas({ ...d0, lines }, s, {});
      st.appendChild(view);
      st.insertAdjacentHTML('beforeend', `<div id="eGuide" style="display:none;position:absolute;top:0;bottom:0;left:${cx * s}px;width:0;border-left:1px dashed #e8463a;pointer-events:none"></div>
        <div id="eGuideH" style="display:none;position:absolute;left:0;right:0;height:0;border-top:1px dashed #e8463a;pointer-events:none"></div>`);
      view.querySelectorAll('.ln').forEach(el => {
        const LL = lines.find(l => l.id === el.dataset.id);
        if (LL && LL.align !== 'right') { el.style.left = LL.x + 'px'; el.style.width = 'max-content'; el.style.transform = `translate(-50%,-50%)${LL.rotate ? ` rotate(${LL.rotate}deg)` : ''}`; el.style.rotate = ''; }
        el.style.cursor = 'move';
        el.style.outline = sels.has(el.dataset.id) ? (el.dataset.id === sel ? '3px solid #1a73e8' : '3px solid #34a853') : '1px dashed rgba(26,115,232,.35)';
        el.addEventListener('pointerdown', ev => {
          ev.preventDefault(); const id = el.dataset.id;
          const add = multi || ev.shiftKey || ev.ctrlKey || ev.metaKey;
          const wasSel = sels.has(id);
          if (!(wasSel && !add)) pick(id, add); else sel = id;
          const group = picked(); if (!group.length) { draw(); panel(); return; }
          const start = group.map(l => [l, l.x, l.y]), els = group.map(l => view.querySelector(`.ln[data-id="${CSS.escape(l.id)}"]`));
          const sx = ev.clientX, sy = ev.clientY; let moved = false;
          el.setPointerCapture(ev.pointerId);
          const mv = e => {
            let dx = (e.clientX - sx) / s; let dy = (e.clientY - sy) / s;
            if (!moved && Math.hypot(dx, dy) < 2) return;
            if (!moved) { push(); moved = true; }
            const me = start.find(t => t[0].id === id); let snap = false;
            if (me && Math.abs(me[1] + dx - cx) < 8) { dx = cx - me[1]; snap = true; }
            $('#eGuide').style.display = snap ? 'block' : 'none';
            // snap level with another line (so two lines side by side sit exactly straight)
            let snapY = null;
            if (me) { const ids = new Set(start.map(t => t[0].id)); for (const o of lines) { if (ids.has(o.id)) continue; if (Math.abs(me[2] + dy - o.y) < 7) { dy = o.y - me[2]; snapY = o.y; break; } } }
            const gh = $('#eGuideH'); gh.style.display = snapY === null ? 'none' : 'block'; if (snapY !== null) gh.style.top = (snapY * s) + 'px';
            start.forEach(([L, ox, oy], i) => {
              L.x = Math.round(ox + dx); L.y = Math.round(oy + dy); const E = els[i]; if (!E) return;
              if (L.align === 'right') E.style.right = (1080 - L.x) + 'px'; else E.style.left = L.x + 'px';
              E.style.top = L.y + 'px';
            });
          };
          const up = () => { el.removeEventListener('pointermove', mv); el.removeEventListener('pointerup', up); $('#eGuide').style.display = 'none'; $('#eGuideH').style.display = 'none'; draw(); panel(); words(); };
          el.addEventListener('pointermove', mv); el.addEventListener('pointerup', up);
        });
      });
    }
    // drag on an empty spot of the design = draw a box; every line inside it gets picked (a whole section at once)
    function bandSelect() {
      const st = $('#eStage'); if (!st || st.dataset.band) return; st.dataset.band = '1';
      st.addEventListener('pointerdown', ev => {
        if (ev.target.closest('.ln')) return;
        const r0 = st.getBoundingClientRect(), s = scaleOf(), x0 = ev.clientX - r0.left, y0 = ev.clientY - r0.top;
        const band = document.createElement('div'); band.style.cssText = `position:absolute;border:1px dashed #1a73e8;background:rgba(26,115,232,.10);left:${x0}px;top:${y0}px;width:0;height:0;pointer-events:none;z-index:3`;
        st.appendChild(band); st.setPointerCapture(ev.pointerId); ev.preventDefault();
        const mv = e => { const x = e.clientX - r0.left, y = e.clientY - r0.top; band.style.left = Math.min(x, x0) + 'px'; band.style.top = Math.min(y, y0) + 'px'; band.style.width = Math.abs(x - x0) + 'px'; band.style.height = Math.abs(y - y0) + 'px'; };
        const up = e => {
          st.removeEventListener('pointermove', mv); st.removeEventListener('pointerup', up); band.remove();
          const x = e.clientX - r0.left, y = e.clientY - r0.top, X0 = Math.min(x, x0) / s, X1 = Math.max(x, x0) / s, Y0 = Math.min(y, y0) / s, Y1 = Math.max(y, y0) / s;
          if (X1 - X0 < 6 && Y1 - Y0 < 6) { if (!multi && !e.shiftKey) { sels = new Set(); sel = null; draw(); panel(); } return; }
          const inside = lines.filter(l => l.y >= Y0 && l.y <= Y1 && (l.align === 'right' ? l.x - 200 : l.x) >= X0 - 400 && (l.align === 'right' ? l.x - 200 : l.x) <= X1 + 400).map(l => l.id);
          if (!inside.length) return;
          if (!(multi || e.shiftKey)) sels = new Set();
          inside.forEach(id => sels.add(id)); sel = inside[inside.length - 1]; draw(); panel(); toast(`${sels.size} lines picked - drag one of them or use the arrows`);
        };
        st.addEventListener('pointermove', mv); st.addEventListener('pointerup', up);
      });
    }
    function boxes() {          // each picked line's height on the canvas (from the page), for equal spacing
      const s = scaleOf(), out = {};
      document.querySelectorAll('#eStage .ln').forEach(el => { const r = el.getBoundingClientRect(); out[el.dataset.id] = r.height / s; });
      return out;
    }
    function equalSpacing() {
      let group = picked(); if (group.length < 3) group = lines.slice();
      group = group.filter(l => l.align !== 'right').sort((a, b) => a.y - b.y); if (group.length < 3) return toast('Pick 3 or more lines (or none for all lines).');
      const h = boxes(); push();
      const top = group[0].y - h[group[0].id] / 2, bot = group[group.length - 1].y + h[group[group.length - 1].id] / 2;
      const sum = group.reduce((t, l) => t + h[l.id], 0), gap = (bot - top - sum) / (group.length - 1);
      let y = top; group.forEach(l => { l.y = Math.round(y + h[l.id] / 2); y += h[l.id] + gap; });
      draw(); panel(); toast(`Equal spacing on ${group.length} lines (gap ${Math.round(gap)}px)`);
    }

    // font list: every name written IN its own font, with the line's words, so he can see what each font looks like
    // FONT PICKER (Moshe Dec 7): 1) the fonts used on this invitation, 2) a row of fonts LIKE the one this line has
    // (same kind: e.g. all MZ Tall, or the other weights of Frank Ruhl), 3) fonts picked lately; the full list only on request
    const STYLE = { sefer: ['Frank Ruhl Libre', 'Keter YG', 'Drugulin CLM', 'Frank Sofer', 'Shlomo', 'Hadassah', 'Vilna Sofer', 'Romm Vilna', 'David Libre'],
      condensed: ['Karantina', 'Horev'], heavy: ['Gladia CLM', 'Aharoni CLM', 'Secular One', 'Suez One', 'Rubik', 'Heebo', 'Assistant'],
      round: ['Yehuda CLM', 'Ellinia CLM', 'Tnua Libre', 'Varela', 'Miriam Libre'], pen: ['Ozrad CLM', 'Lulav CLM', 'Makabi YG', 'Stam'] };
    const famOf = f => f.startsWith('MZ ') ? f.replace(/\s+\d+$/, '') : f.replace(/\s+(Regular|Bold|Black|Medium|Light|Thin|Heavy|SemiBold|ExtraBold|ExtraLight|Italic|Title|Heading)$/g, '');
    const kindOf = f => { if (mzKind[f]) return 'mz:' + mzKind[f]; for (const [k, v] of Object.entries(STYLE)) if (v.some(x => f.startsWith(x))) return k; return 'other:' + famOf(f); };
    function kin(f) {
      const k = kindOf(f), fam = famOf(f);
      const same = fontNames.filter(x => x !== f && famOf(x) === fam);
      const like = fontNames.filter(x => x !== f && famOf(x) !== fam && kindOf(x) === k);
      return [f, ...same, ...like].slice(0, 40);
    }
    let allOpen = false;
    function fontPicker(box, sample, current, onPick) {
      let recent = []; try { recent = JSON.parse(localStorage.getItem('edRecentFonts') || '[]'); } catch (e) {}
      const used = [...new Set(lines.map(l => l.font))], lately = recent.filter(f => !used.includes(f) && catalog[f]).slice(0, 6), near = kin(current || used[0]);
      const word = (sample || 'שמחת').replace(/\n/g, ' ').slice(0, 12);
      const chip = (f, tag) => `<button class="fu" data-f="${esc(f)}" title="${esc(f)}" style="flex:none;padding:4px 10px;${f === current ? 'background:#e8f0fe;border-color:#1a73e8;' : ''}">
          <span style="font-family:${familyOf(f).replace(/"/g, '&quot;')};font-weight:${weightOf(f, 400)};font-size:19px" dir="auto">${esc(word)}</span>
          <span style="font-size:10px;color:#6c716b;margin-left:4px">${esc(f)}${tag || ''}</span></button>`;
      [...used, ...near, ...lately].forEach(fontFace);
      box.innerHTML = `
        <div class="muted" style="margin:8px 0 4px">Fonts used on this invitation (${used.length}):</div>
        <div class="row" style="gap:6px">${used.map(f => chip(f, '')).join('')}</div>
        <div class="muted" style="margin:10px 0 4px">Fonts like <b>${esc(current || '')}</b> - scroll sideways or use ◀ ▶:
          <button class="fp" title="Previous" style="padding:2px 8px">◀</button><button class="fn" title="Next" style="padding:2px 8px">▶</button></div>
        <div class="fk" style="display:flex;gap:6px;overflow-x:auto;padding-bottom:6px">${near.map(f => chip(f, '')).join('')}</div>
        ${lately.length ? `<div class="muted" style="margin:6px 0 4px">Picked lately:</div><div class="row" style="gap:6px">${lately.map(f => chip(f, '')).join('')}</div>` : ''}
        <button class="fall" style="margin-top:8px">${allOpen ? 'Hide all fonts ▴' : 'All fonts ▾ (search every font)'}</button>
        <div class="fwrap" style="display:${allOpen ? 'block' : 'none'}"><input class="fq" placeholder="Search fonts (e.g. MZ Narrow, Tall, Ktav)..." style="width:100%;padding:6px;margin:6px 0 4px">
        <div class="fl" style="height:230px;overflow:auto;border:1px solid var(--line);border-radius:8px"></div></div>`;
      const pickF = f => { try { const r = [f, ...recent.filter(x => x !== f)].slice(0, 8); localStorage.setItem('edRecentFonts', JSON.stringify(r)); } catch (e) {} onPick(f); };
      // a swipe to scroll the font rows must NOT pick a font (phone): only a real tap does
      const tapOnly = (el, fn) => { let x0 = 0, y0 = 0, moved = false;
        el.addEventListener('pointerdown', e => { x0 = e.clientX; y0 = e.clientY; moved = false; });
        el.addEventListener('pointermove', e => { if (Math.hypot(e.clientX - x0, e.clientY - y0) > 8) moved = true; });
        el.onclick = e => { if (moved) { e.preventDefault(); return; } fn(); }; };
      box.querySelectorAll('.fu').forEach(b => tapOnly(b, () => pickF(b.dataset.f)));
      const onK = box.querySelector(`.fk .fu[data-f="${CSS.escape(current || '')}"]`); if (onK) setTimeout(() => onK.scrollIntoView({ block: 'nearest', inline: 'center' }), 0);
      const step = k => { const i = near.indexOf(current); pickF(near[(i + k + near.length) % near.length]); };
      box.querySelector('.fp').onclick = () => step(-1); box.querySelector('.fn').onclick = () => step(1);
      let filled = false;
      const fill = () => {
        if (filled) return; filled = true;
        const list = box.querySelector('.fl'), txt = (sample || 'שמחת תנאים').replace(/\n/g, ' ').slice(0, 28);
        list.innerHTML = fontNames.map(f => `<div class="fi" data-f="${esc(f)}" style="padding:4px 8px;cursor:pointer;border-bottom:1px solid #f0eee9;${f === current ? 'background:#e8f0fe;' : ''}">
            <div style="font-size:11px;color:#6c716b;font-family:Inter,sans-serif">${esc(f)}${f.startsWith('MZ ') ? ' · ours' : ''}</div>
            <div class="fs" dir="auto" style="font-size:24px;line-height:1.25;white-space:nowrap;overflow:hidden;text-overflow:ellipsis">${esc(txt)}</div></div>`).join('');
        const io = new IntersectionObserver(es => es.forEach(e => { if (!e.isIntersecting) return; const f = e.target.dataset.f; fontFace(f);
          const t = e.target.querySelector('.fs'); t.style.fontFamily = familyOf(f); t.style.fontWeight = weightOf(f, 400); io.unobserve(e.target); }), { root: list, rootMargin: '120px' });
        list.querySelectorAll('.fi').forEach(el => { io.observe(el); tapOnly(el, () => pickF(el.dataset.f)); });
        const on = list.querySelector(`.fi[data-f="${CSS.escape(current || '')}"]`); if (on) setTimeout(() => { list.scrollTop = on.offsetTop - 60; }, 0);
        box.querySelector('.fq').oninput = e => { const q = e.target.value.toLowerCase(); list.querySelectorAll('.fi').forEach(el => el.style.display = !q || el.dataset.f.toLowerCase().includes(q) ? '' : 'none'); };
      };
      if (allOpen) fill();
      box.querySelector('.fall').onclick = () => { allOpen = !allOpen; box.querySelector('.fwrap').style.display = allOpen ? 'block' : 'none'; box.querySelector('.fall').textContent = allOpen ? 'Hide all fonts ▴' : 'All fonts ▾ (search every font)'; if (allOpen) fill(); };
    }
    const multiBar = () => `<div class="row" style="margin-bottom:8px"><button id="eMulti" style="${multi ? 'background:#34a853;color:#fff;border-color:#34a853' : ''}">${multi ? '☑ Picking several: ON' : '☐ Pick several lines'}</button>
        <button id="eAll">All lines</button><button id="eNone">None</button></div>
        <p class="muted" style="margin:0 0 6px">On a computer you can also hold Shift and click lines.</p>`;
    const moveRow = () => `<div class="row" style="margin-top:8px">Move
          <button data-mv="-1,0">←</button><button data-mv="1,0">→</button><button data-mv="0,-1">↑</button><button data-mv="0,1">↓</button>
          <span class="muted">(Shift = 10px)</span> <button id="lCtr">Centre</button> <button id="lEq">↕ Equal spacing</button></div>
        <div class="row" style="margin-top:6px"><button id="lSpr" title="More space between the lines, from the top line down">⇕ Spread out</button><button id="lTgt" title="Less space between the lines">⇕ Pull together</button>
          ${picked().length > 1 ? '<button id="lLvl" title="Put the picked lines at the same height, side by side">⟷ Same height</button><button id="lJoin" title="Make the picked lines one line">⊕ Join into one line</button>' : ''}</div>
        <p class="muted" style="margin:4px 0 0">Spread / Pull work on the picked lines (or the whole design if none are picked). The top line stays put.</p>`;
    function spread(k) {
      let g = picked(); if (g.length < 2) g = lines.slice(); push();
      const top = Math.min(...g.map(l => l.y)); g.forEach(l => { l.y = Math.round(top + (l.y - top) * k); });
      draw(); panel(); toast(k > 1 ? 'Spread out' : 'Pulled together');
    }
    function bindCommon(box, group) {
      $('#eMulti').onclick = () => { multi = !multi; panel(); };
      $('#eAll').onclick = () => { sels = new Set(lines.map(l => l.id)); sel = lines[0].id; draw(); panel(); };
      $('#eNone').onclick = () => { sels = new Set(); sel = null; draw(); panel(); };
      box.querySelectorAll('[data-mv]').forEach(b => b.onclick = ev => { const [dx, dy] = b.dataset.mv.split(',').map(Number), k = ev.shiftKey ? 10 : 1; push(); group().forEach(l => { l.x += dx * k; l.y += dy * k; }); draw(); panel(); });
      $('#lCtr').onclick = () => { push(); group().forEach(l => { l.x = cx; }); draw(); panel(); };
      $('#lEq').onclick = equalSpacing;
      $('#lSpr').onclick = () => spread(1.05); $('#lTgt').onclick = () => spread(0.95);
      if ($('#lLvl')) $('#lLvl').onclick = () => { const g = picked(), ref = cur() || g[0]; push(); g.forEach(l => { l.y = ref.y; }); draw(); panel(); toast('Same height - drag one to place them'); };
      if ($('#lJoin')) $('#lJoin').onclick = () => {
        const g = picked().slice().sort((a, b) => a.y - b.y || b.x - a.x); if (g.length < 2) return;
        if (!confirm(`Join ${g.length} lines into one line:\n"${g.map(l => l.text.replace(/\n/g, ' ')).join(' ')}"?`)) return;
        push(); const keep = g[0]; keep.text = g.map(l => l.text.replace(/\n/g, ' ')).join(' '); keep.x = cx;
        const drop = new Set(g.slice(1).map(l => l.id)); lines = lines.filter(l => !drop.has(l.id));
        sels = new Set([keep.id]); sel = keep.id; draw(); panel(); words(); toast('Joined into ' + keep.id);
      };
    }

    function panel() {
      const box = $('#eLine'), group = picked();
      if (!group.length) { box.innerHTML = multiBar() + '<h3>Pick a line</h3><p class="muted">Tap any text on the design. To move a few together: press "Pick several lines", tap them, then drag one.</p>' + moveRow();
        bindCommon(box, () => lines); return; }
      if (group.length > 1) {
        box.innerHTML = multiBar() + `<h3>${group.length} lines picked</h3><p class="muted" dir="auto">${group.map(l => esc(l.id)).join(', ')}</p>
          <div class="row">Size of all <button id="gSm">A−</button><button id="gBg">A+</button>  Colour of all <input id="gCol" type="color" value="${/^#[0-9a-f]{6}$/i.test(group[0].color) ? group[0].color : '#000000'}"></div>
          <div class="muted" style="margin-top:8px">Font for all of them:</div><div id="gFonts"></div>` + moveRow();
        bindCommon(box, picked);
        $('#gSm').onclick = () => { push(); group.forEach(l => { l.size = Math.round(l.size * 0.95 * 10) / 10; if (l.effect) applyEffect(l, l.effect); }); draw(); };
        $('#gBg').onclick = () => { push(); group.forEach(l => { l.size = Math.round(l.size * 1.05 * 10) / 10; if (l.effect) applyEffect(l, l.effect); }); draw(); };
        $('#gCol').onchange = e => { push(); group.forEach(l => { l.color = e.target.value; if (l.effect) applyEffect(l, l.effect); }); draw(); };
        fontPicker($('#gFonts'), group[0].text, group[0].font, f => { push(); group.forEach(l => { l.font = f; }); draw(); panel(); });
        return;
      }
      const L = group[0]; sel = L.id;
      const min = L.role === 'headline' ? ((/\n/.test(L.text) || !/ /.test(L.text.trim())) ? 158 : 110) : (L.id.startsWith('name') ? 34 : (MIN[L.role] || 0));
      const eff = effectOf(L);
      box.innerHTML = multiBar() + `<h3>Line: ${esc(L.id)} <span class="muted">(${esc(L.role || '')})</span></h3>
        <textarea id="lText" dir="auto" style="min-height:54px">${esc(L.text)}</textarea>
        <div class="muted" style="margin-top:6px">Font now: <b>${esc(L.font)}</b></div><div id="lFonts"></div>
        <div class="row" style="margin-top:8px">Size <button id="lSm">A−</button><input id="lSize" type="number" step="1" value="${L.size}" style="width:76px;padding:5px"><button id="lBg">A+</button>
          <span id="lMin" class="muted"></span></div>
        <input id="lSizeR" type="range" min="14" max="320" value="${L.size}" style="width:100%">
        <div class="row" style="margin-top:6px">Colour <input id="lCol" type="color" value="${/^#[0-9a-f]{6}$/i.test(L.color) ? L.color : '#000000'}">
          <span class="muted">${esc(L.color)}</span> ${[...new Set(lines.map(l => l.color).filter(c => /^#[0-9a-f]{6}$/i.test(c)))].slice(0, 6).map(c => `<button class="cu" data-c="${c}" title="${c} (on this design)" style="width:22px;height:22px;padding:0;border-radius:50%;background:${c}"></button>`).join('')}
          Spacing <input id="lLs" type="number" step="0.5" value="${pxOf(L.letter_spacing)}" style="width:62px;padding:5px">px</div>
        <div class="row" style="margin-top:6px">Effect <select id="lEff">${EFFECTS.map(([k, n]) => `<option value="${k}" ${k === eff ? 'selected' : ''}>${n}</option>`).join('')}</select>
          <span id="lC2w" style="display:${['gradient', 'glow', 'outline'].includes(eff) ? 'inline' : 'none'}">2nd colour <input id="lC2" type="color" value="${/^#[0-9a-f]{6}$/i.test(L.color2 || '') ? L.color2 : '#b08a3c'}"></span></div>` +
        moveRow() + `<p class="muted" style="margin:6px 0 0">x ${L.x}, y ${L.y}</p>`;
      bindCommon(box, () => [L]);
      const set = (fn, live) => { if (!live) push(); fn(L); dirty = true; draw(); };
      const showMin = () => { $('#lMin').textContent = min && L.size < min - 0.5 ? `below the minimum ${min}px` : ''; $('#lMin').style.color = '#a33'; };
      showMin();
      let tFirst = true;
      $('#lText').oninput = e => { if (tFirst) { push(); tFirst = false; } L.text = e.target.value; dirty = true; draw(); words(); };
      fontPicker($('#lFonts'), L.text, L.font, f => { set(l => { l.font = f; }); panel(); });
      const size = v => { L.size = Math.max(10, Math.round(v * 10) / 10); if (L.effect) applyEffect(L, L.effect); $('#lSize').value = L.size; $('#lSizeR').value = L.size; showMin(); draw(); };
      $('#lSm').onclick = () => { push(); size(L.size * 0.95); }; $('#lBg').onclick = () => { push(); size(L.size * 1.05); };
      $('#lSize').onchange = e => { push(); size(+e.target.value); };
      let rFirst = true; $('#lSizeR').oninput = e => { if (rFirst) { push(); rFirst = false; } size(+e.target.value); };
      $('#lSizeR').onchange = () => { rFirst = true; };
      $('#lCol').oninput = e => { set(l => { l.color = e.target.value; if (l.effect) applyEffect(l, l.effect); }); };
      $('#lCol').onchange = () => panel();
      box.querySelectorAll('.cu').forEach(b => b.onclick = () => { set(l => { l.color = b.dataset.c; if (l.effect) applyEffect(l, l.effect); }); panel(); });
      $('#lLs').onchange = e => set(l => { l.letter_spacing = (+e.target.value || 0) + 'px'; if (!+e.target.value) delete l.letter_spacing; });
      $('#lEff').onchange = e => { set(l => applyEffect(l, e.target.value, l.color2)); panel(); };
      if ($('#lC2')) $('#lC2').onchange = e => { set(l => applyEffect(l, effectOf(l), e.target.value)); };
    }

    function words() {
      const w = $('#eWords');
      w.innerHTML = lines.map(l => `<div class="row" style="margin-bottom:4px;flex-wrap:nowrap"><span class="muted" style="width:70px;flex:none;font-size:11px">${esc(l.id)}</span>
        <input data-w="${esc(l.id)}" dir="auto" value="${esc(l.text.replace(/\n/g, ' / '))}" style="flex:1;padding:5px;${sels.has(l.id) ? 'border:2px solid #1a73e8' : ''}"></div>`).join('') +
        '<p class="muted">" / " = a new line inside the same block.</p>';
      w.querySelectorAll('[data-w]').forEach(inp => {
        let first = true;
        inp.oninput = () => { if (first) { push(); first = false; } const L = lines.find(l => l.id === inp.dataset.w); L.text = inp.value.replace(/\s*\/\s*/g, '\n'); dirty = true; draw(); if (L.id === sel) { const t = $('#lText'); if (t) t.value = L.text; } };
        inp.onfocus = () => { pick(inp.dataset.w, multi); draw(); panel(); };
      });
    }

    $('#eStd').onclick = () => {
      const ws = wordsets[cat]; if (!ws) return toast('No standard words saved for this simcha yet.');
      push(); let n = 0; lines.forEach(l => { if (ws.lines[l.id] !== undefined && ws.lines[l.id] !== l.text) { l.text = ws.lines[l.id]; n++; } });
      dirty = true; draw(); panel(); words(); toast(n ? `${n} lines got the standard words` : 'The words are already the standard ones');
    };
    $('#eSaveStd').onclick = async () => {
      if (!getTok() || !getWho()) { openConnect(); return; }
      if (!confirm(`Make the words on this design the STANDARD words for ${cat}?\nNew designs and "Use the standard words" will use them.`)) return;
      try {
        const g = await ghGet('wordsets.json'); const all = g ? JSON.parse(g.text) : {};
        all[cat] = { from: d0.id, note: `saved from the editor by [${getWho()}] ${new Date().toISOString().slice(0, 10)}`, lines: Object.fromEntries(lines.map(l => [l.id, l.text])) };
        await ghPut('wordsets.json', JSON.stringify(all, null, 1), `[${getWho()}] standard words for ${cat} (from ${d0.id})`, g && g.sha);
        wordsets = all; toast('Saved as the standard words ✓');
      } catch (e) { toast('Could not save (' + e.message + ')'); }
    };
    $('#eUndo').onclick = doUndo; $('#eRedo').onclick = doRedo;
    const keys = e => {
      if (!document.body.contains(host) || !$('#eStage')) { document.removeEventListener('keydown', keys); return; }
      const tag = (e.target.tagName || '').toLowerCase(); if (tag === 'input' || tag === 'textarea' || tag === 'select') return;
      if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'z') { e.preventDefault(); doUndo(); }
      else if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'y') { e.preventDefault(); doRedo(); }
      else if (sels.size && ['ArrowLeft', 'ArrowRight', 'ArrowUp', 'ArrowDown'].includes(e.key)) {
        e.preventDefault(); const k = e.shiftKey ? 10 : 1; push();
        picked().forEach(L => { if (e.key === 'ArrowLeft') L.x -= k; if (e.key === 'ArrowRight') L.x += k; if (e.key === 'ArrowUp') L.y -= k; if (e.key === 'ArrowDown') L.y += k; });
        draw(); panel();
      }
    };
    document.addEventListener('keydown', keys);
    $('#eDl').onchange = async e => { const k = e.target.value; e.target.value = ''; if (!k) return; try { await download({ ...d0, lines }, k); } catch (err) { console.error(err); toast('Could not make the file: ' + err.message); } };
    $('#eClose').onclick = () => { if (dirty && !confirm('Close without saving your changes?')) return; document.removeEventListener('keydown', keys); opts.onClose(false); };
    $('#eSave').onclick = async () => {
      const rows = changesOf(d0.lines, lines);
      if (!rows.length) return setState('Nothing changed yet.', 'bad');
      if (!getTok() || !getWho()) { setState('Connect once first (who you are + your key), then press Save again.', 'bad'); openConnect(); return; }
      const who = getWho(), login = getLogin(), now = new Date(), pad = n => String(n).padStart(2, '0');
      const date = `${now.getFullYear()}-${pad(now.getMonth() + 1)}-${pad(now.getDate())}`, stamp = `${date}_${pad(now.getHours())}-${pad(now.getMinutes())}-${pad(now.getSeconds())}`;
      setState('Saving...');
      try {
        const g = await ghGet(`designs/${d0.id}/design.json`); if (!g) throw new Error('design not found');
        const live = JSON.parse(g.text);
        if (JSON.stringify(live.lines) !== JSON.stringify(d0.lines) && !confirm('Someone else saved this design after you opened it. Save your version over it?')) { setState('Not saved.', 'bad'); return; }
        live.lines = clone(lines);
        // the saved version shows first (an option with nothing to change = the design as saved)
        live.options = [{ id: 'E1', label: `As edited by ${who}`, note: `Saved by hand in the studio editor, ${date}`, set: {} }, ...(live.options || []).filter(o => o.id !== 'E1')];
        await ghPut(`designs/${d0.id}/design.json`, JSON.stringify(live, null, 1) + '\n', `[${who}] ${d0.id}: ${rows.length} line${rows.length > 1 ? 's' : ''} edited in the studio editor`, g.sha);
        const log = await ghGet(`designs/${d0.id}/changes.md`);
        const add = rows.map(([id, what]) => `| - | ${date} | ${id} | ${what.replace(/\|/g, '/')} | edited by hand in the studio editor${opts.optLabel ? ' (started from option: ' + opts.optLabel.replace(/\|/g, '/') + ')' : ''}. By: [${who}] |`).join('\n');
        await ghPut(`designs/${d0.id}/changes.md`, (log ? log.text.replace(/\s*$/, '\n') : '| n | date | line | change | reason |\n|---|---|---|---|---|\n') + add + '\n', `[${who}] ${d0.id}: change log for the editor save`, log && log.sha);
        const rec = { design: d0.id, by: who, github: login || null, date: now.toISOString(), started_from_option: opts.optLabel || null, changes: rows.map(([id, what]) => ({ line: id, what })), before: d0.lines, after: lines };
        await ghPut(`designs/${d0.id}/edits/${stamp}_${who}.json`, JSON.stringify(rec, null, 1), `[${who}] ${d0.id}: editor record`);
        dirty = false; setState(`Saved ✓ (${rows.length} change${rows.length > 1 ? 's' : ''} written down). The page updates in about a minute.`, 'ok');
        if (typeof markNoted === 'function') markNoted(d0.id);
      } catch (e) { console.error(e); setState('Could not save (' + e.message + '). Your changes are still here; try Save again.', 'bad'); }
    };
    window.addEventListener('beforeunload', ev => { if (dirty && $('#eStage')) { ev.preventDefault(); ev.returnValue = ''; } });
    draw(); bandSelect(); panel(); words();
  };
  window.studioDownload = download;
})();
