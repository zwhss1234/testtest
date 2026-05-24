"""
Generates UML robustness diagrams as PNG using Pillow.
Symbols: actor (stick figure), boundary (circle + I-bar),
         control (circle + arc-arrow), entity (circle + underline)
"""
from PIL import Image, ImageDraw, ImageFont
import math, os

ACTOR    = 'actor'
BOUNDARY = 'boundary'
CONTROL  = 'control'
ENTITY   = 'entity'

R  = 30   # circle radius for boundary/control/entity
RA = 14   # head radius for actor

C = {
    ACTOR:    ('#222222', '#ffffff'),
    BOUNDARY: ('#1555a0', '#d8eaff'),
    CONTROL:  ('#b36000', '#fff3cc'),
    ENTITY:   ('#2d7a2d', '#d8f0d8'),
}

def rgb(h):
    h = h.lstrip('#')
    return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))

def load_fonts():
    paths = [
        ("C:/Windows/Fonts/arial.ttf",   "C:/Windows/Fonts/arialbd.ttf"),
        ("C:/Windows/Fonts/calibri.ttf", "C:/Windows/Fonts/calibrib.ttf"),
    ]
    for reg, bold in paths:
        try:
            return (ImageFont.truetype(reg, 13),
                    ImageFont.truetype(reg, 10),
                    ImageFont.truetype(bold, 15))
        except OSError:
            pass
    d = ImageFont.load_default()
    return d, d, d

def text_w(font, s):
    bb = font.getbbox(s)
    return bb[2] - bb[0]

