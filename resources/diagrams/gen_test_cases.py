# -*- coding: utf-8 -*-
"""Generates test_cases.docx for CityDamageReporter."""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import os

OUT = os.path.join(os.path.dirname(__file__), 'robustness', 'test_cases.docx')
os.makedirs(os.path.dirname(OUT), exist_ok=True)

doc = Document()
for s in doc.sections:
    s.top_margin = Cm(2); s.bottom_margin = Cm(2)
    s.left_margin = Cm(2.5); s.right_margin = Cm(2)

def rgb(r,g,b): return RGBColor(r,g,b)
def af(run, name='Arial', size=11, bold=False, color=None):
    run.font.name = name; run.font.size = Pt(size); run.bold = bold
    if color: run.font.color.rgb = color

def h1(text):
    p = doc.add_heading('', 1); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(text); af(r, size=14, bold=True, color=rgb(0x11,0x22,0x55))

def h2(text):
    p = doc.add_heading('', 2)
    r = p.add_run(text); af(r, size=12, bold=True, color=rgb(0x1a,0x6f,0xb5))

def body(text):
    p = doc.add_paragraph()
    r = p.add_run(text); af(r)
    p.paragraph_format.space_after = Pt(4)

def shade_row(row, hex_color):
    for cell in row.cells:
        tc = cell._tc
        tcPr = tc.get_or_add_tcPr()
        shd = OxmlElement('w:shd')
        shd.set(qn('w:val'), 'clear')
        shd.set(qn('w:color'), 'auto')
        shd.set(qn('w:fill'), hex_color)
        tcPr.append(shd)

def set_col_widths(table, widths_cm):
    for row in table.rows:
        for i, cell in enumerate(row.cells):
            cell.width = Cm(widths_cm[i])

def tc_table(cases):
    """cases: list of dicts with keys id,name,uc,priority,pre,steps,expected"""
    HEADERS = ['ID','Όνομα Test Case','UC','Προϋποθέσεις','Βήματα','Αναμενόμενο\nΑποτέλεσμα','P/F']
    WIDTHS  = [1.1, 3.5, 0.9, 3.2, 5.0, 4.5, 0.9]
    HDR_COLORS = {'High':'D32F2F','Medium':'F57C00','Low':'388E3C'}

    for c in cases:
        tbl = doc.add_table(rows=2, cols=len(HEADERS))
        tbl.style = 'Table Grid'

        # header row
        hrow = tbl.rows[0]
        shade_row(hrow, 'E8EEF8')
        for i, h in enumerate(HEADERS):
            cell = hrow.cells[i]
            cell.text = ''
            run = cell.paragraphs[0].add_run(h)
            af(run, size=10, bold=True, color=rgb(0x11,0x22,0x55))
            cell.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER

        # data row
        drow = tbl.rows[1]
        pcolor = HDR_COLORS.get(c.get('priority','Medium'), 'F57C00')
        shade_row(drow, 'FAFAFA')

        data = [
            c['id'],
            c['name'],
            c['uc'],
            c['pre'],
            c['steps'],
            c['expected'],
            '',
        ]
        for i, val in enumerate(data):
            cell = drow.cells[i]
            cell.text = ''
            run = cell.paragraphs[0].add_run(val)
            af(run, size=10)
            if i == 0:
                run.bold = True
                run.font.color.rgb = rgb(0x1a,0x6f,0xb5)

        set_col_widths(tbl, WIDTHS)
        doc.add_paragraph().paragraph_format.space_after = Pt(2)

# ════════════════════════════════════════════════════════════════════════════
# COVER
# ════════════════════════════════════════════════════════════════════════════
p = doc.add_heading('',0); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('CityDamageReporter'); af(r,size=20,bold=True,color=rgb(0x11,0x22,0x55))
p2 = doc.add_paragraph(); p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
r2 = p2.add_run('Πίνακας Test Cases'); af(r2,size=14,color=rgb(0x33,0x33,0x33))
doc.add_paragraph()
body('Ο παρακάτω πίνακας περιέχει τα Test Cases για όλες τις περιπτώσεις χρήσης '
     '(UC1–UC5) της εφαρμογής CityDamageReporter. Κάθε test case περιγράφει '
     'προϋποθέσεις, βήματα εκτέλεσης και αναμενόμενο αποτέλεσμα.')
doc.add_page_break()

# ════════════════════════════════════════════════════════════════════════════
# UC1 — Login / Register
# ════════════════════════════════════════════════════════════════════════════
h1('UC1 — Σύνδεση / Εγγραφή Χρήστη')
doc.add_paragraph()

