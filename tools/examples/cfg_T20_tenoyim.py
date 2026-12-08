import sys; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'remake')); from tng import stack
D = os.environ.get('WORK', 'work/T20_tenoyim')   # work folder: put background.jpg here
CX = 668; HW = 480; HMAX = 186; HMIN = 158; MEASURE = 'תנאים'
SHAPE = ('rect', 402, 290, 935, 1115)
CARD_W = 640
GIN_VIS = 14
BLOCK = [(0, 150, 395, 1320), (800, 60, 1080, 340), (800, 1036, 1080, 1360), (640, 1165, 1080, 1360)]   # tray + napkin, sprigs at the two right corners
B = ('David Libre Medium', 'David Libre Bold')
PAIR = {'P1': ('Lulav CLM',) + B + ('MZ Narrow 03',),     # brush thick-thin headline (his main tenoyim type) + heavy narrow names (MAIN, L115; T19 led with heavy block + FRL names)
        'P2': ('MZ Mix 060',) + B + ('Frank Ruhl Libre Black',),   # heavy modern block headline + heavy serif names
        'P3': ('MZ Sefer 09',) + B + ('MZ Narrow 03',),     # heavy sefer headline + heavy narrow names
        'P4': ('MZ Light 05',) + B + ('MZ Narrow 03',),     # light headline + heavy narrow names
        'P5': ('MZ Light 17',) + B + ('MZ Narrow 07',),     # thin headline + heavy narrow names
        'P6': ('MZ Mix 051',) + B + ('MZ Narrow 07',)}      # tall sefer headline + heavy narrow names
EXTRA_FONTS = []
COLORS = dict(head='#4a5146', acc='#3e443b', ink='#3e443b')   # deep sage-grey from the napkin: one hue
NAME = {'Lulav CLM': 64, 'MZ Mix 060': 70}
def LINES(p, hs, C):
    L = stack(p[:3], hs, C, 341, (1110 if hs < 170 else 1096), mid=(max(42, -(-26 * hs // 100)) if hs < 170 else 44), name=NAME.get(p[0], -(-40 * hs // 100)), fam=46, nf=p[3], gin=10, small_ratio=(0.5 if p[0] == 'Lulav CLM' else 0.58),
              drop=('small-6', 'small-4', 'small-8'), time_in_date=True, kallah_name=True, chassan='שמעון נ״י', kallah='חנה תחי׳',
              families='גרינפעלד ושטיין', hall='באולם ארמון חן')
    for l in L:
        if l['id'] in ('small-2', 'small-3'): l['size'] = 24
        if l['id'] in ('small-a', 'small-b', 'small-5'): l['size'] = 25
        if l['id'] == 'script-1' and l['font'] == 'Frank Ruhl Libre Black': l['size'] = 43
        if l['id'].startswith('english') and 'Ocean' in l['text']: l['text'] = l['text'].replace('1250 Ocean Ave', '1820 49th St')
    return L
