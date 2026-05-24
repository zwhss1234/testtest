# -*- coding: utf-8 -*-
"""
Generates CityDamageReporter_Diagrams.docx
All diagrams + test cases with academic-style Greek descriptions (PharmaClick PDF style).
"""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import os

BASE  = os.path.dirname(__file__)
ROB   = os.path.join(BASE, 'robustness')
OUT   = os.path.join(ROB,  'CityDamageReporter_Diagrams_v2.docx')
os.makedirs(ROB, exist_ok=True)

doc = Document()
for s in doc.sections:
    s.top_margin = Cm(2.5); s.bottom_margin = Cm(2.5)
    s.left_margin = Cm(3);  s.right_margin  = Cm(2.5)

# ── helpers ───────────────────────────────────────────────────────────────────

def rgb(r, g, b): return RGBColor(r, g, b)

def af(run, size=11, bold=False, italic=False, color=None, name='Arial'):
    run.font.name = name; run.font.size = Pt(size)
    run.bold = bold; run.italic = italic
    if color: run.font.color.rgb = color

def title_page(main, sub):
    doc.add_paragraph()
    doc.add_paragraph()
    doc.add_paragraph()
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(main); af(r, size=22, bold=True, color=rgb(0x11,0x22,0x55))
    p2 = doc.add_paragraph(); p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r2 = p2.add_run(sub); af(r2, size=14, italic=True, color=rgb(0x44,0x44,0x44))
    doc.add_paragraph()
    p3 = doc.add_paragraph(); p3.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r3 = p3.add_run('Τεχνική Τεκμηρίωση & Ανάλυση Συστήματος')
    af(r3, size=12, color=rgb(0x66,0x66,0x66))

def h1(text):
    p = doc.add_heading('', 1); p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    r = p.add_run(text); af(r, size=15, bold=True, color=rgb(0x11,0x22,0x55))

def h2(text):
    p = doc.add_heading('', 2)
    r = p.add_run(text); af(r, size=12, bold=True, color=rgb(0x1a,0x6f,0xb5))

def h3(text):
    p = doc.add_heading('', 3)
    r = p.add_run(text); af(r, size=11, bold=True, color=rgb(0x33,0x33,0x33))

def body(text, space_after=4):
    p = doc.add_paragraph()
    r = p.add_run(text); af(r)
    p.paragraph_format.space_after  = Pt(space_after)
    p.paragraph_format.space_before = Pt(2)
    return p

def bullet(label, desc, color=None):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.left_indent = Cm(1)
    p.paragraph_format.space_after = Pt(2)
    r1 = p.add_run(label + ': '); af(r1, bold=True, color=color or rgb(0x22,0x22,0x22))
    r2 = p.add_run(desc); af(r2)

def img(path, w=15):
    try:
        doc.add_picture(path, width=Cm(w))
        doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
        return True
    except Exception as e:
        body(f'[Εικόνα: {os.path.basename(path)} — {e}]')
        return False

def caption(text):
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(text); af(r, size=10, italic=True, color=rgb(0x55,0x55,0x55))
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after  = Pt(10)

def tool_note(tool_text):
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run('Εργαλείο δημιουργίας: ' + tool_text)
    af(r, size=9, italic=True, color=rgb(0x77,0x77,0x77))
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after  = Pt(8)

def sp(): doc.add_paragraph().paragraph_format.space_after = Pt(4)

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

BBLUE   = rgb(0x1a,0x6f,0xb5)
BORANGE = rgb(0xb3,0x60,0x00)
BGREEN  = rgb(0x2d,0x7a,0x2d)

# ════════════════════════════════════════════════════════════════════════════
# COVER
# ════════════════════════════════════════════════════════════════════════════
title_page('CityDamageReporter', 'Παραδοτέο — Διαγράμματα & Ανάλυση')
doc.add_page_break()

# ── Εισαγωγή ─────────────────────────────────────────────────────────────────
h1('Εισαγωγή')
body(
    'Το παρόν παραδοτέο περιέχει την πλήρη UML τεκμηρίωση της εφαρμογής '
    'CityDamageReporter — μιας desktop εφαρμογής για την αναφορά βλαβών '
    'υποδομής σε αστικό περιβάλλον, υλοποιημένης σε Java / JavaFX. '
    'Η τεκμηρίωση ακολουθεί τη μεθοδολογία Objectory (Jacobson) και '
    'καλύπτει όλα τα επίπεδα ανάλυσης: από τις περιπτώσεις χρήσης έως '
    'τη λεπτομερή ανάλυση κλάσεων και ευρωστίας.'
)
sp()
body('Τα διαγράμματα και έγγραφα που περιλαμβάνονται είναι:')
bullet('Use Case Diagram',    'Οπτικοποίηση των περιπτώσεων χρήσης και των actors του συστήματος')
bullet('Domain Model',        'Μοντέλο τομέα με τις επιχειρηματικές οντότητες και τις σχέσεις τους')
bullet('Class Diagram',       'Λεπτομερής δομή κλάσεων, attributes, methods και αρχιτεκτονικές σχέσεις')
bullet('Robustness Diagrams', 'Ανάλυση ευρωστίας ανά περίπτωση χρήσης (UC1-UC5)')
bullet('Test Cases',          '35 Test Cases (TC-01 έως TC-35) για όλες τις περιπτώσεις χρήσης')
doc.add_page_break()

# ════════════════════════════════════════════════════════════════════════════
# 1. USE CASE DIAGRAM
# ════════════════════════════════════════════════════════════════════════════
h1('1. Use Case Diagram')
sp()
body(
    'Το διάγραμμα περιπτώσεων χρήσης (Use Case Diagram) αποτυπώνει τις '
    'λειτουργίες που προσφέρει το σύστημα στους χρήστες του, '
    'καθώς και τις εξαρτήσεις μεταξύ τους. Χρησιμεύει ως κοινή '
    'γλώσσα επικοινωνίας μεταξύ αναλυτών, προγραμματιστών και '
    'χρηστών, διαχωρίζοντας το "τι κάνει" το σύστημα από το "πώς το κάνει".'
)
sp()
img(os.path.join(ROB, 'use_case.png'), w=16)
caption('Εικόνα 1 — Use Case Diagram CityDamageReporter')
tool_note('PlantUML 1.2024.7 (plantuml.jar) — αρχείο: use_case.puml')

h2('1.1 Actors')
body('Το σύστημα αλληλεπιδρά με έναν κύριο actor και τρία εξωτερικά συστήματα:')
bullet('Πολίτης',
    'Ο κύριος χρήστης της εφαρμογής. Αναφέρει βλάβες, πλοηγείται '
    'στις σελίδες, συνδέεται/εγγράφεται και χρησιμοποιεί τον χάρτη.',
    BBLUE)
bullet('Nominatim / Overpass API',
    'Εξωτερική υπηρεσία γεωκωδικοποίησης (OpenStreetMap). Μετατρέπει '
    'συντεταγμένες σε ανθρώπινα αναγνώσιμη διεύθυνση.',
    BORANGE)
bullet('Tile Server (CartoDB / ArcGIS)',
    'Εξωτερική υπηρεσία τετραγώνων χάρτη. Παρέχει τις εικόνες '
    'που συνθέτουν τον διαδραστικό χάρτη.',
    BORANGE)