tc_table([
  dict(id='TC-01', uc='UC1', priority='High',
       name='Επιτυχής σύνδεση με email',
       pre='Ο χρήστης έχει ήδη εγγραφεί με email user@test.com / κωδικός "1234".',
       steps='1. Άνοιγμα εφαρμογής\n2. Κλικ "Login"\n3. Εισαγωγή email: user@test.com\n4. Εισαγωγή κωδικού: 1234\n5. Κλικ "Σύνδεση"',
       expected='Εμφανίζεται SuccessMsg.\nΗ εφαρμογή επιστρέφει στην αρχική σελίδα.\nUserSession.isLoggedIn() = true.'),

  dict(id='TC-02', uc='UC1', priority='High',
       name='Επιτυχής σύνδεση με κινητό',
       pre='Ο χρήστης έχει εγγραφεί με κινητό 6912345678 / κωδικός "1234".',
       steps='1. Κλικ "Login"\n2. Εισαγωγή κινητού: 6912345678\n3. Εισαγωγή κωδικού: 1234\n4. Κλικ "Σύνδεση"',
       expected='Επιτυχής σύνδεση.\nUserSession.isLoggedIn() = true.'),

  dict(id='TC-03', uc='UC1', priority='High',
       name='Αποτυχία σύνδεσης — λάθος κωδικός',
       pre='Ο χρήστης υπάρχει στο UserStore.',
       steps='1. Εισαγωγή σωστού email\n2. Εισαγωγή λάθος κωδικού: "9999"\n3. Κλικ "Σύνδεση"',
       expected='Εμφανίζεται inline ErrorMsg.\nΟ χρήστης παραμένει στο AuthDialog.\nUserSession.isLoggedIn() = false.'),

  dict(id='TC-04', uc='UC1', priority='Medium',
       name='Αποτυχία σύνδεσης — ανύπαρκτος χρήστης',
       pre='Κανένας χρήστης δεν έχει εγγραφεί.',
       steps='1. Εισαγωγή email: unknown@test.com\n2. Εισαγωγή κωδικού: "1234"\n3. Κλικ "Σύνδεση"',
       expected='Εμφανίζεται ErrorMsg "Λάθος στοιχεία".\nΔεν γίνεται redirect.'),

  dict(id='TC-05', uc='UC1', priority='High',
       name='Επιτυχής εγγραφή νέου χρήστη',
       pre='Κανένας λογαριασμός με αυτό το email/κινητό δεν υπάρχει.',
       steps='1. Κλικ "Register"\n2. Συμπλήρωση: Γιώργος, Παπαδόπουλος\n3. Email: new@test.com\n4. Κινητό: 6900000001\n5. Κωδικός + Επιβεβαίωση: "abcd1234"\n6. Κλικ "Εγγραφή"',
       expected='Δημιουργία δύο εγγραφών στο UserStore.\nUserSession.isLoggedIn() = true.\nRedirect στην αρχική.'),

  dict(id='TC-06', uc='UC1', priority='High',
       name='Αποτυχία εγγραφής — κωδικοί δεν ταιριάζουν',
       pre='Φόρμα εγγραφής ανοιχτή.',
       steps='1. Συμπλήρωση όλων των πεδίων\n2. Κωδικός: "abcd1234"\n3. Επιβεβαίωση: "wxyz5678"\n4. Κλικ "Εγγραφή"',
       expected='ErrorMsg "Οι κωδικοί δεν ταιριάζουν".\nΔεν δημιουργείται λογαριασμός.'),

  dict(id='TC-07', uc='UC1', priority='Medium',
       name='Αποτυχία εγγραφής — κενά πεδία',
       pre='Φόρμα εγγραφής ανοιχτή.',
       steps='1. Αφήνω κενό το πεδίο Email\n2. Συμπλήρωση υπολοίπων\n3. Κλικ "Εγγραφή"',
       expected='ErrorMsg "Συμπληρώστε όλα τα πεδία".\nΔεν δημιουργείται λογαριασμός.'),

  dict(id='TC-08', uc='UC1', priority='Low',
       name='Επιστροφή από AuthDialog',
       pre='Ο χρήστης βρίσκεται στο AuthDialog.',
       steps='1. Κλικ "← Πίσω"',
       expected='Επιστροφή στην προηγούμενη σελίδα.\nUserSession δεν αλλάζει.'),
])

doc.add_page_break()

# ════════════════════════════════════════════════════════════════════════════
# UC2 — Homepage
# ════════════════════════════════════════════════════════════════════════════
h1('UC2 — Αρχική Σελίδα & Πλοήγηση')
doc.add_paragraph()

