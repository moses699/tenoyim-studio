"""bavarfen MECHITEN stack (his order, study 06b): parents invite, 'שבת / אויפרוף' 2 lines, chassan, Shabbos, shul, kiddush, family."""
def stack(p, hs, C, top, bottom, mid=None, lh=0.92, name=56, fam=50, nf=None, eng='David Libre Medium', head_text='שבת\nאויפרוף', short=False):
    hf, reg, bold = p
    M = mid or max(44, min(66, round(0.29 * hs)))   # S1: mid lines about 0.30 of the headline
    nf = nf or hf
    H = bottom - top
    f = lambda r: round(top + r * H)
    s = lambda i, t, y, sz=26: dict(id=i, role='small', text=t, font=reg, size=sz, color=C['ink'], y=y)
    hy = f(0.105) + round(hs * lh)          # centre of the 2-line headline block
    y0 = hy + round(hs * lh) + 40           # first line under it
    rest = bottom - y0
    g = lambda r: round(y0 + r * rest)
    out = [
        s('small-1', 'בס״ד', f(0.0), 22),
        s('small-2', 'הננו מתכבדים להזמין את קרובינו ומכירינו', f(0.0) + 36),
        s('small-3', 'להשתתף בשמחתינו', f(0.0) + 70),
        dict(id='headline', role='headline', text=head_text, font=hf, size=hs, color=C['head'], y=hy, line_height=lh),
        s('small-4', 'של בננו החתן', g(0.0)),
        dict(id='name-1', role='big', text='יוסף נ״י', font=nf, size=name, color=C['head'], y=g(0.0) + 50),
        s('small-5', 'לרגל נישואיו בשעטו״מ', g(0.0) + 100),
        dict(id='big-1', role='big', text='שבת קודש פרשת מקץ', font=bold, size=M, color=C['ink'], y=g(0.31)),
        s('small-6', 'ב׳ טבת תשפ״ז', g(0.31) + 44),
        dict(id='english-1', role='english', text='Shabbos, December 12, 2026', font=eng, size=27, color=C['ink'], y=g(0.31) + 80, dir='ltr'),
        dict(id='big-2', role='big', text='בביהמ״ד בית יוסף', font=bold, size=M, color=C['acc'], y=g(0.60)),
        dict(id='english-2', role='english', text='1250 Ocean Ave  |  Brooklyn, NY', font=eng, size=27, color=C['ink'], y=g(0.60) + 44, dir='ltr'),
        dict(id='big-3', role='small', text='קידושא רבה אחר התפילה', font=bold, size=36, color=C['ink'], y=g(0.60) + 92),
        s('small-7', 'המצפים לראותכם', g(0.885)),
        dict(id='script-1', role='script', text='משה כהן וב״ב', font=nf, size=fam, color=C['head'], y=g(0.885) + 52),
    ]
    if short:   # small card: drop the two tiny lines that carry least (בס״ד, המצפים) - L33 fewer lines, never smaller
        out = [L for L in out if L['id'] not in ('small-1', 'small-7')]
        for L in out:
            if L['id'] == 'script-1': L['y'] = g(0.90) + 20
    return out