def draw_centered(draw, font, cx, y, text, color):
    for i, line in enumerate(str(text).split('\n')):
        w = text_w(font, line)
        draw.text((cx - w // 2, y + i * 16), line, fill=rgb(color), font=font)

def node_r(t):
    return RA if t == ACTOR else R

def edge_pt(cx1, cy1, cx2, cy2, r):
    dx, dy = cx2 - cx1, cy2 - cy1
    d = math.hypot(dx, dy) or 1
    return cx1 + r * dx / d, cy1 + r * dy / d

# ── node drawing ────────────────────────────────────────────────────────────

def draw_actor(draw, fn, cx, cy, label):
    sc, _ = C[ACTOR]
    c = rgb(sc)
    r = RA
    draw.ellipse([cx-r, cy-r, cx+r, cy+r], outline=c, width=2)
    draw.line([(cx, cy+r), (cx, cy+r+30)], fill=c, width=2)
    draw.line([(cx-18, cy+r+11), (cx+18, cy+r+11)], fill=c, width=2)
    draw.line([(cx, cy+r+30), (cx-14, cy+r+46)], fill=c, width=2)
    draw.line([(cx, cy+r+30), (cx+14, cy+r+46)], fill=c, width=2)
    draw_centered(draw, fn, cx, cy+r+52, label, sc)

def draw_boundary(draw, fn, cx, cy, label):
    sc, fc = C[BOUNDARY]
    c = rgb(sc)
    draw.ellipse([cx-R, cy-R, cx+R, cy+R], fill=rgb(fc), outline=c, width=2)
    bx = cx - R - 14
    draw.line([(bx, cy-18), (bx, cy+18)], fill=c, width=3)
    draw.line([(bx, cy), (cx-R, cy)], fill=c, width=2)
    draw_centered(draw, fn, cx, cy+R+9, label, sc)

def draw_control(draw, fn, cx, cy, label):
    sc, fc = C[CONTROL]
    c = rgb(sc)
    draw.ellipse([cx-R, cy-R, cx+R, cy+R], fill=rgb(fc), outline=c, width=2)
    ar = 12
    acy = cy - R - 5
    draw.arc([cx-ar, acy-ar, cx+ar, acy+ar], start=195, end=345, fill=c, width=2)
    ang = math.radians(195)
    ax, ay = cx + ar*math.cos(ang), acy + ar*math.sin(ang)
    draw.polygon([(int(ax), int(ay)),
                  (int(ax)+6, int(ay)-2),
                  (int(ax)+3, int(ay)+6)], fill=c)
    draw_centered(draw, fn, cx, cy+R+9, label, sc)

def draw_entity(draw, fn, cx, cy, label):
    sc, fc = C[ENTITY]
    c = rgb(sc)
    draw.ellipse([cx-R, cy-R, cx+R, cy+R], fill=rgb(fc), outline=c, width=2)
    draw.line([(cx-R, cy+R+6), (cx+R, cy+R+6)], fill=c, width=2)
    draw_centered(draw, fn, cx, cy+R+17, label, sc)

DRAW = {ACTOR: draw_actor, BOUNDARY: draw_boundary,
        CONTROL: draw_control, ENTITY: draw_entity}

# ── edge drawing ────────────────────────────────────────────────────────────

def arrowhead(draw, x1, y1, x2, y2, color, sz=9):
    a = math.atan2(y2-y1, x2-x1)
    for da in (0.65, -0.65):
        ex = x2 + sz * math.cos(a + math.pi + da)
        ey = y2 + sz * math.sin(a + math.pi + da)
        draw.line([(x2, y2), (ex, ey)], fill=color, width=2)

def draw_edge(draw, fs, nodes, fid, tid, lbl=''):
    n1, n2 = nodes[fid], nodes[tid]
    r1, r2 = node_r(n1['type']), node_r(n2['type'])
    p1 = edge_pt(n1['x'], n1['y'], n2['x'], n2['y'], r1 + 4)
    p2 = edge_pt(n2['x'], n2['y'], n1['x'], n1['y'], r2 + 4)
    lc = rgb('#999999')
    draw.line([p1, p2], fill=lc, width=1)
    arrowhead(draw, p1[0], p1[1], p2[0], p2[1], lc)

    if lbl:
        mx = (p1[0] + p2[0]) / 2
        my = (p1[1] + p2[1]) / 2
        dx = n2['y'] - n1['y']
        dy = -(n2['x'] - n1['x'])
        d  = math.hypot(dx, dy) or 1
        mx += 16 * dx / d;  my += 16 * dy / d
        w = text_w(fs, lbl)
        # white bg for readability
        draw.rectangle([mx - w//2 - 2, my - 8, mx + w//2 + 2, my + 5],
                       fill=(255, 255, 255))
        draw.text((mx - w//2, my - 7), lbl, fill=rgb('#444444'), font=fs)

# ── diagram generator ────────────────────────────────────────────────────────

def generate(title, w, h, nodes_list, edges, out_path):
    img  = Image.new('RGB', (w, h), (255, 255, 255))
    draw = ImageDraw.Draw(img)
    fn, fs, ft = load_fonts()

    draw.rectangle([1, 1, w-2, h-2], outline=rgb('#cccccc'), width=1)
    tw = text_w(ft, title)
    draw.text((w//2 - tw//2, 14), title, fill=rgb('#111111'), font=ft)

    nodes = {n['id']: n for n in nodes_list}

    for e in edges:
        draw_edge(draw, fs, nodes, e[0], e[1], e[2] if len(e) > 2 else '')
    for n in nodes_list:
        DRAW[n['type']](draw, fn, n['x'], n['y'], n['label'])

    img.save(out_path, 'PNG')
    print(f'  saved: {os.path.basename(out_path)}')


# ── diagram data ─────────────────────────────────────────────────────────────

OUT = os.path.join(os.path.dirname(__file__), 'robustness')
os.makedirs(OUT, exist_ok=True)

# ── UC1 – Login / Register ────────────────────────────────────────────────
generate(
    'UC1 – Σύνδεση / Εγγραφή Χρήστη', 1320, 680,
    [
        {'id':'user',    'type':ACTOR,    'x':100,  'y':295, 'label':'Πολίτης'},
        {'id':'login',   'type':BOUNDARY, 'x':370,  'y':155, 'label':'LoginForm'},
        {'id':'reg',     'type':BOUNDARY, 'x':370,  'y':330, 'label':'RegisterForm'},
        {'id':'back',    'type':BOUNDARY, 'x':370,  'y':495, 'label':'BackButton'},
        {'id':'errmsg',  'type':BOUNDARY, 'x':620,  'y':555, 'label':'ErrorMsg'},
        {'id':'succmsg', 'type':BOUNDARY, 'x':870,  'y':80,  'label':'SuccessMsg'},
        {'id':'authc',   'type':CONTROL,  'x':660,  'y':195, 'label':'AuthController'},
        {'id':'regc',    'type':CONTROL,  'x':660,  'y':390, 'label':'RegisterController'},
        {'id':'store',   'type':ENTITY,   'x':1010, 'y':270, 'label':'UserStore'},
        {'id':'session', 'type':ENTITY,   'x':1010, 'y':460, 'label':'UserSession'},
    ],
    [
        ('user',   'login',   'εισάγει στοιχεία'),
        ('user',   'reg',     'συμπληρώνει φόρμα'),
        ('user',   'back',    'κλικ Back'),
        ('login',  'authc',   'login(id,pwd)'),
        ('reg',    'regc',    'register(data)'),
        ('back',   'authc',   'onBack'),
        ('authc',  'store',   'lookup(id)'),
        ('authc',  'errmsg',  'show error'),
        ('authc',  'succmsg', 'show success'),
        ('authc',  'session', 'setLoggedIn(true)'),
        ('regc',   'store',   'put(id,pwd)'),
        ('regc',   'errmsg',  'show error'),
        ('regc',   'session', 'setLoggedIn(true)'),
        ('store',  'authc',   'password'),
        ('session','authc',   'authState'),
    ],
    os.path.join(OUT, 'robustness-1-login.png')
)

# ── UC2 – Homepage ────────────────────────────────────────────────────────
generate(
    'UC2 – Αρχική Σελίδα & Πλοήγηση', 1300, 750,
    [
        {'id':'user',      'type':ACTOR,    'x':90,   'y':365, 'label':'Πολίτης'},
        {'id':'home',      'type':BOUNDARY, 'x':340,  'y':110, 'label':'HomePageView'},
        {'id':'lang',      'type':BOUNDARY, 'x':340,  'y':260, 'label':'LangToggle'},
        {'id':'theme',     'type':BOUNDARY, 'x':340,  'y':400, 'label':'ThemeToggle'},
        {'id':'loginb',    'type':BOUNDARY, 'x':340,  'y':535, 'label':'LoginButton'},
        {'id':'reportb',   'type':BOUNDARY, 'x':340,  'y':650, 'label':'ReportCTA'},
        {'id':'navc',      'type':CONTROL,  'x':670,  'y':430, 'label':'NavController'},
        {'id':'langc',     'type':CONTROL,  'x':670,  'y':225, 'label':'LangController'},
        {'id':'themec',    'type':CONTROL,  'x':670,  'y':620, 'label':'ThemeController'},
        {'id':'langmgr',   'type':ENTITY,   'x':1000, 'y':225, 'label':'LanguageManager'},
        {'id':'themestate','type':ENTITY,   'x':1000, 'y':620, 'label':'ThemeState'},
        {'id':'authstate', 'type':ENTITY,   'x':1000, 'y':430, 'label':'UserSession'},
    ],
    [
        ('user',    'home',       'ανοίγει εφαρμογή'),
        ('user',    'lang',       'κλικ σημαία'),
        ('user',    'theme',      'κλικ toggle'),
        ('user',    'loginb',     'κλικ Login'),
        ('user',    'reportb',    'κλικ Report'),
        ('lang',    'langc',      'setGreek(bool)'),
        ('theme',   'themec',     'toggle()'),
        ('loginb',  'navc',       'onLogin'),
        ('reportb', 'navc',       'onReport'),
        ('langc',   'langmgr',    'setGreek()'),
        ('langc',   'home',       'refreshTexts()'),
        ('themec',  'themestate', 'add/remove class'),
        ('navc',    'authstate',  'read'),
        ('langmgr', 'langc',      'strings'),
        ('themestate','themec',   'CSS applied'),
    ],
    os.path.join(OUT, 'robustness-2-homepage.png')
)

# ── UC3 – Location ───────────────────────────────────────────────────────
generate(
    'UC3 – Επιλογή Τοποθεσίας Βλάβης', 1600, 860,
    [
        {'id':'user',    'type':ACTOR,    'x':90,   'y':405, 'label':'Πολίτης'},
        {'id':'rpage',   'type':BOUNDARY, 'x':320,  'y':175, 'label':'ReportPageView'},
        {'id':'mapb',    'type':BOUNDARY, 'x':320,  'y':355, 'label':'TileMapPane'},
        {'id':'gpsbtn',  'type':BOUNDARY, 'x':320,  'y':530, 'label':'UseMyLocation\nButton'},
        {'id':'nextbtn', 'type':BOUNDARY, 'x':320,  'y':695, 'label':'NextButton'},
        {'id':'addrb',   'type':BOUNDARY, 'x':565,  'y':775, 'label':'AddressFields'},
        {'id':'errmsg',  'type':BOUNDARY, 'x':565,  'y':95,  'label':'ErrorMsg'},
        {'id':'mapc',    'type':CONTROL,  'x':610,  'y':285, 'label':'MapController'},
        {'id':'geoc',    'type':CONTROL,  'x':610,  'y':475, 'label':'GeocodingController'},
        {'id':'gpsc',    'type':CONTROL,  'x':610,  'y':640, 'label':'GPSController'},
        {'id':'locval',  'type':CONTROL,  'x':880,  'y':770, 'label':'LocationValidator'},
        {'id':'navc',    'type':CONTROL,  'x':1150, 'y':770, 'label':'NavController'},
        {'id':'tilesvc', 'type':ENTITY,   'x':950,  'y':195, 'label':'TileServer'},
        {'id':'nomin',   'type':ENTITY,   'x':950,  'y':375, 'label':'NominatimAPI'},
        {'id':'overp',   'type':ENTITY,   'x':950,  'y':545, 'label':'OverpassAPI'},
        {'id':'locdata', 'type':ENTITY,   'x':1200, 'y':545, 'label':'LocationData'},
    ],
    [
        ('user',    'rpage',   'βλέπει σελίδα'),
        ('user',    'mapb',    'pan / zoom'),
        ('user',    'gpsbtn',  'Use My Location'),
        ('user',    'nextbtn', 'κλικ Next'),
        ('mapb',    'mapc',    'tileRequest()'),
        ('mapb',    'geoc',    'coordsSelected()'),
        ('gpsbtn',  'gpsc',    'requestGPS()'),
        ('nextbtn', 'locval',  'onNext(lat,lon)'),
        ('gpsc',    'mapc',    'panTo(lat,lon)'),
        ('gpsc',    'geoc',    'reverseGeocode()'),
        ('gpsc',    'errmsg',  'show error'),
        ('mapc',    'tilesvc', 'fetchTiles()'),
        ('mapc',    'mapb',    'renderTiles()'),
        ('geoc',    'nomin',   'query(lat,lon)'),
        ('geoc',    'overp',   'fallback'),
        ('geoc',    'addrb',   'fillAddress()'),
        ('geoc',    'locdata', 'save(lat,lon)'),
        ('geoc',    'errmsg',  'show error'),
        ('locval',  'locdata', 'read'),
        ('locval',  'errmsg',  'show error'),
        ('locval',  'navc',    'showReportInfoPage()'),
        ('tilesvc', 'mapc',    'tile images'),
        ('nomin',   'geoc',    'address JSON'),
        ('overp',   'geoc',    'house number'),
        ('locdata', 'locval',  'lat,lon,addr'),
    ],
    os.path.join(OUT, 'robustness-3-location.png')
)

# ── UC4 – Report Submission ───────────────────────────────────────────────
generate(
    'UC4 – Υποβολή Πληροφοριών Βλάβης', 1450, 800,
    [
        {'id':'user',     'type':ACTOR,    'x':90,   'y':365, 'label':'Πολίτης'},
        {'id':'rinfo',    'type':BOUNDARY, 'x':330,  'y':145, 'label':'ReportInfoPageView'},
        {'id':'dmgsel',   'type':BOUNDARY, 'x':330,  'y':305, 'label':'DamageTypeSelector'},
        {'id':'comments', 'type':BOUNDARY, 'x':330,  'y':445, 'label':'CommentsTextArea'},
        {'id':'photo',    'type':BOUNDARY, 'x':330,  'y':585, 'label':'PhotoPickerButton'},
        {'id':'submitb',  'type':BOUNDARY, 'x':330,  'y':710, 'label':'SubmitButton'},
        {'id':'succmsg',  'type':BOUNDARY, 'x':620,  'y':85,  'label':'SuccessMsg'},
        {'id':'errmsg',   'type':BOUNDARY, 'x':620,  'y':710, 'label':'ErrorMsg'},
        {'id':'rvalc',    'type':CONTROL,  'x':660,  'y':275, 'label':'ReportValidator'},
        {'id':'photoc',   'type':CONTROL,  'x':660,  'y':460, 'label':'PhotoHandler'},
        {'id':'submitc',  'type':CONTROL,  'x':660,  'y':630, 'label':'SubmitController'},
        {'id':'dmgtypes', 'type':ENTITY,   'x':990,  'y':155, 'label':'DamageTypes'},
        {'id':'pfile',    'type':ENTITY,   'x':990,  'y':365, 'label':'PhotoFile'},
        {'id':'report',   'type':ENTITY,   'x':990,  'y':545, 'label':'Report'},
        {'id':'subsvc',   'type':ENTITY,   'x':1230, 'y':545, 'label':'SubmitService'},
        {'id':'locdata',  'type':ENTITY,   'x':1230, 'y':365, 'label':'LocationData'},
    ],
    [
        ('user',     'rinfo',    'βλέπει σελίδα'),
        ('user',     'dmgsel',   'επιλέγει βλάβη'),
        ('user',     'comments', 'γράφει περιγραφή'),
        ('user',     'photo',    'επισυνάπτει φωτο'),
        ('user',     'submitb',  'κλικ Submit'),
        ('dmgsel',   'rvalc',    'getSelectedType()'),
        ('comments', 'rvalc',    'getText()'),
        ('photo',    'photoc',   'openChooser()'),
        ('submitb',  'rvalc',    'onSubmit()'),
        ('photoc',   'pfile',    'readFile()'),
        ('photoc',   'rinfo',    'setPhotoPath()'),
        ('rvalc',    'dmgtypes', 'read types'),
        ('rvalc',    'errmsg',   'show error'),
        ('rvalc',    'submitc',  'buildReport()'),
        ('submitc',  'locdata',  'read'),
        ('submitc',  'pfile',    'read'),
        ('submitc',  'report',   'create Report'),
        ('submitc',  'subsvc',   'submit()'),
        ('submitc',  'succmsg',  'show success'),
        ('submitc',  'errmsg',   'show error'),
        ('subsvc',   'report',   'persist'),
        ('subsvc',   'submitc',  'ack'),
    ],
    os.path.join(OUT, 'robustness-4-report.png')
)

# ── UC5 – Useful Contacts ─────────────────────────────────────────────────
generate(
    'UC5 – Χρήσιμες Επαφές & Επείγουσες Κλήσεις', 1300, 720,
    [
        {'id':'user',      'type':ACTOR,    'x':90,   'y':335, 'label':'Πολίτης'},
        {'id':'upage',     'type':BOUNDARY, 'x':330,  'y':125, 'label':'UsefulPageView'},
        {'id':'card',      'type':BOUNDARY, 'x':330,  'y':275, 'label':'ContactCard'},
        {'id':'weblink',   'type':BOUNDARY, 'x':330,  'y':415, 'label':'WebsiteLink'},
        {'id':'homebtn',   'type':BOUNDARY, 'x':330,  'y':550, 'label':'HomeButton'},
        {'id':'reportbtn', 'type':BOUNDARY, 'x':330,  'y':660, 'label':'ReportButton'},
        {'id':'navc',      'type':CONTROL,  'x':650,  'y':395, 'label':'NavController'},
        {'id':'browserc',  'type':CONTROL,  'x':650,  'y':555, 'label':'BrowserController'},
        {'id':'langc',     'type':CONTROL,  'x':650,  'y':200, 'label':'LangController'},
        {'id':'contacts',  'type':ENTITY,   'x':980,  'y':275, 'label':'EmergencyContacts'},
        {'id':'langmgr',   'type':ENTITY,   'x':980,  'y':175, 'label':'LanguageManager'},
        {'id':'browser',   'type':ENTITY,   'x':980,  'y':555, 'label':'SystemBrowser'},
    ],
    [
        ('user',      'upage',    'βλέπει σελίδα'),
        ('user',      'card',     'διαβάζει επαφές'),
        ('user',      'weblink',  'κλικ website'),
        ('user',      'homebtn',  'κλικ Home'),
        ('user',      'reportbtn','κλικ Report'),
        ('weblink',   'browserc', 'openURL(uri)'),
        ('homebtn',   'navc',     'onHome'),
        ('reportbtn', 'navc',     'onReport'),
        ('browserc',  'browser',  'Desktop.browse()'),
        ('langc',     'langmgr',  'setGreek()'),
        ('langc',     'upage',    'refreshTexts()'),
        ('contacts',  'card',     'contact data'),
        ('langmgr',   'langc',    'strings'),
        ('browser',   'browserc', 'opens page'),
    ],
    os.path.join(OUT, 'robustness-5-useful.png')
)

# ── UC6 – Admin Management ────────────────────────────────────────────────
generate(
    'UC6 – Διαχείριση Αναφορών (Διαχειριστής)', 1550, 820,
    [
        {'id':'admin',    'type':ACTOR,    'x':90,   'y':390, 'label':'Διαχειριστής'},
        {'id':'loginf',   'type':BOUNDARY, 'x':330,  'y':120, 'label':'AdminLoginForm'},
        {'id':'listview', 'type':BOUNDARY, 'x':330,  'y':280, 'label':'ReportListView'},
        {'id':'detailv',  'type':BOUNDARY, 'x':330,  'y':430, 'label':'ReportDetailView'},
        {'id':'statussel','type':BOUNDARY, 'x':330,  'y':570, 'label':'StatusSelector'},
        {'id':'filterpan','type':BOUNDARY, 'x':330,  'y':700, 'label':'FilterPanel'},
        {'id':'errmsg',   'type':BOUNDARY, 'x':610,  'y':80,  'label':'ErrorMsg'},
        {'id':'adminauth','type':CONTROL,  'x':640,  'y':205, 'label':'AdminAuthController'},
        {'id':'listc',    'type':CONTROL,  'x':640,  'y':370, 'label':'ReportListController'},
        {'id':'statusc',  'type':CONTROL,  'x':640,  'y':540, 'label':'StatusUpdateController'},
        {'id':'filterc',  'type':CONTROL,  'x':640,  'y':700, 'label':'FilterController'},
        {'id':'adminsess','type':ENTITY,   'x':990,  'y':155, 'label':'AdminSession'},
        {'id':'repstore', 'type':ENTITY,   'x':990,  'y':330, 'label':'ReportStore'},
        {'id':'repstatus','type':ENTITY,   'x':990,  'y':500, 'label':'ReportStatus'},
        {'id':'userstore','type':ENTITY,   'x':1280, 'y':330, 'label':'UserStore'},
    ],
    [
        ('admin',     'loginf',    'εισάγει credentials'),
        ('admin',     'listview',  'βλέπει αναφορές'),
        ('admin',     'detailv',   'επιλέγει αναφορά'),
        ('admin',     'statussel', 'αλλάζει κατάσταση'),
        ('admin',     'filterpan', 'φιλτράρει'),
        ('loginf',    'adminauth', 'login(id,pwd)'),
        ('adminauth', 'adminsess', 'setAdmin(true)'),
        ('adminauth', 'errmsg',    'show error'),
        ('listview',  'listc',     'loadReports()'),
        ('detailv',   'listc',     'selectReport(id)'),
        ('statussel', 'statusc',   'updateStatus(id,status)'),
        ('filterpan', 'filterc',   'applyFilter(params)'),
        ('listc',     'repstore',  'findAll()'),
        ('listc',     'userstore', 'getUser(id)'),
        ('listc',     'listview',  'render(list)'),
        ('statusc',   'repstore',  'update(id,status)'),
        ('statusc',   'repstatus', 'validate(status)'),
        ('statusc',   'detailv',   'refresh()'),
        ('filterc',   'repstore',  'findBy(params)'),
        ('filterc',   'listview',  'render(filtered)'),
        ('repstore',  'listc',     'reports[]'),
        ('repstatus', 'statusc',   'valid transitions'),
    ],
    os.path.join(OUT, 'robustness-6-admin.png')
)

print('\nDone! All 6 diagrams saved to', OUT)
