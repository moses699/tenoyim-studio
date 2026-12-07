"""CHANUKAH stack with real GROUPS (S5): his ch-030 order - בס"ד + invite, 'מסיבת' small over a big 'חנוכה' (T9),
the night + date + lighting time, the place, the hosts. Hosts in a second face nf (L90.3). One hue (C1)."""
def stack(p, hs, C, top, bottom, mid=50, name=56, nf=None, gin=10, small_ratio=0.55, drop=(), split_invite=False):
    hf, reg, bold = p
    nf = nf or bold
    L = lambda i, t, f, sz, col, role='small', **k: dict(id=i, role=role, text=t, font=f, size=sz, color=col, **k)
    groups = [
        [L('small-1', 'בס״ד', reg, 30, C['ink']),
         *([L('small-2', 'הננו מתכבדים להזמין', reg, 31, C['ink']), L('small-2b', 'את כל המשפחה והידידים', reg, 31, C['ink'])] if split_invite else
           [L('small-2', 'הננו מתכבדים להזמין את כל המשפחה והידידים', reg, 31, C['ink'])])],
        [L('script-0', 'מסיבת', hf, round(small_ratio * hs), C['head'], 'script'),
         L('headline', 'חנוכה', hf, hs, C['head'], 'headline', line_height=0.95)],
        [L('small-0', 'שתתקיים אי״ה', reg, 30, C['ink']),
         L('big-1', 'ליל ז׳ דחנוכה', bold, mid, C['ink'], 'big'),
         L('small-3', 'אחר הדלקת נרות  ·  בשעה 6:30 בערב', reg, 31, C['ink']),
         L('english-1', 'Thursday, December 10, 2026', reg, 31, C['ink'], 'english', dir='ltr')],
        [L('big-2', 'במעונינו', bold, mid, C['acc'], 'big'),
         L('english-2', '1250 Ocean Ave | Brooklyn, NY', reg, 31, C['ink'], 'english', dir='ltr')],
        [L('small-4', 'ידידיכם', reg, 30, C['ink']),
         L('script-1', 'משפחת כהן', nf, name, C['head'], 'script', letter_spacing=0)]]
    groups = [[l for l in g if l['id'] not in drop] for g in groups]
    def h(l):
        if l['role'] == 'headline': return round(l['size'] * 0.8)
        return round(l['size'] * (1.12 if l['font'] == nf else 0.98))
    gh = [sum(h(l) for l in g) + gin * (len(g) - 1) for g in groups]
    gap = ((bottom - top) - sum(gh)) / (len(groups) - 1)
    y = top; out = []
    for gi, (g, H) in enumerate(zip(groups, gh)):
        yy = y
        for l in g:
            l['grp'] = gi
            l['y'] = round(yy + h(l) / 2); yy += h(l) + gin; out.append(l)
        y += H + gap
    stack.gap = round(gap)
    return out
