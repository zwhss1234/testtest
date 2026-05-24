# -*- coding: utf-8 -*-
"""
Generates a Word document (.docx) with the robustness diagram descriptions
for the CityDamageReporter project, following the academic style of the
PharmaClick Παραδοτέο 4 PDF.
"""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.style import WD_STYLE_TYPE
import os

OUT_DIR = os.path.join(os.path.dirname(__file__), 'robustness')
os.makedirs(OUT_DIR, exist_ok=True)
OUT_FILE = os.path.join(OUT_DIR, 'robustness_analysis.docx')

doc = Document()

# ── page margins ────────────────────────────────────────────────────────────
for section in doc.sections:
    section.top_margin    = Cm(2.5)
    section.bottom_margin = Cm(2.5)
    section.left_margin   = Cm(3)
    section.right_margin  = Cm(2.5)

# ── helper functions ─────────────────────────────────────────────────────────

def set_font(run, bold=False, italic=False, size=11, color=None):
    run.bold   = bold
    run.italic = italic
    run.font.size = Pt(size)
    run.font.name = 'Arial'
    if color:
        run.font.color.rgb = RGBColor(*color)

def heading1(text):
    p = doc.add_heading('', level=1)
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.runs[0] if p.runs else p.add_run()
    run.text = text
    run.font.name = 'Arial'
    run.font.size = Pt(14)
    run.bold = True
    run.font.color.rgb = RGBColor(0x11, 0x22, 0x55)
    return p

def heading2(text):
    p = doc.add_heading('', level=2)
    run = p.runs[0] if p.runs else p.add_run()
    run.text = text
    run.font.name = 'Arial'
    run.font.size = Pt(12)
    run.bold = True
    run.font.color.rgb = RGBColor(0x1a, 0x6f, 0xb5)
    return p

def heading3(text):
    p = doc.add_heading('', level=3)
    run = p.runs[0] if p.runs else p.add_run()
    run.text = text
    run.font.name = 'Arial'
    run.font.size = Pt(11)
    run.bold = True
    run.font.color.rgb = RGBColor(0x33, 0x33, 0x33)
    return p

def body(text, indent=False):
    p = doc.add_paragraph()
    if indent:
        p.paragraph_format.left_indent = Cm(0.8)
    run = p.add_run(text)
    run.font.name = 'Arial'
    run.font.size = Pt(11)
    p.paragraph_format.space_after = Pt(4)
    return p

def bullet(label, desc):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.left_indent = Cm(1.2)
    p.paragraph_format.space_after = Pt(2)
    r1 = p.add_run(label + ': ')
    r1.bold = True
    r1.font.name = 'Arial'
    r1.font.size = Pt(11)
    r2 = p.add_run(desc)
    r2.font.name = 'Arial'
    r2.font.size = Pt(11)

def spacer():
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.space_before = Pt(2)

def insert_image(path, width_cm=15):
    try:
        doc.add_picture(path, width=Cm(width_cm))
        last = doc.paragraphs[-1]
        last.alignment = WD_ALIGN_PARAGRAPH.CENTER
    except Exception as e:
        body(f'[Εικόνα: {os.path.basename(path)} — {e}]')

# ════════════════════════════════════════════════════════════════════════════
#  COVER / INTRO
# ════════════════════════════════════════════════════════════════════════════

p = doc.add_heading('', level=0)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('CityDamageReporter')
r.font.name = 'Arial'; r.font.size = Pt(20); r.bold = True
r.font.color.rgb = RGBColor(0x11, 0x22, 0x55)

p2 = doc.add_paragraph()
p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
r2 = p2.add_run('Ανάλυση Ευρωστίας (Robustness Analysis)')
r2.font.name = 'Arial'; r2.font.size = Pt(14); r2.italic = True

doc.add_paragraph()

