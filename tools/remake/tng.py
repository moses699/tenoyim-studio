"""TENOYIM stack with real GROUPS (S5): his order (D1/tenoyim study) - opening, the couple, 'שמחת' small over a big 'תנאים' (T9),
day + date, hall + time, the families. Names in a second face nf (L90.3). One hue (C1). Free room shared between groups."""
def stack(p, hs, C, top, bottom, mid=48, name=62, fam=54, nf=None, gin=10, small_ratio=0.45, drop=(), widths=None, time_in_date=False, kallah_name=False, chassan='יוסף נ״י', kallah='מרים תחי׳', families='כהן ושטערן', hall='באולם ארמון', mechuten='דוד שטערן'):
    hf, reg, bold = p
    nf = nf or bold
    L = lambda i, t, f, sz, col, role='small', **k: dict(id=i, role=role, text=t, font=f, size=sz, color=col, **k)
    groups = [
        [L('small-2', 'בשבח והודיה להשי״ת הננו מתכבדים', reg, 26, C['ink']),
         L('small-3', 'להזמין את קרובינו ומכירינו להשתתף', reg, 26, C['ink'])],
        [L('small-a', 'בשמחת אירוסי בננו החתן', reg, 27, C['ink']),
         L('name-1', chassan, nf, name, C['head'], 'big', letter_spacing=0),
         *([L('small-b', 'עב״ג הכלה', reg, 27, C['ink']), L('name-2', kallah, nf, name, C['head'], 'big', letter_spacing=0)] if kallah_name else
           [L('big-2', 'עב״ג הכלה ' + kallah, bold, 36, C['ink'], 'big')]),
         L('small-c', 'בת מחותנינו מו״ה ' + mechuten + ' הי״ו', reg, 27, C['ink'])],   # L118: the other side's father; drop=('small-c',) leaves it out
        [L('script-0', 'שמחת', hf, round(small_ratio * hs), C['head'], 'script'),
         L('headline', 'תנאים', hf, hs, C['head'], 'headline', line_height=0.95)],
        [L('small-4', 'שתתקיים אי״ה בשעה טובה ומוצלחת', reg, 26, C['ink']),
         L('big-3', 'ביום ה׳ פרשת וישב', bold, mid, C['ink'], 'big'),
         L('small-5', 'כ״ג כסלו תשפ״ז  ·  בשעה 8:30 בערב' if time_in_date else 'כ״ג כסלו תשפ״ז', reg, 27, C['ink']),
         L('english-1', 'Thursday, December 3, 2026', reg, 27, C['ink'], 'english', dir='ltr')],
        [L('big-4', hall, bold, mid, C['acc'], 'big'),
         L('english-2', '1250 Ocean Ave | Brooklyn, NY', reg, 27, C['ink'], 'english', dir='ltr'),
         L('small-6', 'בשעה 8:30 בערב', reg, 26, C['ink'])],
        [L('small-8', 'משפחות', reg, 25, C['ink']),
         L('script-1', families, nf, fam, C['head'], 'script', letter_spacing=0)]]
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
