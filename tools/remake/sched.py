"""BAVARFEN SCHEDULE stack (his ss-002..008: 'שבת באווארפן' on top, the chassan, the parsha + candle time, then TWO columns of
events - Friday night on the right, Shabbos day on the left - each a gold label, the place bold, the time; motzei; the family).
Rows of the two columns share a 'row' key so buildr moves them together."""
def stack(p, hs, C, top, bottom, cx, colgap, mid=46, name=52, fam=46, nf=None, gin=8, small_ratio=0.64,
          head_text='אויפרוף', small_word='שבת', chassan='שמואל נ״י', family='יצחק לוי וב״ב',
          right=(('קבלת שבת', 'בביהמ״ד אהל משה', '4:15'), ('סעודת ליל שבת', 'בבית ההורים', '7:30'), ('טיש', 'בביהמ״ד אהל משה', '10:00')),
          left=(('שחרית', 'בביהמ״ד אהל משה', '9:00'), ('קידושא רבא', 'אולם אהל משה', '12:00'), ('סעודה שלישית', 'בבית ההורים', '3:30')),
          place=30, label=24, tsize=24):
    hf, reg, bold = p
    nf = nf or bold
    L = lambda i, t, f, sz, colr, role='small', **k: dict(id=i, role=role, text=t, font=f, size=sz, color=colr, **k)
    rows = []
    for i, ((ra, rb, rc), (la, lb, lc)) in enumerate(zip(right, left)):
        xr, xl = cx + colgap, cx - colgap
        for part, (rt, lt, f, sz, col) in enumerate(((f'{ra}  \u2066{rc}\u2069', f'{la}  \u2066{lc}\u2069', reg, label, C['head']), (rb, lb, bold, place, C['ink']))):
            k = 'ab'[part]
            rows += [L(f'evr{i}-{k}', rt, f, sz, col, x=xr, row=f'{i}{k}', col='r'), L(f'evl{i}-{k}', lt, f, sz, col, x=xl, row=f'{i}{k}', col='l')]
    groups = [
        [L('big-0', small_word, hf, round(small_ratio * hs), C['head'], 'script'),
         L('headline', head_text, hf, hs, C['head'], 'headline', line_height=0.95)],
        [L('name-1', 'של החתן ' + chassan, nf, name, C['head'], 'big', letter_spacing=0)],
        [L('big-1', 'שבת קודש פרשת מקץ', bold, mid, C['ink'], 'big'),
         L('small-6', 'ב׳ טבת תשפ״ז  ·  הדלקת נרות \u20664:12\u2069  ·  מוצש״ק \u20665:20\u2069', reg, 25, C['ink']),
         L('english-1', 'Shabbos, December 12, 2026', reg, 27, C['ink'], 'english', dir='ltr')],
        rows,
        [L('script-1', family, nf, fam, C['head'], 'script', letter_spacing=0)]]
    def h(l):
        if l['role'] == 'headline': return round(l['size'] * 0.8)
        return round(l['size'] * (1.12 if l['font'] == nf else 0.98))
    out = []; y = top
    for gi, g in enumerate(groups):
        seen = set()
        for l in g:
            l['grp'] = gi
            if l.get('row') in seen: l['y'] = out[-1]['y']; out.append(l); continue
            if l.get('row') is not None: seen.add(l['row'])
            l['y'] = round(y + h(l) / 2); y += h(l) + gin; out.append(l)
        y += 16
    stack.gap = 0
    return out
