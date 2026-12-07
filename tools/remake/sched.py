"""bavarfen SCHEDULE card (his ss- cards): 'שבת באווארפן' one line, chassan, parsha, candle time, TWO columns of events
(label small accent, place bold, time), motzei Shabbos, family. Column lines carry col=True (centred in their column, L43 ok)."""
EV_R = [('קבלת שבת', 'בביהמ״ד בית יוסף', '4:15'), ('סעודת ליל שבת', 'בבית ההורים', '8:00'), ('טיש', 'בביהמ״ד בית יוסף', '10:30')]
EV_L = [('שחרית', 'בביהמ״ד בית יוסף', '9:00'), ('קידושא רבה', 'אולם בית יוסף', '12:00'), ('סעודה שלישית', 'בבית ההורים', '3:30')]
def stack(p, hs, C, top, bottom, cx, colw, place=32, lab=25):
    hf, reg, bold = p
    H = bottom - top; f = lambda r: round(top + r * H)
    s = lambda i, t, y, sz=26, x=None, **k: dict(id=i, role='small', text=t, font=reg, size=sz, color=C['ink'], y=y, **({'x': x} if x else {}), **k)
    out = [
        s('small-1', 'בס״ד', f(0.0), 22),
        dict(id='headline', role='headline', text='שבת באווארפן', font=hf, size=hs, color=C['head'], y=f(0.07), line_height=0.95),
        s('small-2', 'של בננו החתן יוסף נ״י', f(0.165), 28),
        dict(id='big-1', role='big', text='שבת קודש פרשת מקץ', font=bold, size=44, color=C['head'], y=f(0.225)),
        s('small-3', 'ב׳ טבת תשפ״ז', f(0.225) + 44, 25),
        dict(id='english-1', role='english', text='Shabbos, December 12, 2026', font='David Libre Medium', size=27, color=C['ink'], y=f(0.225) + 80, dir='ltr'),
        s('small-4', 'הדלקת נרות ⁦4:12⁩', f(0.225) + 118, 25),
    ]
    y0 = f(0.43); step = round(H * 0.155)
    for side, ev, x in (('r', EV_R, cx + colw // 2), ('l', EV_L, cx - colw // 2)):
        for k, (a, b, t) in enumerate(ev):
            y = y0 + k * step
            out += [s(f'ev{side}{k}-a', a, y, lab, x=x, col=True),
                    dict(id=f'ev{side}{k}-b', role='small', text=b, font=bold, size=place, color=C['ink'], y=y + 36, x=x, col=True),
                    s(f'ev{side}{k}-c', '⁦' + t + '⁩', y + 72, 26, x=x, col=True)]
    out += [s('small-5', 'מוצאי שבת קודש ⁦5:20⁩', f(0.905), 25),
            dict(id='script-1', role='script', text='משה כהן וב״ב', font=hf, size=50, color=C['head'], y=f(0.965))]
    return out