body(
    'Στο παρόν κεφάλαιο παρουσιάζεται η Ανάλυση Ευρωστίας (Robustness Analysis) '
    'της εφαρμογής CityDamageReporter. Η ανάλυση ακολουθεί τη μέθοδο Objectory '
    'του Ivar Jacobson και χρησιμεύει ως γέφυρα ανάμεσα στις περιπτώσεις χρήσης '
    '(Use Cases) και το μοντέλο τομέα (Domain Model), αναγνωρίζοντας τα βασικά '
    'αντικείμενα που συμμετέχουν σε κάθε σενάριο.'
)
spacer()
body(
    'Κάθε διάγραμμα περιλαμβάνει τρεις κατηγορίες αντικειμένων:'
)
bullet('Boundary (Οριακά)', 'Αντικείμενα διεπαφής χρήστη — τα στοιχεία με τα οποία '
       'ο χρήστης αλληλεπιδρά άμεσα (φόρμες, κουμπιά, χάρτης, μηνύματα).')
bullet('Control (Ελέγχου)', 'Αντικείμενα λογικής — οι ελεγκτές που ορίζουν τη ροή '
       'και συντονίζουν τα boundary με τα entity αντικείμενα.')
bullet('Entity (Οντότητες)', 'Αντικείμενα δεδομένων/υπηρεσιών — αποθηκευμένα δεδομένα '
       'ή εξωτερικές υπηρεσίες (APIs, αρχεία, session).')
spacer()
body(
    'Ισχύουν οι κανόνες επικοινωνίας: Ο Actor επικοινωνεί μόνο με Boundary · '
    'Τα Boundary επικοινωνούν μόνο με Control · Τα Entity δέχονται μόνο από Control · '
    'Τα Control επικοινωνούν ελεύθερα με Boundary, Entity και άλλα Control.'
)

doc.add_page_break()

# ════════════════════════════════════════════════════════════════════════════
#  UC1 – LOGIN / REGISTER
# ════════════════════════════════════════════════════════════════════════════

heading1('UC1 – Σύνδεση / Εγγραφή Χρήστη')
spacer()

insert_image(os.path.join(OUT_DIR, 'robustness-1-login.png'), width_cm=15)
spacer()

body(
    'Η περίπτωση χρήσης UC1 καλύπτει την είσοδο και την εγγραφή του πολίτη στην '
    'εφαρμογή. Ο χρήστης έχει τη δυνατότητα να συνδεθεί μέσω email ή αριθμού '
    'κινητού τηλεφώνου, καθώς και να δημιουργήσει νέο λογαριασμό παρέχοντας '
    'στοιχεία ταυτοποίησης. Η πρόσβαση αυτή είναι προαπαιτούμενη για την '
    'υποβολή αναφοράς βλάβης.'
)
spacer()

heading2('Boundary Αντικείμενα')
bullet('LoginForm', 'Φόρμα εισόδου που δέχεται το αναγνωριστικό (email/κινητό) και '
       'τον κωδικό πρόσβασης. Ο χρήστης αλληλεπιδρά απευθείας με αυτή.')
bullet('RegisterForm', 'Φόρμα εγγραφής με πεδία για όνομα, επώνυμο, email, '
       'κινητό τηλέφωνο, κωδικό πρόσβασης και επιβεβαίωση κωδικού.')
bullet('BackButton', 'Κουμπί επιστροφής στην προηγούμενη σελίδα. Επιτρέπει την '
       'έξοδο από τη ροή αυθεντικοποίησης χωρίς εκτέλεση ενεργείας.')
bullet('ErrorMsg', 'Μήνυμα σφάλματος ενσωματωμένο στη φόρμα (inline validation). '
       'Εμφανίζεται όταν τα στοιχεία εισόδου ή εγγραφής δεν είναι έγκυρα.')
bullet('SuccessMsg', 'Μήνυμα επιβεβαίωσης επιτυχούς σύνδεσης, πριν την ανακατεύθυνση.')

heading2('Control Αντικείμενα')
bullet('AuthController', 'Ελεγκτής αυθεντικοποίησης. Λαμβάνει τα στοιχεία από '
       'τη LoginForm, αναζητά τον χρήστη στο UserStore και θέτει την κατάσταση '
       'της συνεδρίας σε "συνδεδεμένος".')
bullet('RegisterController', 'Ελεγκτής εγγραφής. Επικυρώνει τα πεδία της '
       'RegisterForm, δημιουργεί δύο εγγραφές στο UserStore (μία για email, '
       'μία για κινητό) και αρχικοποιεί τη συνεδρία.')