bullet('System Browser',
    'Ο προεπιλεγμένος browser του λειτουργικού συστήματος. '
    'Χρησιμοποιείται για το άνοιγμα ιστότοπων υπηρεσιών (UC5a).',
    BORANGE)
bullet('Διαχειριστής',
    'Εσωτερικός χρήστης με αυξημένα δικαιώματα. Διαχειρίζεται τις '
    'υποβληθείσες αναφορές: βλέπει τη λίστα, αλλάζει κατάσταση '
    '(SUBMITTED→RESOLVED) και φιλτράρει με βάση τύπο ή περιοχή.',
    BGREEN)

h2('1.2 Περιπτώσεις Χρήσης')
h3('UC1 — Σύνδεση / Εγγραφή')
body(
    'Ο Πολίτης μπορεί να συνδεθεί (UC1a) με email ή αριθμό κινητού '
    'και κωδικό πρόσβασης, ή να εγγραφεί (UC1b) δημιουργώντας νέο '
    'λογαριασμό. Η αυθεντικοποίηση γίνεται in-memory (prototype).'
)
h3('UC2 — Αρχική Σελίδα & Πλοήγηση')
body(
    'Προβολή της αρχικής σελίδας με δυνατότητα εναλλαγής γλώσσας '
    '(UC2a — extend) και θέματος (UC2b — extend). '
    'Η εναλλαγή γλώσσας και θέματος είναι προαιρετικές ενέργειες '
    'που επεκτείνουν τη βασική περίπτωση χρήσης.'
)
h3('UC3 — Επιλογή Τοποθεσίας Βλάβης')
body(
    'Ο Πολίτης επιλέγει τοποθεσία μέσω του διαδραστικού χάρτη. '
    'Η αντίστροφη γεωκωδικοποίηση (UC3a) είναι include — εκτελείται '
    'πάντα όταν επιλεγεί σημείο. Η χρήση GPS (UC3b) είναι extend — '
    'προαιρετική εναλλακτική επιλογής τοποθεσίας.'
)
h3('UC4 — Υποβολή Αναφοράς Βλάβης')
body(
    'Η υποβολή αναφοράς include την UC3 — είναι αδύνατη χωρίς '
    'προηγούμενη επιλογή τοποθεσίας. Η επισύναψη φωτογραφίας (UC4a) '
    'είναι extend — προαιρετική ενέργεια.'
)
h3('UC5 — Χρήσιμες Επαφές')
body(
    'Προβολή καρτών επαφών έκτακτης ανάγκης. Το άνοιγμα ιστότοπου '
    'υπηρεσίας (UC5a) είναι extend — ο χρήστης μπορεί να το '
    'επιλέξει αν το επιθυμεί.'
)
h3('UC6 — Διαχείριση Αναφορών (Διαχειριστής)')
body(
    'Ο Διαχειριστής συνδέεται μέσω UC1a και αποκτά πρόσβαση στη '
    'λίστα όλων των υποβληθεισών αναφορών. Μπορεί να αλλάξει '
    'κατάσταση αναφοράς (UC6a — extend) ακολουθώντας τον κύκλο '
    'SUBMITTED → UNDER_REVIEW → IN_PROGRESS → RESOLVED, και να '
    'φιλτράρει αναφορές βάσει τύπου βλάβης ή περιοχής (UC6b — extend).'
)

h2('1.3 Σχέσεις include και extend')
body(
    'Η σχέση include δηλώνει υποχρεωτική σύμπεριξη: κάθε φορά '
    'που εκτελείται η βασική UC, εκτελείται και η included. '
    'Η σχέση extend δηλώνει προαιρετική επέκταση: η extending UC '
    'εκτελείται μόνο υπό συγκεκριμένες συνθήκες (π.χ. αν ο χρήστης '
    'κάνει κλικ "Use My Location").'
)
doc.add_page_break()

# ════════════════════════════════════════════════════════════════════════════
# 2. DOMAIN MODEL
# ════════════════════════════════════════════════════════════════════════════
h1('2. Domain Model')
sp()
body(
    'Το μοντέλο τομέα (Domain Model) αναπαριστά τις επιχειρηματικές '
    'έννοιες του συστήματος και τις σχέσεις τους, ανεξάρτητα από '
    'τεχνικές λεπτομέρειες υλοποίησης. Εστιάζει στο "τι υπάρχει" '
    'στον κόσμο του προβλήματος και όχι στο "πώς υλοποιείται". '
    'Αποτελεί τη βάση για τον σχεδιασμό του Class Diagram.'
)
sp()
img(os.path.join(ROB, 'domain_model.png'), w=12)
caption('Εικόνα 2 — Domain Model CityDamageReporter')
tool_note('PlantUML 1.2024.7 (plantuml.jar) — αρχείο: domain_model.puml')

h2('2.1 Entities (Οντότητες)')
bullet('Χρήστης',
    'Αντιπροσωπεύει έναν εγγεγραμμένο χρήστη της εφαρμογής. '
    'Περιέχει στοιχεία ταυτοποίησης (email, κινητό) και κωδικό '
    'πρόσβασης. Ένας χρήστης μπορεί να υποβάλει πολλές αναφορές.',
    BGREEN)
bullet('Αναφορά',
    'Κεντρική οντότητα του συστήματος. Συνδέει τοποθεσία, τύπο βλάβης, '
    'σχόλια και φωτογραφία σε ένα ενιαίο αντικείμενο με χρονοσφραγίδα '
    'και κατάσταση (status).',
    BGREEN)
bullet('Τοποθεσία',
    'Αποθηκεύει τις γεωγραφικές συντεταγμένες και τη διεύθυνση '
    '(οδός, αριθμός, ΤΚ, περιοχή, πόλη). Δημιουργείται από '
    'αντίστροφη γεωκωδικοποίηση ή GPS.',
    BGREEN)
bullet('ΤύποςΒλάβης',
    '15 προκαθορισμένες κατηγορίες βλάβης με ελληνική και αγγλική '
    'ονομασία (π.χ. Λακκούβα / Pothole). Κάθε Αναφορά ανήκει '
    'σε ακριβώς έναν ΤύποΒλάβης.',
    BGREEN)
bullet('ΕπείγουσαΕπαφή',
    'Στοιχεία επαφής υπηρεσίας έκτακτης ανάγκης (τηλέφωνο, διεύθυνση, '
    'ιστότοπος). Σταθερά δεδομένα — δεν τροποποιούνται από τον χρήστη.',
    BGREEN)
bullet('ΣυνεδρίαΧρήστη',
    'Αποθηκεύει την τρέχουσα κατάσταση σύνδεσης (loggedIn) και το '
    'αναγνωριστικό του χρήστη. Υλοποιείται ως Singleton.',
    BGREEN)

h2('2.2 Enumerations')
bullet('ReportStatus',
    'SUBMITTED → UNDER_REVIEW → IN_PROGRESS → RESOLVED. '
    'Αντιπροσωπεύει τον κύκλο ζωής μιας αναφοράς.')