tc_table([
  dict(id='TC-09', uc='UC2', priority='High',
       name='Εκκίνηση εφαρμογής — φόρτωση αρχικής',
       pre='Η εφαρμογή είναι κλειστή.',
       steps='1. Εκτέλεση run.bat\n2. Αναμονή φόρτωσης',
       expected='Εμφανίζεται HomePageView.\nΔιακρίνονται: navbar, hero section, 3 step cards, footer.\nΘέμα: σκοτεινό (default).'),

  dict(id='TC-10', uc='UC2', priority='High',
       name='Εναλλαγή γλώσσας σε Αγγλικά',
       pre='Εφαρμογή στην αρχική, γλώσσα: Ελληνικά.',
       steps='1. Κλικ σημαία 🇬🇧',
       expected='Όλα τα κείμενα αλλάζουν σε Αγγλικά άμεσα.\nΔεν γίνεται reload της σελίδας.\nLanguageManager.isGreek() = false.'),

  dict(id='TC-11', uc='UC2', priority='High',
       name='Εναλλαγή γλώσσας σε Ελληνικά',
       pre='Γλώσσα: Αγγλικά.',
       steps='1. Κλικ σημαία 🇬🇷',
       expected='Όλα τα κείμενα επιστρέφουν σε Ελληνικά.\nLanguageManager.isGreek() = true.'),

  dict(id='TC-12', uc='UC2', priority='Medium',
       name='Εναλλαγή θέματος σε ανοιχτό',
       pre='Θέμα: σκοτεινό.',
       steps='1. Κλικ ThemeToggle',
       expected='Το background αλλάζει σε ανοιχτό χρώμα.\nCSS class .light-theme εφαρμόζεται στο root pane.'),

  dict(id='TC-13', uc='UC2', priority='Medium',
       name='Πλοήγηση από Home → Report',
       pre='Αρχική σελίδα ανοιχτή.',
       steps='1. Κλικ "Report a Problem" (CTA button)',
       expected='Εμφανίζεται ReportPageView.\nΟ χάρτης φορτώνει tiles για Πάτρα.'),

  dict(id='TC-14', uc='UC2', priority='Medium',
       name='Πλοήγηση από Home → Login',
       pre='Αρχική σελίδα ανοιχτή.',
       steps='1. Κλικ "Login" στο navbar',
       expected='Εμφανίζεται AuthDialog με την login φόρμα.'),

  dict(id='TC-15', uc='UC2', priority='Low',
       name='Πλοήγηση από Home → Useful',
       pre='Αρχική σελίδα ανοιχτή.',
       steps='1. Κλικ "Χρήσιμα" στο navbar',
       expected='Εμφανίζεται UsefulPageView με τις 5 κάρτες υπηρεσιών.'),
])

doc.add_page_break()

# ════════════════════════════════════════════════════════════════════════════
# UC3 — Location
# ════════════════════════════════════════════════════════════════════════════
h1('UC3 — Επιλογή Τοποθεσίας Βλάβης')
doc.add_paragraph()