heading2('Entity Αντικείμενα')
bullet('UserStore', 'Στατική δομή δεδομένων (HashMap) που αποθηκεύει ζεύγη '
       'αναγνωριστικού–κωδικού. Στο τρέχον prototype η αποθήκευση γίνεται '
       'in-memory και χάνεται κατά το κλείσιμο της εφαρμογής.')
bullet('UserSession', 'Αντικείμενο συνεδρίας που κρατά την κατάσταση σύνδεσης '
       '(loggedIn flag) και το αναγνωριστικό του τρέχοντος χρήστη.')

heading2('Περιγραφή Ροής')
body(
    'Ο Πολίτης συμπληρώνει τη LoginForm και ο AuthController αναζητά τα στοιχεία '
    'στο UserStore. Σε περίπτωση επιτυχίας ενημερώνεται το UserSession και '
    'εμφανίζεται το SuccessMsg· σε περίπτωση αποτυχίας εμφανίζεται το ErrorMsg. '
    'Εναλλακτικά, ο χρήστης συμπληρώνει τη RegisterForm: ο RegisterController '
    'επικυρώνει τα δεδομένα, τα αποθηκεύει στο UserStore και αρχικοποιεί το '
    'UserSession. Το BackButton επιτρέπει την ακύρωση της διαδικασίας ανά πάσα στιγμή.'
)

doc.add_page_break()

# ════════════════════════════════════════════════════════════════════════════
#  UC2 – HOMEPAGE
# ════════════════════════════════════════════════════════════════════════════

heading1('UC2 – Αρχική Σελίδα & Πλοήγηση')
spacer()

insert_image(os.path.join(OUT_DIR, 'robustness-2-homepage.png'), width_cm=15)
spacer()

body(
    'Η περίπτωση χρήσης UC2 αφορά την προβολή της αρχικής σελίδας και την πλοήγηση '
    'σε άλλες ενότητες της εφαρμογής. Από την αρχική σελίδα ο χρήστης μπορεί να '
    'ξεκινήσει μια νέα αναφορά, να μεταβεί στη σελίδα χρήσιμων επαφών, να συνδεθεί, '
    'να αλλάξει γλώσσα (Ελληνικά/Αγγλικά) και να εναλλάξει το χρωματικό θέμα '
    '(σκοτεινό/ανοιχτό). Όλες αυτές οι ενέργειες διαθέσιμες από τη γραμμή πλοήγησης.'
)
spacer()

heading2('Boundary Αντικείμενα')
bullet('HomePageView', 'Κύρια σελίδα εφαρμογής που εμφανίζει την ηρωική ενότητα '
       '(hero section), τα βήματα λειτουργίας και το υποσέλιδο (footer).')
bullet('LangToggle', 'Στοιχείο εναλλαγής γλώσσας με σημαίες (🇬🇷/🇬🇧). Ο χρήστης '
       'κάνει κλικ για άμεση αλλαγή γλώσσας χωρίς επανεκκίνηση της εφαρμογής.')
bullet('ThemeToggle', 'Στοιχείο εναλλαγής θέματος (pill toggle). Ενεργοποιεί ή '
       'απενεργοποιεί το ανοιχτό θέμα (light theme).')
bullet('LoginButton', 'Κουμπί εισόδου στη γραμμή πλοήγησης. Ανακατευθύνει στο '
       'AuthDialog.')
bullet('ReportCTA', 'Κεντρικό κουμπί έναρξης αναφοράς ("Report a Problem"). '
       'Ανακατευθύνει στο ReportPageView.')

heading2('Control Αντικείμενα')
bullet('NavController', 'Κεντρικός ελεγκτής πλοήγησης (MainApp). Επεξεργάζεται τα '
       'callbacks από τα κουμπιά πλοήγησης και εκτελεί εναλλαγή της ριζικής σκηνής '
       '(scene.setRoot) για μετάβαση σε άλλη σελίδα.')
bullet('LangController', 'Ελεγκτής γλώσσας. Καλεί setGreek() στο LanguageManager '
       'και ενεργοποιεί refreshTexts() για ενημέρωση όλων των στοιχείων UI.')