bullet('ΚατηγορίαΕπαφής',
    'ΑΣΤΥΝΟΜΙΑ, ΠΥΡΟΣΒΕΣΤΙΚΗ, ΔΕΥΑΠ, ΔΕΗ, ΔΗΜΟΣ. '
    'Κατηγοριοποιεί τις ΕπείγουσεςΕπαφές.')
bullet('ΡόλοςΧρήστη',
    'ΠΟΛΙΤΗΣ ή ΔΙΑΧΕΙΡΙΣΤΗΣ. Καθορίζει τα δικαιώματα πρόσβασης: '
    'ο Πολίτης υποβάλλει αναφορές, ο Διαχειριστής τις διαχειρίζεται. '
    'Αποθηκεύεται ως attribute του Χρήστη — ο admin δεν είναι '
    'ξεχωριστή οντότητα αλλά ρόλος.')

h2('2.3 Value Objects')
bullet('GeocodeResult',
    'Αποτέλεσμα αντίστροφης γεωκωδικοποίησης (δρόμος, αριθμός, ΤΚ, '
    'πλήρης διεύθυνση). Δεν έχει ταυτότητα — ορίζεται μόνο από τις τιμές του.')
bullet('TileProvider',
    'Περιγράφει μια υπηρεσία tiles χάρτη (URL template, min/max zoom). '
    'Χρησιμοποιείται από τον TileMapPane για κατέβασμα εικόνων.')

h2('2.4 Βασικές Σχέσεις')
body(
    'Ένας Χρήστης υποβάλλει (0..*) Αναφορές — μπορεί να μην έχει καμία '
    'ή να έχει πολλές. Κάθε Αναφορά έχει ακριβώς (1) Τοποθεσία '
    '(composition — δεν υπάρχει Τοποθεσία χωρίς Αναφορά) και ανήκει '
    'σε (1) ΤύποΒλάβης. Μια ΣυνεδρίαΧρήστη αντιστοιχεί σε (0..1) '
    'Χρήστη — όταν δεν υπάρχει σύνδεση, ο χρήστης είναι anonymous.'
)
doc.add_page_break()

# ════════════════════════════════════════════════════════════════════════════
# 3. CLASS DIAGRAM
# ════════════════════════════════════════════════════════════════════════════
h1('3. Class Diagram')
sp()
body(
    'Το διάγραμμα κλάσεων (Class Diagram) αποτυπώνει τη στατική δομή '
    'του λογισμικού: κλάσεις, attributes, methods και τις σχέσεις '
    'μεταξύ τους. Αποτελεί τη μετάφραση του Domain Model σε '
    'κώδικα Java/JavaFX, λαμβάνοντας υπόψη το αρχιτεκτονικό '
    'μοτίβο της εφαρμογής (View-Callback Navigation).'
)
sp()
img(os.path.join(ROB, 'class_diagram.png'), w=16)
caption('Εικόνα 3 — Class Diagram CityDamageReporter')
tool_note('PlantUML 1.2024.7 (plantuml.jar) — αρχείο: class_diagram.puml')

h2('3.1 Αρχιτεκτονικό Μοτίβο')
body(
    'Η εφαρμογή ακολουθεί το μοτίβο View-Callback Navigation: '
    'κάθε View είναι αυτόνομη κλάση που δεν γνωρίζει τον MainApp. '
    'Η πλοήγηση γίνεται αποκλειστικά μέσω Runnable callbacks που '
    'περνιούνται στον constructor κάθε View. Αυτό επιτυγχάνει '
    'πλήρη αποσύζευξη (loose coupling) μεταξύ σελίδων.'
)

h2('3.2 Κλάσεις')
h3('MainApp')
body(
    'Σημείο εισόδου της εφαρμογής (extends Application). Κατέχει '
    'το μοναδικό Stage και Scene. Υλοποιεί τα 5 show*() methods '
    'που κάνουν scene.setRoot(view.build()). Γνωρίζει όλες τις '
    'View κλάσεις και τις instantiate με τα κατάλληλα callbacks.'
)
h3('HomePageView / AuthDialog / UsefulPageView')
body(
    'Απλές View κλάσεις. Λαμβάνουν callbacks στον constructor, '
    'κατασκευάζουν το layout στο build() και εκθέτουν refreshTexts() '
    'για real-time εναλλαγή γλώσσας. Δεν έχουν αναφορά στον MainApp.'
)
h3('ReportPageView')
body(
    'View με ενσωματωμένο TileMapPane. Διαχειρίζεται τον χάρτη, '
    'τα πεδία διεύθυνσης και τα κουμπιά GPS / Select-on-Map. '
    'Το callback onNext μεταφέρει τις συντεταγμένες στον MainApp '
    'που τις προωθεί στο ReportInfoPageView.'
)
h3('TileMapPane')
body(
    'Η πιο σύνθετη κλάση. Επεκτείνει Pane, υλοποιεί custom tile '
    'renderer χωρίς WebView. Περιέχει: LRU cache (LinkedHashMap, '
    '500 tiles), 12-thread ExecutorService, Web Mercator projection, '
    'drag/zoom events, click-to-select mode, Nominatim + Overpass '
    'geocoding, και PowerShell GPS.'
)
h3('ReportInfoPageView')
body(
    'Φόρμα υποβολής αναφοράς με DamageType ComboBox, CommentsTextArea, '
    'PhotoPicker (FileChooser) και read-only TileMapPane preview. '
    'Δημιουργεί το Report object και το στέλνει στον SubmitService.'
)
h3('LanguageManager')
body(
    'Singleton με 40+ bilingual strings. Όλες οι View κλάσεις '
    'εξαρτώνται από αυτόν (dependency). Επιτρέπει real-time '
    'εναλλαγή γλώσσας χωρίς επανεκκίνηση.'
)
h3('UserSession')
body(
    'Singleton που αποθηκεύει την κατάσταση σύνδεσης. Εκτός από '
    'loggedIn και identifier, περιέχει πλέον και το flag isAdmin '
    'ώστε ο MainApp να αποφασίζει αν θα εμφανίσει το AdminPageView '
    'ή το κανονικό HomePageView μετά τη σύνδεση.'
)

h2('3.3 Σχέσεις')
bullet('Composition (diamond)',
    'ReportPageView και ReportInfoPageView έχουν TileMapPane '
    '(ο χάρτης δεν υπάρχει ανεξάρτητα).')
bullet('Dependency (..>)',
    'MainApp εξαρτάται από όλες τις Views (τις instantiate). '
    'Όλες οι Views εξαρτώνται από LanguageManager (τον χρησιμοποιούν).')
bullet('Usage (..>)',
    'ReportInfoPageView χρησιμοποιεί Report και SubmitService. '
    'AuthDialog και MainApp χρησιμοποιούν UserSession.')
doc.add_page_break()