tc_table([
  dict(id='TC-16', uc='UC3', priority='High',
       name='Φόρτωση tiles χάρτη',
       pre='Ο χρήστης πλοηγείται στο ReportPageView.',
       steps='1. Άνοιγμα ReportPageView\n2. Αναμονή 3 δευτερολέπτων',
       expected='Ο χάρτης εμφανίζει tiles για Πάτρα (zoom 14).\nΔεν εμφανίζονται γκρι/κενά tiles.'),

  dict(id='TC-17', uc='UC3', priority='High',
       name='Pan χάρτη με drag',
       pre='Χάρτης φορτωμένος.',
       steps='1. Κλικ + σύρσιμο στον χάρτη προς τα δεξιά',
       expected='Ο χάρτης μετακινείται ομαλά.\nΝέα tiles φορτώνουν για την νέα περιοχή.'),

  dict(id='TC-18', uc='UC3', priority='High',
       name='Zoom με scroll wheel',
       pre='Χάρτης φορτωμένος.',
       steps='1. Scroll up ×3\n2. Scroll down ×3',
       expected='Zoom in → zoom out ομαλά.\nZoom level δεν βγαίνει εκτός [2,18].'),

  dict(id='TC-19', uc='UC3', priority='High',
       name='Επιλογή σημείου στον χάρτη',
       pre='Χάρτης φορτωμένος.',
       steps='1. Κλικ "Επιλογή στο Χάρτη"\n2. Κλικ σε σημείο του χάρτη\n3. Κλικ "Χρήση Τοποθεσίας"',
       expected='Crosshair marker εμφανίζεται στο σημείο.\nΤα πεδία οδός/αριθμός/ΤΚ αυτοσυμπληρώνονται.\nΤα selectedLat/selectedLon ενημερώνονται.'),

  dict(id='TC-20', uc='UC3', priority='High',
       name='Reverse geocoding από Nominatim',
       pre='Σημείο επιλεγμένο στον χάρτη.',
       steps='1. Επιλογή σημείου στο κέντρο Πάτρας\n2. Αναμονή geocoding response',
       expected='Πεδία οδός/ΤΚ συμπληρώνονται αυτόματα.\nΑν Nominatim αποτύχει → Overpass fallback.'),

  dict(id='TC-21', uc='UC3', priority='Medium',
       name='GPS τοποθεσία',
       pre='Windows OS με ενεργό GPS/WiFi positioning.',
       steps='1. Κλικ "Use My Location"\n2. Αναμονή max 10 δευτερολέπτων',
       expected='Ο χάρτης κεντράρει στην τρέχουσα τοποθεσία.\nGeocoding εκτελείται αυτόματα.'),

  dict(id='TC-22', uc='UC3', priority='Medium',
       name='GPS timeout',
       pre='GPS μη διαθέσιμο.',
       steps='1. Κλικ "Use My Location"\n2. Αναμονή 10 δευτερολέπτων',
       expected='ErrorMsg "Αδυναμία εντοπισμού θέσης".\nΟ χάρτης παραμένει στην τελευταία θέση.'),

  dict(id='TC-23', uc='UC3', priority='High',
       name='Μετάβαση στο επόμενο βήμα',
       pre='Συντεταγμένες επιλεγμένες.',
       steps='1. Κλικ "Επόμενο"',
       expected='Εμφανίζεται ReportInfoPageView.\nΟ read-only χάρτης δείχνει το επιλεγμένο σημείο.'),

  dict(id='TC-24', uc='UC3', priority='Medium',
       name='Αποτροπή επόμενου βήματος χωρίς τοποθεσία',
       pre='Καμία τοποθεσία δεν έχει επιλεγεί.',
       steps='1. Κλικ "Επόμενο" χωρίς να επιλεγεί σημείο',
       expected='ErrorMsg "Επιλέξτε τοποθεσία".\nΔεν γίνεται μετάβαση.'),
])

doc.add_page_break()

# ════════════════════════════════════════════════════════════════════════════
# UC4 — Report Submission
# ════════════════════════════════════════════════════════════════════════════
h1('UC4 — Υποβολή Πληροφοριών Βλάβης')
doc.add_paragraph()

tc_table([
  dict(id='TC-25', uc='UC4', priority='High',
       name='Επιτυχής υποβολή αναφοράς',
       pre='Τοποθεσία επιλεγμένη (UC3 ολοκληρώθηκε).',
       steps='1. Επιλογή τύπου βλάβης: "Λακκούβα"\n2. Εισαγωγή σχολίου: "Μεγάλη λακκούβα"\n3. Κλικ "Υποβολή"',
       expected='SuccessMsg εμφανίζεται.\nReport object δημιουργείται με lat, lon, damageType, timestamp.\nΚαταγραφή στο console (SubmitService stub).'),

  dict(id='TC-26', uc='UC4', priority='High',
       name='Αποτυχία υποβολής — χωρίς τύπο βλάβης',
       pre='ReportInfoPageView ανοιχτό.',
       steps='1. Αφήνω κενό το DamageTypeSelector\n2. Κλικ "Υποβολή"',
       expected='ErrorMsg "Επιλέξτε τύπο βλάβης".\nΔεν δημιουργείται Report object.'),

  dict(id='TC-27', uc='UC4', priority='Medium',
       name='Επισύναψη φωτογραφίας',
       pre='ReportInfoPageView ανοιχτό.',
       steps='1. Κλικ "Επισύναψη Φωτογραφίας"\n2. Επιλογή αρχείου .jpg από FileChooser\n3. Κλικ "Άνοιγμα"',
       expected='Το path της φωτογραφίας αποθηκεύεται.\nΕμφανίζεται το όνομα αρχείου δίπλα στο κουμπί.'),

  dict(id='TC-28', uc='UC4', priority='Medium',
       name='Preview χάρτη στο ReportInfoPageView',
       pre='Τοποθεσία lat=38.2466, lon=21.7346 επιλεγμένη.',
       steps='1. Άνοιγμα ReportInfoPageView',
       expected='Read-only TileMapPane εμφανίζει τα tiles γύρω από lat/lon.\nΔεν μπορεί ο χρήστης να κάνει pan ή select.'),

  dict(id='TC-29', uc='UC4', priority='High',
       name='Επιλογή τύπου βλάβης από ComboBox',
       pre='ReportInfoPageView ανοιχτό.',
       steps='1. Κλικ DamageTypeSelector\n2. Επιλογή "Διαρροή Ύδρευσης"',
       expected='Η επιλογή εμφανίζεται στο ComboBox.\nΗ τιμή αποθηκεύεται για το Report.'),

  dict(id='TC-30', uc='UC4', priority='Low',
       name='Επιστροφή από ReportInfo στο ReportPage',
       pre='ReportInfoPageView ανοιχτό.',
       steps='1. Κλικ "← Πίσω"',
       expected='Εμφανίζεται ReportPageView.\nΟ χάρτης δείχνει την ίδια τοποθεσία.'),
])

