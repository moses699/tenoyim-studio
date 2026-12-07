"""bavarfen CHUSEN stack (his bfc cards): the chassan invites, one big word 'באווארפן', Shabbos, shul, times, chassan name.
Cascades from the real headline size; the free room is shared EVENLY between the groups (S4/S5)."""
def stack(p, hs, C, top, bottom, mid=None, name=None, nf=None, lh=0.95):
    hf, reg, bold = p
    M = mid or max(44, min(66, round(0.29 * hs))); N = name or M; nf = nf or hf
    s = lambda i, t, y, sz=26: dict(id=i, role='small', text=t, font=reg, size=sz, color=C['ink'], y=y)
    hy = top + 70 + round(hs * 0.5); s3 = hy + round(hs * 0.42) + 30
    name2 = bottom - round(N * 0.5); name1 = name2 - round(N * 1.15); hatan = name1 - round(N * 0.55) - 22
    gA, gB = M + 72, M + 90                         # heights of the Shabbos group and the shul group
    free = (hatan - 30) - (s3 + 20) - gA - gB; gap = max(18, free // 3)
    a = s3 + 20 + gap; b = a + gA + gap
    return [
        s('small-1', 'בעזרת השם יתברך', top, 22),
        s('small-2', 'איך וויל דיר העפליך איינלאדענען צו מיין', top + 38),
        dict(id='headline', role='headline', text='באווארפן', font=hf, size=hs, color=C['head'], y=hy, line_height=lh),
        s('small-3', 'בשעה טובה ומוצלחת', s3),
        dict(id='big-1', role='big', text='שבת קודש פרשת מקץ', font=bold, size=M, color=C['ink'], y=a + round(M * 0.5)),
        s('small-4', 'ב׳ טבת תשפ״ז', a + M + 20),
        dict(id='english-0', role='english', text='Shabbos, December 12, 2026', font='David Libre Medium', size=27, color=C['ink'], y=a + M + 56, dir='ltr'),
        dict(id='big-2', role='big', text='בביהמ״ד בית יוסף', font=bold, size=M, color=C['acc'], y=b + round(M * 0.5)),
        dict(id='english-1', role='english', text='1250 Ocean Ave  |  Brooklyn, NY', font='David Libre Medium', size=27, color=C['ink'], y=b + M + 22, dir='ltr'),
        s('small-5', 'שחרית בשעה ⁦9:00⁩  ·  קידושא רבה אחר התפילה', b + M + 64),
        s('small-6', 'החתן', hatan, 24),
        dict(id='script-1', role='script', text='יוסף', font=nf, size=N, color=C['head'], y=name1),
        dict(id='script-2', role='script', text='כהן', font=nf, size=N, color=C['head'], y=name2),
    ]
