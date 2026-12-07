"""bavarfen MECHITEN stack with real GROUPS (S5): lines inside a group sit close (gap IN), the free room is shared evenly
BETWEEN the groups, so the between-gap is 2-3x the inside gap. Checker lesson Dec 7 (B7: groups ran together)."""
ENG = 'David Libre Medium'
def stack(p, hs, C, top, bottom, mid=50, name=62, fam=56, nf=None, lh=0.92, head_text='שבת\nבאווארפן', gin=12, intro=True, small_word=None, x=None, small_ratio=0.6, drop=(), day=('שבת קודש פרשת מקץ', 'ב׳ טבת תשפ״ז'), chassan='יוסף נ״י', shul='בביהמ״ד בית יוסף', family='משה כהן וב״ב', kiddush_bold=True):
    hf, reg, bold = p
    nf = nf or bold
    L = lambda i, t, f, sz, col, role='small', **k: dict(id=i, role=role, text=t, font=f, size=sz, color=col, **k)
    hl = L('headline', head_text, hf, hs, C['head'], 'headline', line_height=lh)
    # T9: two headline words in two sizes - the small word about 0.6 of the big one, same face, sits just above it
    hg = [L('big-0', small_word, hf, round(small_ratio * hs), C['head'], 'big'), hl] if small_word else [hl]
    groups = []
    if intro:
        groups.append([L('small-2', 'הננו מתכבדים להזמין את קרובינו ומכירינו', reg, 26, C['ink']),
                       L('small-3', 'להשתתף בשמחתינו', reg, 26, C['ink'])])
    groups += [hg,
        [L('small-4', 'של בננו החתן', reg, 26, C['ink']),
         L('name-1', chassan, nf, name, C['head'], 'big', letter_spacing=0),
         L('small-5', 'לרגל נישואיו בשעטו״מ', reg, 26, C['ink'])],
        [*([L('small-7', day[2], reg, 28, C['ink'])] if len(day) > 2 else []),
         L('big-1', day[0], bold, mid, C['ink'], 'big'),
         L('small-6', day[1], reg, 28, C['ink']),
         L('english-1', 'Shabbos, December 12, 2026', ENG, 27, C['ink'], 'english', dir='ltr')],
        [L('big-2', shul, bold, mid, C['acc'], 'big'),
         L('english-2', '1250 Ocean Ave  |  Brooklyn, NY', ENG, 27, C['ink'], 'english', dir='ltr'),
         (L('big-3', 'קידושא רבא אחר התפילה', bold, 34, C['ink']) if kiddush_bold else L('small-9', 'קידושא רבא אחר התפילה', reg, 30, C['ink']))],
        [L('script-1', family, nf, fam, C['head'], 'script', letter_spacing=0)]]
    groups = [[l for l in g if l['id'] not in drop] for g in groups]
    def h(l, _g=gin):   # visual height of a line (Hebrew x-height boxes are about 0.8 of the size; headline counts its lines)
        n = l['text'].count('\n') + 1
        return round(l['size'] * ((0.92 if l['role'] == 'headline' and any(c in l['text'] for c in 'ףןץךק') else 0.8 if l['role'] == 'headline' else (1.12 if l['font'] == nf else 0.98)) + (n - 1) * l.get('line_height', 1.0)))
    gh = [sum(h(l) for l in g) + gin * (len(g) - 1) for g in groups]
    free = (bottom - top) - sum(gh); gap = free / (len(groups) - 1)
    y = top; out = []
    for gi, (g, H) in enumerate(zip(groups, gh)):
        yy = y
        for l in g:
            l['grp'] = gi
            l['y'] = round(yy + h(l) / 2); yy += h(l) + gin; out.append(l)
        y += H + gap
    if x is not None:
        for l in out: l['x'] = x
    stack.gap = round(gap); stack.gin = gin
    return out