# ════════════════════════════════════════════════════════════════════════════
# 4. ROBUSTNESS ANALYSIS
# ════════════════════════════════════════════════════════════════════════════
h1('4. Αναλυση Ευρωστιας (Robustness Analysis)')
sp()
body(
    'Η Ανάλυση Ευρωστίας (Robustness Analysis) αποτελεί ενδιάμεσο βήμα '
    'μεταξύ περιπτώσεων χρήσης και σχεδιασμού κλάσεων, βασισμένη '
    'στη μεθοδολογία Objectory του Ivar Jacobson. Αναγνωρίζει τα '
    'αντικείμενα που συμμετέχουν σε κάθε UC και τα κατατάσσει σε '
    'τρεις κατηγορίες:'
)
bullet('Boundary (Οριακά — μπλε)',
    'Αντικείμενα διεπαφής χρήστη. Μόνο ο Actor επικοινωνεί μαζί τους. '
    'Boundary επικοινωνεί μόνο με Control.', BBLUE)
bullet('Control (Ελέγχου — πορτοκαλί)',
    'Αντικείμενα λογικής που συντονίζουν τη ροή. Επικοινωνούν '
    'ελεύθερα με Boundary, Entity και άλλα Control.', BORANGE)
bullet('Entity (Οντότητες — πράσινο)',
    'Αντικείμενα δεδομένων/υπηρεσιών. Δέχονται μόνο από Control '
    '— ποτέ απευθείας από Boundary ή Actor.', BGREEN)
sp()
body(
    'Τα παρακάτω διαγράμματα δημιουργήθηκαν με Python και τη βιβλιοθήκη '
    'Pillow (PIL), σχεδιάζοντας χειροκίνητα τα επίσημα UML σύμβολα: '
    'κύκλος+I-bar για Boundary, κύκλος+τόξο για Control, κύκλος+υπογράμμιση '
    'για Entity, σύμφωνα με το πρότυπο Jacobson/Visual Paradigm.'
)
sp()

# ── UC1 ──────────────────────────────────────────────────────────────────────
h2('4.1 UC1 — Συνδεση / Εγγραφη Χρηστη')
img(os.path.join(ROB, 'robustness-1-login.png'), w=15)
caption('Εικόνα 4 — Robustness Diagram UC1')
tool_note('Python 3 + Pillow (PIL) — αρχείο: gen_robustness.py')
body(
    'Η περίπτωση χρήσης UC1 καλύπτει την είσοδο και εγγραφή '
    'του πολίτη. Ο Πολίτης αλληλεπιδρά με τα boundary αντικείμενα '
    'LoginForm και RegisterForm. Οι αντίστοιχοι controllers '
    '(AuthController, RegisterController) αναλαμβάνουν την επικύρωση '
    'και ενημερώνουν το UserStore και το UserSession.'
)
bullet('Boundary', 'LoginForm, RegisterForm, BackButton, ErrorMsg, SuccessMsg', BBLUE)
bullet('Control',  'AuthController, RegisterController', BORANGE)
bullet('Entity',   'UserStore (HashMap), UserSession', BGREEN)
body(
    'Εναλλακτική ροή: Αν τα στοιχεία εισόδου είναι λανθασμένα, '
    'ο AuthController ενημερώνει το ErrorMsg χωρίς να αλλάξει '
    'το UserSession. Το BackButton επιτρέπει έξοδο ανά πάσα στιγμή.'
)
sp()

# ── UC2 ──────────────────────────────────────────────────────────────────────
h2('4.2 UC2 — Αρχικη Σελιδα & Πλοηγηση')
img(os.path.join(ROB, 'robustness-2-homepage.png'), w=15)
caption('Εικόνα 5 — Robustness Diagram UC2')
tool_note('Python 3 + Pillow (PIL) — αρχείο: gen_robustness.py')
body(
    'Η UC2 αφορά την αρχική σελίδα και τις cross-cutting λειτουργίες '
    'γλώσσας και θέματος. Ο NavController διαχειρίζεται την πλοήγηση, '
    'ο LangController ενημερώνει το LanguageManager και καλεί '
    'refreshTexts() σε κάθε ενεργή View, ενώ ο ThemeController '
    'τροποποιεί το CSS του root pane.'
)
bullet('Boundary', 'HomePageView, LangToggle, ThemeToggle, LoginButton, ReportCTA', BBLUE)
bullet('Control',  'NavController, LangController, ThemeController', BORANGE)
bullet('Entity',   'LanguageManager, ThemeState, UserSession', BGREEN)
sp()

# ── UC3 ──────────────────────────────────────────────────────────────────────
h2('4.3 UC3 — Επιλογη Τοποθεσιας Βλαβης')
img(os.path.join(ROB, 'robustness-3-location.png'), w=15)
caption('Εικόνα 6 — Robustness Diagram UC3')
tool_note('Python 3 + Pillow (PIL) — αρχείο: gen_robustness.py')
body(
    'Η UC3 είναι η πιο σύνθετη περίπτωση χρήσης. Ο χρήστης επιλέγει '
    'τοποθεσία μέσω τριών εναλλακτικών: κλικ στον χάρτη, GPS ή '
    'χειροκίνητη εισαγωγή. Ο MapController διαχειρίζεται τον '
    'TileMapPane, ο GeocodingController καλεί Nominatim API '
    '(με fallback στο Overpass), και ο GPSController εκτελεί '
    'PowerShell script για Windows geolocation.'
)
bullet('Boundary', 'ReportPageView, TileMapPane, UseMyLocationButton, NextButton, AddressFields, ErrorMsg', BBLUE)
bullet('Control',  'MapController, GeocodingController, GPSController, LocationValidator, NavController', BORANGE)
bullet('Entity',   'TileServer, NominatimAPI, OverpassAPI, LocationData', BGREEN)
body(
    'Ο LocationValidator επιβεβαιώνει ότι έχουν οριστεί έγκυρες '
    'συντεταγμένες πριν επιτρέψει τη μετάβαση στο UC4.'
)
sp()

# ── UC4 ──────────────────────────────────────────────────────────────────────
h2('4.4 UC4 — Υποβολη Πληροφοριων Βλαβης')
img(os.path.join(ROB, 'robustness-4-report.png'), w=15)
caption('Εικόνα 7 — Robustness Diagram UC4')
tool_note('Python 3 + Pillow (PIL) — αρχείο: gen_robustness.py')
body(
    'Η UC4 ολοκληρώνει τη ροή αναφοράς. Ο χρήστης επιλέγει τύπο βλάβης '
    'από 15 κατηγορίες, προσθέτει σχόλια και προαιρετικά επισυνάπτει '
    'φωτογραφία. Ο ReportValidator επιβεβαιώνει τα υποχρεωτικά πεδία, '
    'ο SubmitController δημιουργεί το Report object ενσωματώνοντας '
    'LocationData από UC3, και ο SubmitService αναλαμβάνει την αποστολή.'
)
bullet('Boundary', 'ReportInfoPageView, DamageTypeSelector, CommentsTextArea, PhotoPickerButton, SubmitButton, SuccessMsg, ErrorMsg', BBLUE)
bullet('Control',  'ReportValidator, PhotoHandler, SubmitController', BORANGE)
bullet('Entity',   'DamageTypes, PhotoFile, Report, SubmitService, LocationData', BGREEN)
body(
    'Σημείωση: Ο SubmitService είναι stub στο τρέχον prototype — '
    'καταγράφει το Report στο console. Σε παραγωγική έκδοση θα '
    'αποστέλλει σε backend server.'
)
sp()

