// Read a SIMCHACARD card's text layer (simchacard.com/card/<id>), like read_card.js does for ihopetoseeyou (RULES L136, L148).
// Their card is a picture with an SVG on top; every line is an SVG <text>. Open the card page in the browser, wait, run this.
// Returns [text, x-centre per-mille of card width, y-centre per-mille of card height, font-family, font-size per-mille of card
// WIDTH, fill colour]. Map to our 1080x1440: x*1.08, y*1.44, size*1.08. Their cards are 2550x3300 (8.5x11 in) - a little
// shorter than ours (3:4), so check the fit after building. Never copy their picture into the repo.
(async () => {
  await new Promise(r => setTimeout(r, 4000));
  const svg = [...document.querySelectorAll('svg')].find(s => s.getBoundingClientRect().width > 250);
  if (!svg) return 'card not found - wait for the page and run again';
  const R = svg.getBoundingClientRect();
  const out = [...svg.querySelectorAll('text')].map(t => {
    const r = t.getBoundingClientRect(), cs = getComputedStyle(t);
    return [t.textContent.trim(), Math.round((r.left + r.width / 2 - R.left) / R.width * 1000), Math.round((r.top + r.height / 2 - R.top) / R.height * 1000),
            (t.getAttribute('font-family') || cs.fontFamily).split(',')[0], +(parseFloat(cs.fontSize) / R.width * 1000).toFixed(1), t.getAttribute('fill') || cs.fill];
  }).sort((a, b) => a[2] - b[2]);
  return JSON.stringify({ card: location.pathname, lines: out });
})();