bullet('ThemeController', 'Ελεγκτής θέματος. Προσθέτει ή αφαιρεί την CSS κλάση '
       '.light-theme από το root BorderPane.')

heading2('Entity Αντικείμενα')
bullet('LanguageManager', 'Singleton με 40+ bilingual strings. Επιστρέφει '
       'το σωστό κείμενο για κάθε στοιχείο ανάλογα με την ενεργή γλώσσα.')
bullet('ThemeState', 'Αντιπροσωπεύει την κατάσταση του CSS θέματος (CSS class '
       'εφαρμοσμένη στο root pane).')
bullet('UserSession', 'Κατάσταση συνεδρίας. Ο NavController τη διαβάζει για να '
       'αποφασίσει εάν θα εμφανίσει κουμπί Login ή όνομα χρήστη.')

heading2('Περιγραφή Ροής')
body(
    'Κατά την εκκίνηση της εφαρμογής, ο NavController φορτώνει την HomePageView. '
    'Ο χρήστης μπορεί να αλλάξει γλώσσα μέσω LangToggle: ο LangController '
    'ενημερώνει το LanguageManager και καλεί refreshTexts() στην HomePageView. '
    'Ομοίως, το ThemeToggle ενεργοποιεί τον ThemeController που τροποποιεί το '
    'ThemeState. Κλικ στα LoginButton ή ReportCTA καλεί τον NavController που '
    'πραγματοποιεί την αντίστοιχη πλοήγηση.'
)

doc.add_page_break()

# ════════════════════════════════════════════════════════════════════════════
#  UC3 – LOCATION
# ════════════════════════════════════════════════════════════════════════════

heading1('UC3 – Επιλογή Τοποθεσίας Βλάβης')
spacer()

insert_image(os.path.join(OUT_DIR, 'robustness-3-location.png'), width_cm=15)
spacer()

body(
    'Η περίπτωση χρήσης UC3 αφορά τον εντοπισμό της γεωγραφικής θέσης της βλάβης. '
    'Ο χρήστης μπορεί να επιλέξει τοποθεσία είτε διαδραστικά μέσω του χάρτη '
    '(κλικ πάνω στον χάρτη TileMapPane), είτε αυτόματα μέσω GPS (PowerShell '
    'GeoCoordinateWatcher), είτε χειροκίνητα συμπληρώνοντας τα πεδία διεύθυνσης. '
    'Μετά την επιλογή, εκτελείται αντίστροφη γεωκωδικοποίηση (reverse geocoding) '
    'μέσω Nominatim API για την αυτόματη συμπλήρωση της διεύθυνσης.'
)
spacer()

heading2('Boundary Αντικείμενα')
bullet('ReportPageView', 'Κύρια σελίδα επιλογής τοποθεσίας. Εμφανίζει αριστερά '
       'τη φόρμα διεύθυνσης (οδός, αριθμός, ΤΚ, περιοχή) και δεξιά τον '
       'διαδραστικό χάρτη.')
bullet('TileMapPane', 'Προσαρμοσμένος renderer χάρτη JavaFX (χωρίς WebView). '
       'Υποστηρίζει pan, zoom, λειτουργία επιλογής σημείου (click-to-select) '
       'και σχεδιασμό crosshair marker.')
bullet('UseMyLocationButton', 'Κουμπί ενεργοποίησης GPS. Εκκινεί PowerShell '
       'script για ανάκτηση τρεχουσών γεωγραφικών συντεταγμένων.')
bullet('NextButton', 'Κουμπί μετάβασης στο επόμενο βήμα. Επικυρώνει ότι έχει '
       'επιλεγεί τοποθεσία πριν την πλοήγηση.')
bullet('AddressFields', 'Πεδία διεύθυνσης (οδός, αριθμός, ΤΚ) που '
       'αυτοσυμπληρώνονται μετά τη γεωκωδικοποίηση ή GPS.')
bullet('ErrorMsg', 'Μήνυμα σφάλματος για αποτυχία GPS ή αποτυχία γεωκωδικοποίησης.')

heading2('Control Αντικείμενα')
bullet('MapController', 'Διαχειρίζεται τον TileMapPane: ενεργοποιεί select mode, '
       'εκτελεί panTo() και συντονίζει τη λήψη tiles από τον TileServer.')