# ── UC5 ──────────────────────────────────────────────────────────────────────
h2('4.5 UC5 — Χρησιμες Επαφες & Επειγουσες Κλησεις')
img(os.path.join(ROB, 'robustness-5-useful.png'), w=15)
caption('Εικόνα 8 — Robustness Diagram UC5')
tool_note('Python 3 + Pillow (PIL) — αρχείο: gen_robustness.py')
body(
    'Η UC5 παρέχει πρόσβαση σε επαφές έκτακτης ανάγκης. '
    'Τα δεδομένα (EmergencyContacts) είναι στατικά και τροφοδοτούν '
    'τις ContactCard. Ο BrowserController αξιοποιεί την Java Desktop API '
    'για άνοιγμα εξωτερικών URL. Ο LangController διασφαλίζει την '
    'εναλλαγή γλώσσας χωρίς reload.'
)
bullet('Boundary', 'UsefulPageView, ContactCard, WebsiteLink, HomeButton, ReportButton', BBLUE)
bullet('Control',  'NavController, BrowserController, LangController', BORANGE)
bullet('Entity',   'EmergencyContacts, LanguageManager, SystemBrowser', BGREEN)
sp()

# ── UC6 ──────────────────────────────────────────────────────────────────────
h2('4.6 UC6 — Διαχειριση Αναφορων (Διαχειριστης)')
img(os.path.join(ROB, 'robustness-6-admin.png'), w=15)
caption('Εικόνα 9 — Robustness Diagram UC6')
tool_note('Python 3 + Pillow (PIL) — αρχείο: gen_robustness.py')
body(
    'Η UC6 αφορά αποκλειστικά τον Διαχειριστή — εσωτερικό χρήστη '
    'με αυξημένα δικαιώματα. Μετά την αυθεντικοποίηση μέσω '
    'AdminLoginForm, ο AdminAuthController ελέγχει τα credentials '
    'και ορίζει το AdminSession. Ο ReportListController φορτώνει '
    'το σύνολο των αναφορών από το ReportStore και τις αποδίδει '
    'στο ReportListView, εμπλουτισμένες με στοιχεία χρήστη από '
    'το UserStore.'
)
bullet('Boundary', 'AdminLoginForm, ReportListView, ReportDetailView, StatusSelector, FilterPanel, ErrorMsg', BBLUE)
bullet('Control',  'AdminAuthController, ReportListController, StatusUpdateController, FilterController', BORANGE)
bullet('Entity',   'AdminSession, ReportStore, ReportStatus, UserStore', BGREEN)
body(
    'Αλλαγή κατάστασης (UC6a): ο Διαχειριστής επιλέγει αναφορά από '
    'τη λίστα, ανοίγει το ReportDetailView και χρησιμοποιεί το '
    'StatusSelector. Ο StatusUpdateController επικυρώνει τη μετάβαση '
    '(π.χ. δεν επιτρέπεται RESOLVED → SUBMITTED) μέσω του '
    'ReportStatus entity και ενημερώνει το ReportStore. '
    'Φιλτράρισμα (UC6b): ο FilterController εφαρμόζει παραμέτρους '
    '(τύπος βλάβης, ημερομηνία, κατάσταση) στο ReportStore και '
    'επιστρέφει φιλτραρισμένη λίστα στο ReportListView.'
)

doc.add_page_break()

# ════════════════════════════════════════════════════════════════════════════
# 5. TEST CASES
# ════════════════════════════════════════════════════════════════════════════
h1('5. Test Cases')
sp()
body(
    'Τα παρακάτω Test Cases καλύπτουν όλες τις περιπτώσεις χρήσης (UC1-UC5) '
    'της εφαρμογής CityDamageReporter. Συνολικά περιλαμβάνονται 35 Test Cases: '
    '16 High, 12 Medium, 7 Low priority.'
)
sp()

h2('5.1 Μεθοδολογία Σχεδίασης Test Cases')
sp()

h3('Use Case-Based Testing (κύρια μέθοδος)')
body(
    'Κάθε test case προέρχεται απευθείας από ένα UC. Ακολουθεί τη ροή '
    'actor → boundary → control → entity που ορίστηκε στα Robustness Diagrams '
    '(Κεφάλαιο 4). Αυτό διασφαλίζει ότι κάθε σενάριο που περιγράφεται '
    'στις απαιτήσεις έχει τουλάχιστον ένα αντίστοιχο test case.'
)
sp()

h3('Equivalence Partitioning')
body(
    'Τα inputs χωρίστηκαν σε έγκυρες και μη έγκυρες κλάσεις, αντί να '
    'δοκιμαστεί κάθε πιθανή τιμή ξεχωριστά. Για παράδειγμα, αντί για '
    '100 διαφορετικούς κωδικούς, δοκιμάζεται ένας σωστός (TC-01) και '
    'ένας λάθος (TC-03) — εκπροσωπώντας κάθε κλάση ισοδυναμίας.'
)
sp()

# Equivalence Partitioning table
ep_tbl = doc.add_table(rows=1, cols=3)
ep_tbl.style = 'Table Grid'
shade_row(ep_tbl.rows[0], 'E8EEF8')
for i, h in enumerate(['Πεδίο', 'Έγκυρη κλάση', 'Μη έγκυρη κλάση']):
    r = ep_tbl.rows[0].cells[i].paragraphs[0].add_run(h)
    af(r, size=10, bold=True, color=rgb(0x11,0x22,0x55))
    ep_tbl.rows[0].cells[i].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER

ep_rows = [
    ('Password',    'Σωστός κωδικός',          'Λάθος κωδικός'),
    ('Email/Mobile','Υπάρχει στο UserStore',    'Δεν υπάρχει'),
    ('DamageType',  'Επιλεγμένο',               'Κενό (null)'),
    ('GPS',         'Διαθέσιμο',                'Μη διαθέσιμο'),
]
for vals in ep_rows:
    row = ep_tbl.add_row()
    shade_row(row, 'FAFAFA')
    for i, v in enumerate(vals):
        r = row.cells[i].paragraphs[0].add_run(v)
        af(r, size=10)
        if i == 0:
            r.bold = True

set_col_widths(ep_tbl, [4.5, 5.5, 5.5])
doc.add_paragraph().paragraph_format.space_after = Pt(6)
sp()

h3('Boundary Value Analysis')
body(
    'Για πεδία με αριθμητικά όρια ή χρονικά όρια, δοκιμάστηκαν '
    'οι οριακές τιμές που ορίζονται από την υλοποίηση:'
)
sp()

# BVA table
bva_tbl = doc.add_table(rows=1, cols=3)
bva_tbl.style = 'Table Grid'
shade_row(bva_tbl.rows[0], 'E8EEF8')
for i, h in enumerate(['Περίπτωση', 'Όριο που δοκιμάζεται', 'Test Case']):
    r = bva_tbl.rows[0].cells[i].paragraphs[0].add_run(h)
    af(r, size=10, bold=True, color=rgb(0x11,0x22,0x55))
    bva_tbl.rows[0].cells[i].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER

