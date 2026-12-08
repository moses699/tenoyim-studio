import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'remake')); from tng import stack
D = os.environ.get('WORK', 'work/T19_tenoyim')   # work folder: put background.jpg here
CX = 683; HW = 500; HMAX = 198; HMIN = 158; MEASURE = 'תנאים'
SHAPE = ('rect', 411, 245, 955, 1106)
CARD_W = 645
GIN_VIS = 14
BLOCK = [(0, 450, 345, 1440), (600, 1180, 1080, 1440)]    # the vase of buds left; the brass stand + lying buds below the card
B = ('David Libre Medium', 'David Libre Bold')
PAIR = {'P1': ('MZ Mix 063',) + B + ('Frank Ruhl Libre Black',),   # heavy display headline + heavy serif names (MAIN, L115, L16)
        'P2': ('MZ Light 05',) + B + ('MZ Narrow 03',),     # regular-weight headline + heavy narrow names
        'P3': ('MZ Sefer 09',) + B + ('MZ Narrow 03',),     # heavy sefer headline + heavy narrow names
        'P4': ('MZ Mix 051',) + B + ('MZ Narrow 07',),      # tall sefer headline + heavy narrow names
        'P5': ('Lulav CLM',) + B + ('MZ Narrow 07',),       # brush thick-thin headline (his most common type) + heavy narrow names
        'P6': ('MZ Light 17',) + B + ('MZ Narrow 07',)}     # thin headline + heavy narrow names
EXTRA_FONTS = []
COLORS = dict(head='#5b3940', acc='#4a2e34', ink='#4a2e34')   # dusty plum-rose from the peony buds: one hue
NAME = {'MZ Mix 063': 68, 'Lulav CLM': 67, 'MZ Mix 051': 66}
def LINES(p, hs, C):
    L = stack(p[:3], hs, C, 250, 1100, mid=48, name=NAME.get(p[0], -(-34 * hs // 100)), fam=48, nf=p[3], gin=10, small_ratio=0.58, drop=('small-6', 'small-4'),
                 time_in_date=True, kallah_name=True, chassan='שמואל נ״י', kallah='רבקה תחי׳', families='הורוויץ ולנדאו', hall='באולם שערי שמחה')
    for l in L:
        if l['id'].startswith('english') and 'Ocean' in l['text']: l['text'] = l['text'].replace('1250 Ocean Ave', '5300 13th Ave')
    return L
