"""wedding text stack (his order) for a card panel: top..bottom, centre CX. Used by cfg files."""
def stack(p, hs, C, top, bottom, mid=None, lh=0.95, name=62):
    hf, reg, bold = p
    M = mid or max(44, min(66, round(0.29 * hs)))   # S1: mid lines about 0.30 of the headline
    H = bottom - top
    f = lambda r: round(top + r * H)
    return [
        dict(id='small-1', role='small', text='ברוב שבח והודיה להשי״ת', font=reg, size=25, color=C['ink'], y=f(0.03)),
        dict(id='small-2', role='small', text='וויל איך דיר פערזענליך איינלאדענען צו מיין', font=reg, size=25, color=C['ink'], y=f(0.03) + 37),
        dict(id='script-0', role='script', text='שמחת', font=hf, size=round(hs * 0.5), color=C['head'], y=f(0.175), line_height=lh),
        dict(id='headline', role='headline', text='חתונה', font=hf, size=hs, color=C['head'], y=f(0.33), line_height=lh),
        dict(id='small-3', role='small', text='וואס וועט פארקומען בשעטו״מ', font=reg, size=26, color=C['ink'], y=f(0.48)),
        dict(id='big-1', role='big', text='דינסטאג נאכט', font=bold, size=M, color=C['ink'], y=f(0.48) + 55),
        dict(id='small-4', role='small', text='ה׳ טבת תשפ״ז לפ״ק', font=reg, size=26, color=C['ink'], y=f(0.48) + 106),
        dict(id='big-2', role='big', text='אולם ארמון', font=bold, size=M, color=C['acc'], y=f(0.66)),
        dict(id='english-1', role='english', text='1250 Ocean Ave, Brooklyn NY', font=reg, size=28, color=C['ink'], y=f(0.66) + round(M * 0.55) + 26, dir='ltr'),
        dict(id='small-5', role='small', text='החתן', font=reg, size=25, color=C['ink'], y=f(0.80)),
        dict(id='script-1', role='script', text='יוסף יצחק', font=hf, size=name, color=C['head'], y=f(0.80) + 66),
        dict(id='script-2', role='script', text='כהן', font=hf, size=name, color=C['head'], y=f(0.80) + 66 + round(name * 1.22)),
    ]