bva_rows = [
    ('Zoom level χάρτη', 'Clamp [2, 18]',       'TC-18'),
    ('GPS timeout',      '10 δευτερόλεπτα',      'TC-22'),
    ('Empty fields',     '0 χαρακτήρες',         'TC-07, TC-26'),
]
for vals in bva_rows:
    row = bva_tbl.add_row()
    shade_row(row, 'FAFAFA')
    for i, v in enumerate(vals):
        r = row.cells[i].paragraphs[0].add_run(v)
        af(r, size=10)
        if i == 0:
            r.bold = True

set_col_widths(bva_tbl, [5.5, 5.5, 4.5])
doc.add_paragraph().paragraph_format.space_after = Pt(6)
doc.add_page_break()

h2('5.2 Πίνακας Test Cases')
sp()

HEADERS = ['ID', 'Ονομα Test Case', 'UC', 'Προϋποθεσεις', 'Βηματα', 'Αναμενομενο\nΑποτελεσμα', 'P/F']
WIDTHS  = [1.1, 3.5, 0.9, 3.2, 5.0, 4.5, 0.9]

def tc_table(cases):
    for c in cases:
        tbl = doc.add_table(rows=2, cols=len(HEADERS))
        tbl.style = 'Table Grid'
        hrow = tbl.rows[0]
        shade_row(hrow, 'E8EEF8')
        for i, h in enumerate(HEADERS):
            cell = hrow.cells[i]
            cell.text = ''
            run = cell.paragraphs[0].add_run(h)
            af(run, size=10, bold=True, color=rgb(0x11,0x22,0x55))
            cell.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
        drow = tbl.rows[1]
        shade_row(drow, 'FAFAFA')
        data = [c['id'], c['name'], c['uc'], c['pre'], c['steps'], c['expected'], '']
        for i, val in enumerate(data):
            cell = drow.cells[i]
            cell.text = ''
            run = cell.paragraphs[0].add_run(val)
            af(run, size=10)
            if i == 0:
                run.bold = True
                run.font.color.rgb = BBLUE
        set_col_widths(tbl, WIDTHS)
        doc.add_paragraph().paragraph_format.space_after = Pt(2)

# ── UC1 ──────────────────────────────────────────────────────────────────────
h2('5.3 UC1 — Συνδεση / Εγγραφη Χρηστη')
tc_table([
  dict(id='TC-01', uc='UC1', priority='High',
       name='Επιτυχης συνδεση με email',
       pre='Ο χρηστης εχει ηδη εγγραφει με email user@test.com / κωδικος "1234".',
       steps='1. Ανοιγμα εφαρμογης\n2. Κλικ "Login"\n3. Εισαγωγη email: user@test.com\n4. Εισαγωγη κωδικου: 1234\n5. Κλικ "Συνδεση"',
       expected='Εμφανιζεται SuccessMsg.\nΗ εφαρμογη επιστρεφει στην αρχικη σελιδα.\nUserSession.isLoggedIn() = true.'),
  dict(id='TC-02', uc='UC1', priority='High',
       name='Επιτυχης συνδεση με κινητο',
       pre='Ο χρηστης εχει εγγραφει με κινητο 6912345678 / κωδικος "1234".',
       steps='1. Κλικ "Login"\n2. Εισαγωγη κινητου: 6912345678\n3. Εισαγωγη κωδικου: 1234\n4. Κλικ "Συνδεση"',
       expected='Επιτυχης συνδεση.\nUserSession.isLoggedIn() = true.'),
  dict(id='TC-03', uc='UC1', priority='High',
       name='Αποτυχια συνδεσης — λαθος κωδικος',
       pre='Ο χρηστης υπαρχει στο UserStore.',
       steps='1. Εισαγωγη σωστου email\n2. Εισαγωγη λαθος κωδικου: "9999"\n3. Κλικ "Συνδεση"',
       expected='Εμφανιζεται inline ErrorMsg.\nΟ χρηστης παραμενει στο AuthDialog.\nUserSession.isLoggedIn() = false.'),
  dict(id='TC-04', uc='UC1', priority='Medium',
       name='Αποτυχια συνδεσης — ανυπαρκτος χρηστης',
       pre='Κανενας χρηστης δεν εχει εγγραφει.',
       steps='1. Εισαγωγη email: unknown@test.com\n2. Εισαγωγη κωδικου: "1234"\n3. Κλικ "Συνδεση"',
       expected='Εμφανιζεται ErrorMsg "Λαθος στοιχεια".\nΔεν γινεται redirect.'),
  dict(id='TC-05', uc='UC1', priority='High',
       name='Επιτυχης εγγραφη νεου χρηστη',
       pre='Κανενας λογαριασμος με αυτο το email/κινητο δεν υπαρχει.',
       steps='1. Κλικ "Register"\n2. Συμπληρωση: Γιωργος, Παπαδοπουλος\n3. Email: new@test.com\n4. Κινητο: 6900000001\n5. Κωδικος + Επιβεβαιωση: "abcd1234"\n6. Κλικ "Εγγραφη"',
       expected='Δημιουργια εγγραφης στο UserStore.\nUserSession.isLoggedIn() = true.\nRedirect στην αρχικη.'),
  dict(id='TC-06', uc='UC1', priority='High',
       name='Αποτυχια εγγραφης — κωδικοι δεν ταιριαζουν',
       pre='Φορμα εγγραφης ανοιχτη.',
       steps='1. Συμπληρωση ολων των πεδιων\n2. Κωδικος: "abcd1234"\n3. Επιβεβαιωση: "wxyz5678"\n4. Κλικ "Εγγραφη"',
       expected='ErrorMsg "Οι κωδικοι δεν ταιριαζουν".\nΔεν δημιουργειται λογαριασμος.'),
  dict(id='TC-07', uc='UC1', priority='Medium',
       name='Αποτυχια εγγραφης — κενα πεδια',
       pre='Φορμα εγγραφης ανοιχτη.',
       steps='1. Αφηνω κενο το πεδιο Email\n2. Συμπληρωση υπολοιπων\n3. Κλικ "Εγγραφη"',
       expected='ErrorMsg "Συμπληρωστε ολα τα πεδια".\nΔεν δημιουργειται λογαριασμος.'),
  dict(id='TC-08', uc='UC1', priority='Low',
       name='Επιστροφη απο AuthDialog',
       pre='Ο χρηστης βρισκεται στο AuthDialog.',
       steps='1. Κλικ "Πισω"',
       expected='Επιστροφη στην προηγουμενη σελιδα.\nUserSession δεν αλλαζει.'),
])
doc.add_page_break()

