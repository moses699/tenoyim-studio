"""bavarfen CHUSEN stack (his bfc cards): the chassan invites, one big word 'באווארפן', Shabbos, shul, times, chassan name."""
def stack(p, hs, C, top, bottom, mid=None, name=None, nf=None, lh=0.95):
    hf, reg, bold = p
    M = mid or max(44, min(66, round(0.29 * hs))); N = name or M; nf = nf or hf
    H = bottom - top; f = lambda r: round(top + r * H)
    s = lambda i, t, y, sz=26: dict(id=i, role='small', text=t, font=reg, size=sz, color=C['ink'], y=y)
    return [
        s('small-1', 'בעזרת השם יתברך', f(0.0), 22),
        s('small-2', 'איך וויל דיר העפליך איינלאדענען צו מיין', f(0.0) + 40),
        dict(id='headline', role='headline', text='באווארפן', font=hf, size=hs, color=C['head'], y=f(0.17), line_height=lh),
        s('small-3', 'בשעה טובה ומוצלחת', f(0.29)),
        dict(id='big-1', role='big', text='שבת קודש פרשת מקץ', font=bold, size=M, color=C['ink'], y=f(0.38)),
        s('small-4', 'ב׳ טבת תשפ״ז', f(0.38) + round(M * 0.5) + 22),
        dict(id='english-0', role='english', text='Shabbos, December 12, 2026', font='David Libre Medium', size=27, color=C['ink'], y=f(0.38) + round(M * 0.5) + 58, dir='ltr'),
        dict(id='big-2', role='big', text='בביהמ״ד בית יוסף', font=bold, size=M, color=C['acc'], y=f(0.58)),
        dict(id='english-1', role='english', text='1250 Ocean Ave  |  Brooklyn, NY', font='David Libre Medium', size=27, color=C['ink'], y=f(0.58) + round(M * 0.55) + 28, dir='ltr'),
        s('small-5', 'שחרית בשעה ⁦9:00⁩  ·  קידושא רבא אחר התפילה', f(0.58) + round(M * 0.55) + 76),
        s('small-6', 'החתן', f(0.80), 24),
        dict(id='script-1', role='script', text='יוסף', font=nf, size=N, color=C['head'], y=f(0.80) + 20 + round(N * 0.7)),
        dict(id='script-2', role='script', text='כהן', font=nf, size=N, color=C['head'], y=f(0.80) + 20 + round(N * 1.9)),
    ]