bullet('GeocodingController', 'Εκτελεί αντίστροφη γεωκωδικοποίηση (lat,lon → '
       'διεύθυνση). Χρησιμοποιεί Nominatim ως πρωτεύον API και Overpass ως '
       'εναλλακτικό για ανάκτηση αριθμού κατοικίας εντός 100m.')
bullet('GPSController', 'Εκτελεί PowerShell script για GeoCoordinateWatcher '
       '(μόνο Windows). Παρέχει τρέχουσες συντεταγμένες με timeout 10 δευτερολέπτων.')
bullet('LocationValidator', 'Επικυρώνει ότι έχουν οριστεί έγκυρες συντεταγμένες '
       'πριν την πλοήγηση στο επόμενο βήμα.')
bullet('NavController', 'Ελεγκτής πλοήγησης. Μεταφέρει τις συντεταγμένες '
       '(lat, lon) στη νέα σελίδα ReportInfoPageView.')

heading2('Entity Αντικείμενα')
bullet('TileServer', 'Εξωτερική υπηρεσία tiles χάρτη. Υποστηρίζεται CartoDB Light '
       '(προεπιλογή) και ArcGIS Satellite. Χρησιμοποιείται LRU cache 500 tiles '
       'και thread pool 12 νημάτων.')
bullet('NominatimAPI', 'Πρωτεύον geocoding API (OpenStreetMap). Επιστρέφει '
       'διεύθυνση JSON με road, postcode και house number.')
bullet('OverpassAPI', 'Εναλλακτικό API για ανάκτηση αριθμού κατοικίας '
       '(addr:housenumber) εντός 100m από τις επιλεγμένες συντεταγμένες.')
bullet('LocationData', 'Αντικείμενο δεδομένων που αποθηκεύει τις οριστικοποιημένες '
       'συντεταγμένες (lat, lon) και τη διεύθυνση για χρήση στο επόμενο βήμα.')

heading2('Περιγραφή Ροής')
body(
    'Ο χρήστης βλέπει τη ReportPageView και επιλέγει τοποθεσία με έναν από '
    'τρεις τρόπους: (α) Κλικ στον χάρτη — ο TileMapPane στέλνει τις συντεταγμένες '
    'στον GeocodingController που καλεί NominatimAPI (ή Overpass fallback) και '
    'αυτοσυμπληρώνει τα AddressFields· (β) GPS — ο GPSController αναλαμβάνει '
    'να εντοπίσει τη θέση και να στείλει τις συντεταγμένες στον MapController '
    'για εστίαση και στον GeocodingController για geocoding· (γ) Χειροκίνητη '
    'εισαγωγή στα AddressFields. Τελικά, ο LocationValidator επικυρώνει τα '
    'δεδομένα και ο NavController πλοηγεί στο UC4.'
)

doc.add_page_break()

# ════════════════════════════════════════════════════════════════════════════
#  UC4 – REPORT SUBMISSION
# ════════════════════════════════════════════════════════════════════════════

heading1('UC4 – Υποβολή Πληροφοριών Βλάβης')
spacer()

insert_image(os.path.join(OUT_DIR, 'robustness-4-report.png'), width_cm=15)
spacer()

body(
    'Η περίπτωση χρήσης UC4 αφορά τη συμπλήρωση και υποβολή της αναφοράς βλάβης. '
    'Ο χρήστης επιλέγει τον τύπο ζημιάς, προσθέτει σχόλια και προαιρετικά '
    'επισυνάπτει φωτογραφία ως αποδεικτικό στοιχείο. Η υποβολή δημιουργεί '
    'ένα αντικείμενο Report που αποστέλλεται στον SubmitService. Στην τρέχουσα '
    'έκδοση prototype, η υποβολή καταγράφεται στο console (stub).'
)
spacer()

heading2('Boundary Αντικείμενα')
bullet('ReportInfoPageView', 'Σελίδα υποβολής αναφοράς. Εμφανίζει τον τύπο βλάβης, '
       'τα σχόλια, τον επιλογέα φωτογραφίας, το read-only preview χάρτη και '
       'το κουμπί υποβολής.')