doc.add_page_break()

# ════════════════════════════════════════════════════════════════════════════
# UC5 — Useful
# ════════════════════════════════════════════════════════════════════════════
h1('UC5 — Χρήσιμες Επαφές & Επείγουσες Κλήσεις')
doc.add_paragraph()

tc_table([
  dict(id='TC-31', uc='UC5', priority='High',
       name='Εμφάνιση 5 καρτών επαφών',
       pre='Πλοήγηση στο UsefulPageView.',
       steps='1. Κλικ "Χρήσιμα" στο navbar',
       expected='Εμφανίζονται 5 κάρτες:\nΑστυνομία (100), Πυροσβεστική (199),\nΔΕΥΑΠ, ΔΕΗ, Δήμος Πάτρας.\nΚάθε κάρτα έχει τηλέφωνο, διεύθυνση, σύνδεσμο.'),

  dict(id='TC-32', uc='UC5', priority='High',
       name='Άνοιγμα ιστότοπου υπηρεσίας',
       pre='UsefulPageView ανοιχτό.',
       steps='1. Κλικ στον σύνδεσμο ιστότοπου της Αστυνομίας',
       expected='Ο default browser ανοίγει τον σύνδεσμο.\nΗ εφαρμογή παραμένει ανοιχτή.'),

  dict(id='TC-33', uc='UC5', priority='Medium',
       name='Language switch στο UsefulPageView',
       pre='Γλώσσα: Ελληνικά.',
       steps='1. Κλικ 🇬🇧 σημαία',
       expected='Τα ονόματα υπηρεσιών μεταφράζονται σε Αγγλικά.\nΔεν γίνεται reload.'),

  dict(id='TC-34', uc='UC5', priority='Low',
       name='Πλοήγηση Useful → Home',
       pre='UsefulPageView ανοιχτό.',
       steps='1. Κλικ "Αρχική"',
       expected='Επιστροφή στο HomePageView.'),

  dict(id='TC-35', uc='UC5', priority='Low',
       name='Πλοήγηση Useful → Report',
       pre='UsefulPageView ανοιχτό.',
       steps='1. Κλικ "Αναφορά"',
       expected='Μετάβαση στο ReportPageView.'),
])

# ════════════════════════════════════════════════════════════════════════════
# SUMMARY TABLE
# ════════════════════════════════════════════════════════════════════════════
doc.add_page_break()
h1('Σύνοψη Test Cases')
doc.add_paragraph()

tbl = doc.add_table(rows=1, cols=5)
tbl.style = 'Table Grid'
hrow = tbl.rows[0]
shade_row(hrow, 'E8EEF8')
for i, h in enumerate(['Use Case','Αριθμός TCs','High','Medium','Low']):
    r = hrow.cells[i].paragraphs[0].add_run(h)
    af(r, size=11, bold=True, color=rgb(0x11,0x22,0x55))
    hrow.cells[i].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER

rows = [
    ('UC1 – Σύνδεση / Εγγραφή', '8', '3', '3', '2'),
    ('UC2 – Αρχική & Πλοήγηση',  '7', '3', '3', '1'),  # corrected: TC-09 to TC-15 = 7
    ('UC3 – Επιλογή Τοποθεσίας', '9', '5', '3', '1'),
    ('UC4 – Υποβολή Βλάβης',     '6', '3', '2', '1'),
    ('UC5 – Χρήσιμες Επαφές',    '5', '2', '1', '2'),
    ('Σύνολο',                   '35', '16', '12', '7'),
]
for vals in rows:
    row = tbl.add_row()
    for i, v in enumerate(vals):
        cell = row.cells[i]
        r = cell.paragraphs[0].add_run(v)
        af(r, size=11)
        if vals[0] == 'Σύνολο':
            r.bold = True
        cell.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.save(OUT)
print(f'Saved: {OUT}')
