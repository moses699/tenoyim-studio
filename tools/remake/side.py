"""Two-block layout (L126, his bfc-008): a TOP block centred on the card, and a SIDE block (script label + heavy name + small
lines) centred in the free column beside the hero. No 'grp' keys, so build.py does not reflow; positions are computed here."""
def _h(l, nf):
    n = l['text'].count('\n') + 1
    f = 0.80 if l['role'] == 'headline' else (1.05 if l['font'] == nf else 0.95)
    return round(l['size'] * (f + (n - 1) * l.get('line_height', 1.0)))
def stack_block(lines, nf, x, top, bottom, gin=12, gap=None, align='center'):
    """lines: list of groups (lists of line dicts). Groups spaced evenly to fill top..bottom (or by 'gap')."""
    gh = [sum(_h(l, nf) for l in g) + gin * (len(g) - 1) for g in lines]
    free = (bottom - top) - sum(gh)
    g_gap = gap if gap is not None else free / max(1, len(lines) - 1)
    if gap is not None: top = top + (free - g_gap * (len(lines) - 1)) / 2
    y = top; out = []
    for g, H in zip(lines, gh):
        yy = y
        for l in g:
            l['x'] = x; l['y'] = round(yy + _h(l, nf) / 2); yy += _h(l, nf) + gin; out.append(l)
        y += H + g_gap
    return out


def place_his(lines, his_cy, top, bottom, his_top=None, his_bottom=None):
    """L137: put our lines at HIS vertical rhythm. his_cy[i] = his centre y (any unit, e.g. from read_card.js) of lines[i]
    (a flat list in reading order). His first..last centres are mapped linearly onto top..bottom (our px). No 'grp' keys
    are set, so build.py keeps these positions (it still reports overlaps)."""
    a = his_top if his_top is not None else min(his_cy)
    b = his_bottom if his_bottom is not None else max(his_cy)
    k = (bottom - top) / float(b - a)
    for l, cy in zip(lines, his_cy):
        l['y'] = round(top + (cy - a) * k)
    return lines