bullet('DamageTypeSelector', 'ComboBox με 15 κατηγορίες βλάβης: Λακκούβα, '
       'Σπασμένη σωλήνωση, Επικίνδυνα ηλεκτρικά, Πλημμύρα, Πεσμένο δέντρο, '
       'Χαλασμένο πεζοδρόμιο, Σπασμένος σηματοδότης, Γκράφιτι, Παράνομη '
       'απόθεση απορριμμάτων, Διαρροή αερίου, Κατεστραμμένη πινακίδα, Σπασμένο '
       'φωτιστικό, Διαρροή ύδρευσης, Καταβόθρα, Άλλο.')
bullet('CommentsTextArea', 'Πεδίο ελεύθερου κειμένου για πρόσθετα σχόλια '
       'και περιγραφή της βλάβης.')
bullet('PhotoPickerButton', 'Κουμπί άνοιγματος FileChooser για επισύναψη '
       'φωτογραφίας της βλάβης.')
bullet('SubmitButton', 'Κουμπί υποβολής αναφοράς. Ενεργοποιεί τον ReportValidator.')
bullet('SuccessMsg', 'Μήνυμα επιβεβαίωσης επιτυχούς υποβολής.')
bullet('ErrorMsg', 'Μήνυμα σφάλματος όταν απαιτούμενα πεδία δεν έχουν συμπληρωθεί.')

heading2('Control Αντικείμενα')
bullet('ReportValidator', 'Επικυρώνει ότι έχει επιλεγεί τύπος βλάβης (υποχρεωτικό). '
       'Σε επιτυχία προωθεί στον SubmitController.')
bullet('PhotoHandler', 'Ανοίγει το σύστημα FileChooser, διαβάζει το αρχείο '
       'φωτογραφίας και αποθηκεύει το path στο PhotoFile.')
bullet('SubmitController', 'Δημιουργεί το αντικείμενο Report συνδυάζοντας '
       'LocationData, PhotoFile και τα πεδία φόρμας. Καλεί τον SubmitService '
       'για αποστολή/αποθήκευση και διαχειρίζεται την επιστροφή.')

heading2('Entity Αντικείμενα')
bullet('DamageTypes', 'Λίστα με τις 15 προκαθορισμένες κατηγορίες βλάβης. '
       'Τροφοδοτεί το DamageTypeSelector.')
bullet('PhotoFile', 'Αντικείμενο που αποθηκεύει το path της επιλεγμένης '
       'φωτογραφίας. Ενσωματώνεται στο Report κατά την υποβολή.')
bullet('Report', 'Κεντρικό domain object που συγκεντρώνει: συντεταγμένες, '
       'διεύθυνση, τύπο βλάβης, σχόλια, φωτογραφία και χρονοσφραγίδα.')
bullet('SubmitService', 'Stub υπηρεσίας υποβολής. Στην τρέχουσα έκδοση '
       'καταγράφει το Report στο console. Σε παραγωγική έκδοση θα αποστέλλει '
       'το Report σε server.')
bullet('LocationData', 'Αντικείμενο τοποθεσίας που μεταφέρεται από το UC3 '
       'με τις επιλεγμένες συντεταγμένες και διεύθυνση.')

heading2('Περιγραφή Ροής')
body(
    'Ο χρήστης συμπληρώνει τον τύπο βλάβης στο DamageTypeSelector και '
    'προαιρετικά σχόλια στο CommentsTextArea. Αν επιθυμεί, επισυνάπτει '
    'φωτογραφία μέσω PhotoPickerButton: ο PhotoHandler ανοίγει FileChooser '
    'και αποθηκεύει το αρχείο στο PhotoFile. Κατά την υποβολή, ο '
    'ReportValidator ελέγχει τα υποχρεωτικά πεδία και, αν είναι έγκυρα, '
    'ο SubmitController δημιουργεί το Report ενσωματώνοντας LocationData '
    'και PhotoFile. Το Report αποστέλλεται στον SubmitService που επιστρέφει '
    'αναγνώριση (ack) και εμφανίζεται το SuccessMsg.'
)

doc.add_page_break()

