"""SHEVA BRACHOS stack with real GROUPS (S5): בס"ד + invite, 'שבע' small over a big 'ברכות' (T9), in honour of the chassan and
kallah (names in a second face nf, L90.3), the day + date + time, the place, the hosts. One hue (C1)."""
def stack(p, hs, C, top, bottom, mid=50, name=56, host=50, nf=None, gin=10, small_ratio=0.55, drop=(), compact_names=False):
    hf, reg, bold = p
    nf = nf or bold
    L = lambda i, t, f, sz, col, role='small', **k: dict(id=i, role=role, text=t, font=f, size=sz, color=col, **k)
    groups = [
        [L('small-1', 'בס״ד', reg, 26, C['ink']),
         L('small-2', 'הננו מתכבדים להזמינכם להשתתף בסעודת', reg, 28, C['ink'])],
        [L('script-0', 'שבע', hf, round(small_ratio * hs), C['head'], 'script'),
         L('headline', 'ברכות', hf, hs, C['head'], 'headline', line_height=0.95)],
        ([L('small-3', 'לכבוד החתן והכלה', reg, 27, C['ink']),
          L('name-1', 'יוסף נ״י  ומרים תחי׳', nf, name, C['head'], 'big', letter_spacing=0)] if compact_names else
         [L('small-3', 'לכבוד החתן', reg, 27, C['ink']),
          L('name-1', 'יוסף נ״י', nf, name, C['head'], 'big', letter_spacing=0),
          L('small-4', 'והכלה', reg, 27, C['ink']),
          L('name-2', 'מרים תחי׳', nf, name, C['head'], 'big', letter_spacing=0)]),
        [L('big-1', 'ביום ה׳ פרשת ויגש', bold, mid, C['ink'], 'big'),
         L('small-5', 'ז׳ טבת תשפ״ז  ·  בשעה 8:00 בערב', reg, 28, C['ink']),
         L('english-1', 'Thursday, December 17, 2026', reg, 28, C['ink'], 'english', dir='ltr')],
        [L('big-2', 'במעון משפחת שטרן', bold, mid, C['acc'], 'big'),
         L('english-2', '1250 Ocean Ave | Brooklyn, NY', reg, 28, C['ink'], 'english', dir='ltr')],
        [L('small-6', 'המזמינים', reg, 26, C['ink']),
         L('script-1', 'משה כהן וב״ב', nf, host, C['head'], 'script', letter_spacing=0)]]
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
