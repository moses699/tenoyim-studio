"""bavarfen SCHEDULE card (his ss- cards): 'שבת באווארפן' one line, chassan (mid size), parsha, candle time, TWO columns of
events (label, place bold, time), motzei Shabbos, family. Column lines carry col=True (centred in their column, L43 ok)."""
EV_R = [('קבלת שבת', 'בביהמ״ד בית יוסף', '4:15'), ('סעודת ליל שבת', 'בבית ההורים', '8:00'), ('טיש', 'בביהמ״ד בית יוסף', '10:30')]
EV_L = [('שחרית', 'בביהמ״ד בית יוסף', '9:00'), ('קידושא רבה', 'אולם בית יוסף', '12:00'), ('סעודה שלישית', 'בבית ההורים', '3:30')]
def stack(p, hs, C, top, bottom, cx, colw, place=32, lab=25, nf=None):
    hf, reg, bold = p; nf = nf or bold
    H = bottom - top; f = lambda r: round(top + r * H)
    s = lambda i, t, y, sz=26, x=None, **k: dict(id=i, role='small', text=t, font=reg, size=sz, color=C['ink'], y=y, **({'x': x} if x else {}), **k)
    hy = f(0.0) + 34 + round(hs * 0.5); s2 = hy + round(hs * 0.5) + 24; nm = s2 + 46; b1 = nm + 62
    out = [
        s('small-1', 'בס״ד', f(0.0), 22),
        dict(id='headline', role='headline', text='שבת באווארפן', font=hf, size=hs, color=C['head'], y=hy, line_height=0.95),
        s('small-2', 'של בננו החתן', s2, 26),
        dict(id='name-1', role='big', text='יוסף נ״י', font=nf, size=46, color=C['head'], y=nm),
        dict(id='big-1', role='big', text='שבת קודש פרשת מקץ', font=bold, size=42, color=C['ink'], y=b1),
        s('small-3', 'ב׳ טבת תשפ״ז  ·  הדלקת נרות \u20664:12\u2069', b1 + 44, 25),
        dict(id='english-1', role='english', text='Shabbos, December 12, 2026', font='David Libre Medium', size=27, color=C['ink'], y=b1 + 82, dir='ltr'),
    ]
    y0 = max(f(0.47), b1 + 150); step = round((f(0.85) - 96 - y0) / 2)
    for side, ev, x in (('r', EV_R, cx + colw // 2), ('l', EV_L, cx - colw // 2)):
        for k, (a, b, t) in enumerate(ev):
            y = y0 + k * step
            out += [s(f'ev{side}{k}-a', a, y, lab, x=x, col=True),
                    dict(id=f'ev{side}{k}-b', role='small', text=b, font=bold, size=place, color=C['ink'], y=y + 36, x=x, col=True),
                    s(f'ev{side}{k}-c', '⁦' + t + '⁩', y + 72, 26, x=x, col=True)]
    out += [s('small-5', 'מוצאי שבת קודש ⁦5:20⁩', f(0.90), 25),
            dict(id='script-1', role='script', text='משה כהן וב״ב', font=nf, size=48, color=C['head'], y=f(0.96))]
    return out
