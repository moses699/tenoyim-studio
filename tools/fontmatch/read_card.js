// Read HIS card's text layer (RULES.md L136). Open https://ihopetoseeyou.com/card/<id> in the browser, wait for it to load,
// then run this in the page (javascript tool). It returns every line drawn over the card picture:
// [text, x-centre per-mille of card width, y-centre per-mille of card height, font-family, font-size per-mille of card WIDTH,
//  colour, weight]. Map to our 1080x1440 canvas: x = x/1000*1080, y = y/1000*1440, size = size/1000*1080
// (his cards are 1224x1584, a little wider than ours, so check the fit after building).
// Then raise any line that falls under our minimums (tools/check_text.py MIN: small 22, big 32, day/hall 42, english 27).
(async () => {
  await new Promise(r => setTimeout(r, 2500));
  const img = [...document.querySelectorAll('img')].find(i => /watermarked-bg/.test(i.src));
  if (!img) return 'card picture not found - wait for the page and run again';
  const R = img.getBoundingClientRect(), out = [];
  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); let n;
  while ((n = w.nextNode())) {
    const t = n.textContent.trim(); if (!t) continue;
    const el = n.parentElement, r = el.getBoundingClientRect();
    if (r.width > 0 && r.left >= R.left - 2 && r.right <= R.right + 2 && r.top >= R.top - 2 && r.bottom <= R.bottom + 2) {
      const cs = getComputedStyle(el);
      out.push([t, Math.round((r.left + r.width / 2 - R.left) / R.width * 1000), Math.round((r.top + r.height / 2 - R.top) / R.height * 1000),
                cs.fontFamily.split(',')[0], +(parseFloat(cs.fontSize) / R.width * 1000).toFixed(1), cs.color, cs.fontWeight]);
    }
  }
  return JSON.stringify({ card: img.src.split('/').pop(), w: img.naturalWidth, h: img.naturalHeight, lines: out });
})();

// HIS FONT SAMPLE for tools/fontmatch (his fonts are loaded in his page). Change the font name and text, run, and the tool
// saves the long answer to a file; decode the PNG from it (see tools/fontmatch/README.md). Never commit his samples.
// (async () => { await document.fonts.ready; const c = document.createElement('canvas'); c.width = 1400; c.height = 260;
//   const x = c.getContext('2d'); x.fillStyle = '#fff'; x.fillRect(0, 0, 1400, 260); x.fillStyle = '#000'; x.direction = 'rtl';
//   x.textAlign = 'center'; x.textBaseline = 'middle'; x.font = '160px LiaSgula'; x.fillText('שמחת תנאים', 700, 130);
//   return 'IMGDATA:' + c.toDataURL('image/png'); })();