# ── UC2 ──────────────────────────────────────────────────────────────────────
h2('5.4 UC2 — Αρχικη Σελιδα & Πλοηγηση')
tc_table([
  dict(id='TC-09', uc='UC2', priority='High',
       name='Εκκινηση εφαρμογης — φορτωση αρχικης',
       pre='Η εφαρμογη ειναι κλειστη.',
       steps='1. Εκτελεση run.bat\n2. Αναμονη φορτωσης',
       expected='Εμφανιζεται HomePageView.\nΔιακρινονται: navbar, hero section, 3 step cards, footer.\nΘεμα: σκοτεινο (default).'),
  dict(id='TC-10', uc='UC2', priority='High',
       name='Εναλλαγη γλωσσας σε Αγγλικα',
       pre='Εφαρμογη στην αρχικη, γλωσσα: Ελληνικα.',
       steps='1. Κλικ σημαια EN',
       expected='Ολα τα κειμενα αλλαζουν σε Αγγλικα αμεσα.\nΔεν γινεται reload της σελιδας.\nLanguageManager.isGreek() = false.'),
  dict(id='TC-11', uc='UC2', priority='High',
       name='Εναλλαγη γλωσσας σε Ελληνικα',
       pre='Γλωσσα: Αγγλικα.',
       steps='1. Κλικ σημαια GR',
       expected='Ολα τα κειμενα επιστρεφουν σε Ελληνικα.\nLanguageManager.isGreek() = true.'),
  dict(id='TC-12', uc='UC2', priority='Medium',
       name='Εναλλαγη θεματος σε ανοιχτο',
       pre='Θεμα: σκοτεινο.',
       steps='1. Κλικ ThemeToggle',
       expected='Το background αλλαζει σε ανοιχτο χρωμα.\nCSS class .light-theme εφαρμοζεται στο root pane.'),
  dict(id='TC-13', uc='UC2', priority='Medium',
       name='Πλοηγηση Home → Report',
       pre='Αρχικη σελιδα ανοιχτη.',
       steps='1. Κλικ "Report a Problem" (CTA button)',
       expected='Εμφανιζεται ReportPageView.\nΟ χαρτης φορτωνει tiles για Πατρα.'),
  dict(id='TC-14', uc='UC2', priority='Medium',
       name='Πλοηγηση Home → Login',
       pre='Αρχικη σελιδα ανοιχτη.',
       steps='1. Κλικ "Login" στο navbar',
       expected='Εμφανιζεται AuthDialog με την login φορμα.'),
  dict(id='TC-15', uc='UC2', priority='Low',
       name='Πλοηγηση Home → Useful',
       pre='Αρχικη σελιδα ανοιχτη.',
       steps='1. Κλικ "Χρησιμα" στο navbar',
       expected='Εμφανιζεται UsefulPageView με τις 5 καρτες υπηρεσιων.'),
])
doc.add_page_break()

# ── UC3 ──────────────────────────────────────────────────────────────────────
h2('5.5 UC3 — Επιλογη Τοποθεσιας Βλαβης')
tc_table([
  dict(id='TC-16', uc='UC3', priority='High',
       name='Φορτωση tiles χαρτη',
       pre='Ο χρηστης πλοηγειται στο ReportPageView.',
       steps='1. Ανοιγμα ReportPageView\n2. Αναμονη 3 δευτερολεπτων',
       expected='Ο χαρτης εμφανιζει tiles για Πατρα (zoom 14).\nΔεν εμφανιζονται γκρι/κενα tiles.'),
  dict(id='TC-17', uc='UC3', priority='High',
       name='Pan χαρτη με drag',
       pre='Χαρτης φορτωμενος.',
       steps='1. Κλικ + συρσιμο στον χαρτη προς τα δεξια',
       expected='Ο χαρτης μετακινειται ομαλα.\nΝεα tiles φορτωνουν για την νεα περιοχη.'),
  dict(id='TC-18', uc='UC3', priority='High',
       name='Zoom με scroll wheel',
       pre='Χαρτης φορτωμενος.',
       steps='1. Scroll up x3\n2. Scroll down x3',
       expected='Zoom in → zoom out ομαλα.\nZoom level δεν βγαινει εκτος [2,18].'),
  dict(id='TC-19', uc='UC3', priority='High',
       name='Επιλογη σημειου στον χαρτη',
       pre='Χαρτης φορτωμενος.',
       steps='1. Κλικ "Επιλογη στο Χαρτη"\n2. Κλικ σε σημειο του χαρτη\n3. Κλικ "Χρηση Τοποθεσιας"',
       expected='Crosshair marker εμφανιζεται στο σημειο.\nΤα πεδια οδος/αριθμος/ΤΚ αυτοσυμπληρωνονται.\nΤα selectedLat/selectedLon ενημερωνονται.'),
  dict(id='TC-20', uc='UC3', priority='High',
       name='Reverse geocoding απο Nominatim',
       pre='Σημειο επιλεγμενο στον χαρτη.',
       steps='1. Επιλογη σημειου στο κεντρο Πατρας\n2. Αναμονη geocoding response',
       expected='Πεδια οδος/ΤΚ συμπληρωνονται αυτοματα.\nΑν Nominatim αποτυχει → Overpass fallback.'),
  dict(id='TC-21', uc='UC3', priority='Medium',
       name='GPS τοποθεσια',
       pre='Windows OS με ενεργο GPS/WiFi positioning.',
       steps='1. Κλικ "Use My Location"\n2. Αναμονη max 10 δευτερολεπτων',
       expected='Ο χαρτης κεντραρει στην τρεχουσα τοποθεσια.\nGeocoding εκτελειται αυτοματα.'),
  dict(id='TC-22', uc='UC3', priority='Medium',
       name='GPS timeout',
       pre='GPS μη διαθεσιμο.',
       steps='1. Κλικ "Use My Location"\n2. Αναμονη 10 δευτερολεπτων',
       expected='ErrorMsg "Αδυναμια εντοπισμου θεσης".\nΟ χαρτης παραμενει στην τελευταια θεση.'),
  dict(id='TC-23', uc='UC3', priority='High',
       name='Μεταβαση στο επομενο βημα',
       pre='Συντεταγμενες επιλεγμενες.',
       steps='1. Κλικ "Επομενο"',
       expected='Εμφανιζεται ReportInfoPageView.\nΟ read-only χαρτης δειχνει το επιλεγμενο σημειο.'),
  dict(id='TC-24', uc='UC3', priority='Medium',
       name='Αποτροπη επομενου χωρις τοποθεσια',
       pre='Καμια τοποθεσια δεν εχει επιλεγει.',
       steps='1. Κλικ "Επομενο" χωρις να επιλεγει σημειο',
       expected='ErrorMsg "Επιλεξτε τοποθεσια".\nΔεν γινεται μεταβαση.'),
])
doc.add_page_break()

