import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'remake')); from bavg import stack
D = os.environ.get('WORK', 'work/B16_bavarfen')   # work folder: put background.jpg here
CX = 378; HW = 470; HMAX = 226; HMIN = 158; MEASURE = 'אויפרוף'
SHAPE = ('rect', 95, 175, 662, 1105)
CARD_W = 667
BLOCK = [(716, 440, 1080, 1440), (0, 1185, 340, 1310)]
GIN_VIS = 12
B = ('David Libre Medium', 'David Libre Bold')
PAIR = {'P1': ('MZ Sefer 09',) + B + ('MZ Narrow 03',),     # heavy sefer headline + heavy narrow names
        'P2': ('MZ Narrow 08',) + B + ('MZ Narrow 03',),    # heavy narrow headline + heavy narrow names (his bfm-006)
        'P3': ('MZ Mix 057',) + B + ('MZ Narrow 07',),      # light narrow headline + heavy narrow names
        'P4': ('MZ Light 17',) + B + ('MZ Narrow 01',),     # thin light headline + heavy narrow names (L106.3)
        'P5': ('MZ Brush 05',) + B + ('MZ Narrow 07',),     # brush headline + heavy narrow names (his bfc brush cards, L110.4)
        'P6': ('MZ Mix 017',) + B + ('MZ Narrow 01',)}      # calligraphic sefer headline + heavy narrow names
EXTRA_FONTS = []
COLORS = dict(head='#4a2d1c', acc='#4a2d1c', ink='#3b2617')
NAME = {'MZ Mix 057': 84, 'MZ Tall 11': 86, 'MZ Narrow 08': 76}
def LINES(p, hs, C):
    L = stack(p[:3], hs, C, 188, 1098, mid=max(44, round(0.27 * hs)), name=NAME.get(p[0], round(0.42 * hs)), fam=44, gin=12, nf=p[3], head_text='אויפרוף', small_word='שבת',
              intro=False, small_ratio=0.65, drop=('small-5',), chassan='דוד נ״י', shul='בביהמ״ד אור תורה', family='יעקב ברגר וב״ב',
              day=('פרשת מקץ', 'ב׳ טבת תשפ״ז', 'שבת קודש'), kiddush_bold=False)
    for l in L:
        if l['id'] == 'english-2': l['text'] = '4710 18th Ave  |  Brooklyn, NY'
        if l['id'] == 'small-7': l['size'] = 30
    return L
