"""WEDDING stack with real GROUPS (S5, L89.3): lines close inside a group, the free room shared evenly BETWEEN groups.
T9: thin/brush 'שמחת' (its own face sf) over a heavy 'חתונה'. Name in a second face nf (L90.3). One hue (C1)."""
def stack(p, hs, C, top, bottom, mid=54, name=70, nf=None, gin=10, small_ratio=0.5, drop=(), name_lines=1):
    hf, sf, reg, bold = p
    nf = nf or bold
    L = lambda i, t, f, sz, col, role='small', **k: dict(id=i, role=role, text=t, font=f, size=sz, color=col, **k)
    groups = [
        [L('small-1', 'ברוב שבח והודיה להשי״ת', reg, 27, C['ink']),
         L('small-2', 'וויל איך דיר פערזענליך איינלאדענען צו מיין', reg, 28, C['ink'])],
        [L('script-0', 'שמחת', sf, round(small_ratio * hs), C['head'], 'script'),
         L('headline', 'חתונה', hf, hs, C['head'], 'headline', line_height=0.95)],
        [L('small-3', 'וואס וועט פארקומען בשעטו״מ', reg, 28, C['ink']),
         L('big-1', 'דינסטאג נאכט', bold, mid, C['ink'], 'big'),
         L('small-4', 'ה׳ טבת תשפ״ז לפ״ק', reg, 28, C['ink'])],
        [L('big-2', 'אולם ארמון', bold, mid, C['acc'], 'big'),
         L('english-1', '1250 Ocean Ave, Brooklyn NY', reg, 28, C['ink'], 'english', dir='ltr')],
        [L('small-5', 'החתן', reg, 27, C['ink']),
         *([L('script-1', 'יוסף יצחק כהן', nf, name, C['head'], 'script', letter_spacing=0)] if name_lines == 1 else
           [L('script-1', 'יוסף יצחק', nf, name, C['head'], 'script', letter_spacing=0), L('script-2', 'כהן', nf, name, C['head'], 'script', letter_spacing=0)])]]
    groups = [[l for l in g if l['id'] not in drop] for g in groups]
    def h(l):
        if l['role'] == 'headline': return round(l['size'] * 0.8)
        return round(l['size'] * (1.12 if l['font'] in (nf, sf) else 0.98))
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