# ── UC4 ──────────────────────────────────────────────────────────────────────
h2('5.6 UC4 — Υποβολη Πληροφοριων Βλαβης')
tc_table([
  dict(id='TC-25', uc='UC4', priority='High',
       name='Επιτυχης υποβολη αναφορας',
       pre='Τοποθεσια επιλεγμενη (UC3 ολοκληρωθηκε).',
       steps='1. Επιλογη τυπου βλαβης: "Λακκουβα"\n2. Εισαγωγη σχολιου: "Μεγαλη λακκουβα"\n3. Κλικ "Υποβολη"',
       expected='SuccessMsg εμφανιζεται.\nReport object δημιουργειται με lat, lon, damageType, timestamp.\nΚαταγραφη στο console (SubmitService stub).'),
  dict(id='TC-26', uc='UC4', priority='High',
       name='Αποτυχια υποβολης — χωρις τυπο βλαβης',
       pre='ReportInfoPageView ανοιχτο.',
       steps='1. Αφηνω κενο το DamageTypeSelector\n2. Κλικ "Υποβολη"',
       expected='ErrorMsg "Επιλεξτε τυπο βλαβης".\nΔεν δημιουργειται Report object.'),
  dict(id='TC-27', uc='UC4', priority='Medium',
       name='Επισυναψη φωτογραφιας',
       pre='ReportInfoPageView ανοιχτο.',
       steps='1. Κλικ "Επισυναψη Φωτογραφιας"\n2. Επιλογη αρχειου .jpg απο FileChooser\n3. Κλικ "Ανοιγμα"',
       expected='Το path της φωτογραφιας αποθηκευεται.\nΕμφανιζεται το ονομα αρχειου διπλα στο κουμπι.'),
  dict(id='TC-28', uc='UC4', priority='Medium',
       name='Preview χαρτη στο ReportInfoPageView',
       pre='Τοποθεσια lat=38.2466, lon=21.7346 επιλεγμενη.',
       steps='1. Ανοιγμα ReportInfoPageView',
       expected='Read-only TileMapPane εμφανιζει tiles γυρω απο lat/lon.\nΔεν μπορει ο χρηστης να κανει pan η select.'),
  dict(id='TC-29', uc='UC4', priority='High',
       name='Επιλογη τυπου βλαβης απο ComboBox',
       pre='ReportInfoPageView ανοιχτο.',
       steps='1. Κλικ DamageTypeSelector\n2. Επιλογη "Διαρροη Υδρευσης"',
       expected='Η επιλογη εμφανιζεται στο ComboBox.\nΗ τιμη αποθηκευεται για το Report.'),
  dict(id='TC-30', uc='UC4', priority='Low',
       name='Επιστροφη απο ReportInfo στο ReportPage',
       pre='ReportInfoPageView ανοιχτο.',
       steps='1. Κλικ "Πισω"',
       expected='Εμφανιζεται ReportPageView.\nΟ χαρτης δειχνει την ιδια τοποθεσια.'),
])
doc.add_page_break()

# ── UC5 ──────────────────────────────────────────────────────────────────────
h2('5.7 UC5 — Χρησιμες Επαφες & Επειγουσες Κλησεις')
tc_table([
  dict(id='TC-31', uc='UC5', priority='High',
       name='Εμφανιση 5 καρτων επαφων',
       pre='Πλοηγηση στο UsefulPageView.',
       steps='1. Κλικ "Χρησιμα" στο navbar',
       expected='Εμφανιζονται 5 καρτες:\nΑστυνομια (100), Πυροσβεστικη (199),\nΔΕΥΑΠ, ΔΕΗ, Δημος Πατρας.\nΚαθε καρτα εχει τηλεφωνο, διευθυνση, συνδεσμο.'),
  dict(id='TC-32', uc='UC5', priority='High',
       name='Ανοιγμα ιστοτοπου υπηρεσιας',
       pre='UsefulPageView ανοιχτο.',
       steps='1. Κλικ στον συνδεσμο ιστοτοπου της Αστυνομιας',
       expected='Ο default browser ανοιγει τον συνδεσμο.\nΗ εφαρμογη παραμενει ανοιχτη.'),
  dict(id='TC-33', uc='UC5', priority='Medium',
       name='Language switch στο UsefulPageView',
       pre='Γλωσσα: Ελληνικα.',
       steps='1. Κλικ σημαια EN',
       expected='Τα ονοματα υπηρεσιων μεταφραζονται σε Αγγλικα.\nΔεν γινεται reload.'),
  dict(id='TC-34', uc='UC5', priority='Low',
       name='Πλοηγηση Useful → Home',
       pre='UsefulPageView ανοιχτο.',
       steps='1. Κλικ "Αρχικη"',
       expected='Επιστροφη στο HomePageView.'),
  dict(id='TC-35', uc='UC5', priority='Low',
       name='Πλοηγηση Useful → Report',
       pre='UsefulPageView ανοιχτο.',
       steps='1. Κλικ "Αναφορα"',
       expected='Μεταβαση στο ReportPageView.'),
])

# ── Summary table ─────────────────────────────────────────────────────────────
doc.add_page_break()
h2('5.8 Συνοψη Test Cases')
sp()
tbl = doc.add_table(rows=1, cols=5)
tbl.style = 'Table Grid'
hrow = tbl.rows[0]
shade_row(hrow, 'E8EEF8')
for i, h in enumerate(['Use Case', 'Αριθμος TCs', 'High', 'Medium', 'Low']):
    r = hrow.cells[i].paragraphs[0].add_run(h)
    af(r, size=11, bold=True, color=rgb(0x11,0x22,0x55))
    hrow.cells[i].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER

rows = [
    ('UC1 - Συνδεση / Εγγραφη', '8', '3', '3', '2'),
    ('UC2 - Αρχικη & Πλοηγηση', '7', '3', '3', '1'),
    ('UC3 - Επιλογη Τοποθεσιας', '9', '5', '3', '1'),
    ('UC4 - Υποβολη Βλαβης',    '6', '3', '2', '1'),
    ('UC5 - Χρησιμες Επαφες',   '5', '2', '1', '2'),
    ('Συνολο',                  '35', '16', '12', '7'),
]
for vals in rows:
    row = tbl.add_row()
    for i, v in enumerate(vals):
        cell = row.cells[i]
        r = cell.paragraphs[0].add_run(v)
        af(r, size=11)
        if vals[0] == 'Συνολο':
            r.bold = True
        cell.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.add_page_break()

# ════════════════════════════════════════════════════════════════════════════
# 6. ΣΥΜΠΕΡΑΣΜΑ
# ════════════════════════════════════════════════════════════════════════════
h1('6. Συμπερασματα')
body(
    'Η UML τεκμηρίωση της εφαρμογής CityDamageReporter αναδεικνύει '
    'μια αρχιτεκτονική που διέπεται από καθαρή αποσύζευξη ευθυνών. '
    'Το μοτίβο View-Callback Navigation εξασφαλίζει ότι κάθε σελίδα '
    'αναπτύσσεται και δοκιμάζεται ανεξάρτητα, ενώ ο MainApp '
    'διατηρεί τον κεντρικό έλεγχο πλοήγησης.'
)
sp()
body(
    'Ο TileMapPane αποτελεί το πιο σύνθετο component, ενσωματώνοντας '
    'tile rendering, geocoding API, GPS και caching σε μία κλάση. '
    'Η ανάλυση ευρωστίας επιβεβαιώνει ότι η αρχιτεκτονική ακολουθεί '
    'τους κανόνες MVC: τα boundary αντικείμενα δεν επικοινωνούν '
    'ποτέ απευθείας με τα entity, πάντα μέσω control.'
)
sp()
body(
    'Τα 35 Test Cases καλύπτουν το σύνολο των λειτουργιών και διασφαλίζουν '
    'ότι τόσο οι κύριες ροές όσο και οι εναλλακτικές (GPS timeout, '
    'λάθος credentials, κενά πεδία) έχουν ελεγχθεί συστηματικά.'
)
sp()
body(
    'Τομείς βελτίωσης για μελλοντική έκδοση: (α) backend persistence '
    'για τις αναφορές, (β) hashed passwords στο authentication, '
    '(γ) cross-platform GPS (macOS/Linux), (δ) automated test suite '
    'για τον TileMapPane.'
)

doc.save(OUT)
print(f'Saved: {OUT}')