# ════════════════════════════════════════════════════════════════════════════
#  UC5 – USEFUL CONTACTS
# ════════════════════════════════════════════════════════════════════════════

heading1('UC5 – Χρήσιμες Επαφές & Επείγουσες Κλήσεις')
spacer()

insert_image(os.path.join(OUT_DIR, 'robustness-5-useful.png'), width_cm=15)
spacer()

body(
    'Η περίπτωση χρήσης UC5 αφορά την προβολή χρήσιμων επαφών και υπηρεσιών '
    'έκτακτης ανάγκης. Ο χρήστης μπορεί να δει στοιχεία επικοινωνίας για '
    'Αστυνομία, Πυροσβεστική, ΔΕΥΑΠ, ΔΕΗ και Δήμο Πατρών, καθώς και να '
    'ανοίξει τον αντίστοιχο ιστότοπο κάθε υπηρεσίας μέσω του προεπιλεγμένου '
    'browser του συστήματος.'
)
spacer()

heading2('Boundary Αντικείμενα')
bullet('UsefulPageView', 'Σελίδα χρήσιμων επαφών. Εμφανίζει πέντε κάρτες '
       'υπηρεσιών, η κάθε μία με τηλέφωνο, διεύθυνση και σύνδεσμο ιστότοπου.')
bullet('ContactCard', 'Κάρτα επαφής υπηρεσίας. Περιέχει το όνομα, τα τηλέφωνα, '
       'τη διεύθυνση και τον ιστότοπο της υπηρεσίας.')
bullet('WebsiteLink', 'Σύνδεσμος ιστότοπου κάθε υπηρεσίας. Ανοίγει τον '
       'αντίστοιχο URL στον προεπιλεγμένο browser μέσω Desktop.browse().')
bullet('HomeButton', 'Κουμπί επιστροφής στην αρχική σελίδα.')
bullet('ReportButton', 'Κουμπί μετάβασης στη σελίδα υποβολής αναφοράς.')

heading2('Control Αντικείμενα')
bullet('NavController', 'Ελεγκτής πλοήγησης. Επεξεργάζεται τα callbacks '
       'από HomeButton και ReportButton και εκτελεί την αντίστοιχη μετάβαση '
       'σελίδας μέσω MainApp.')
bullet('BrowserController', 'Ελεγκτής browser. Καλεί Desktop.getDesktop().browse(uri) '
       'για άνοιγμα εξωτερικού URL στον προεπιλεγμένο browser του συστήματος.')
bullet('LangController', 'Ελεγκτής γλώσσας (κοινός με UC2). Ενημερώνει το '
       'LanguageManager και ανανεώνει τα κείμενα της σελίδας.')

heading2('Entity Αντικείμενα')
bullet('EmergencyContacts', 'Στατικά δεδομένα επαφών: Αστυνομία (100), '
       'Πυροσβεστική (199), ΔΕΥΑΠ, ΔΕΗ, Δήμος Πατρών. Τροφοδοτεί τις '
       'ContactCard.')
bullet('LanguageManager', 'Singleton με bilingual strings. Παρέχει '
       'μεταφρασμένα κείμενα για τα στοιχεία της σελίδας.')
bullet('SystemBrowser', 'Αντιπροσωπεύει τον προεπιλεγμένο browser του OS. '
       'Ενεργοποιείται μέσω της Java Desktop API.')

heading2('Περιγραφή Ροής')
body(
    'Ο χρήστης πλοηγείται στη UsefulPageView όπου βλέπει τις ContactCard '
    'με τα στοιχεία κάθε υπηρεσίας. Αν κάνει κλικ σε WebsiteLink, ο '
    'BrowserController εκτελεί Desktop.browse() και ανοίγει τον ιστότοπο '
    'στον SystemBrowser. Αν κάνει κλικ σε HomeButton ή ReportButton, ο '
    'NavController εκτελεί την αντίστοιχη πλοήγηση. Η αλλαγή γλώσσας '
    'μέσω LangController ανανεώνει άμεσα τα κείμενα της σελίδας χωρίς '
    'επανεκκίνηση.'
)

# ── save ─────────────────────────────────────────────────────────────────────
doc.save(OUT_FILE)
print(f'Saved: {OUT_FILE}')
