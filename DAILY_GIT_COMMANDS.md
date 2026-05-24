# Daily Git Commands — CityDamageReporter
> Αντέγραψε και τρέξε τις εντολές της ημέρας σου. Μην αλλάξεις τα commit messages.
> Πριν από κάθε `git add` έχεις ήδη κάνει τις αλλαγές στον κώδικα.

---

## ═══════════════════════════════════
## LEAD — branch: feature/core
## ═══════════════════════════════════

### Μέρα 0 — Setup (ΜΟΝΟ Ο LEAD το κάνει αυτό)
```bash
git checkout main
git pull origin main

git checkout -b develop
git push -u origin develop

git checkout -b feature/core
git push -u origin feature/core

git checkout develop
git checkout -b feature/homepage
git push -u origin feature/homepage

git checkout develop
git checkout -b feature/auth
git push -u origin feature/auth

git checkout develop
git checkout -b feature/map
git push -u origin feature/map

git checkout develop
git checkout -b feature/report
git push -u origin feature/report

git checkout feature/core
```

---

### Μέρα 1 — Push 1
```bash
# Αλλαγές στο: src/com/citydamage/app/MainApp.java
git add src/com/citydamage/app/MainApp.java
git commit -m "feat(app): MainApp entry point, primary Stage setup"

# Αλλαγές στο: src/com/citydamage/app/MainApp.java
git add src/com/citydamage/app/MainApp.java
git commit -m "feat(app): showHomePage() stub with callback signatures"

git push origin feature/core
```

### Μέρα 1 — Push 2
```bash
# Αλλαγές στο: src/com/citydamage/app/LanguageManager.java
git add src/com/citydamage/app/LanguageManager.java
git commit -m "feat(lang): LanguageManager singleton, isGreek() / setGreek()"

# Αλλαγές στο: resources/css/styles.css
git add resources/css/styles.css
git commit -m "chore(css): styles.css created, root-pane base dark background"

git push origin feature/core
```

---

### Μέρα 2 — Push 3
```bash
# Αλλαγές στο: resources/css/styles.css
git add resources/css/styles.css
git commit -m "feat(css): navbar styles — background, link hover, height"

# Αλλαγές στο: resources/css/styles.css
git add resources/css/styles.css
git commit -m "feat(css): hero section styles — title, subtitle, CTA button"

# Αλλαγές στο: src/com/citydamage/app/LanguageManager.java
git add src/com/citydamage/app/LanguageManager.java
git commit -m "feat(lang): add homepage strings — nav_home, hero_title, hero_subtitle, cta_button"

git push origin feature/core
```

---

### Μέρα 3 — Push 4
```bash
# Αλλαγές στο: src/com/citydamage/app/MainApp.java
git add src/com/citydamage/app/MainApp.java
git commit -m "feat(app): scene.setRoot() navigation — all 5 show*() methods implemented"

# Αλλαγές στο: src/com/citydamage/app/LanguageManager.java
git add src/com/citydamage/app/LanguageManager.java
git commit -m "feat(lang): add 8 auth strings — login_title, register_title, email_label, password_label"

# Αλλαγές στο: resources/css/styles.css
git add resources/css/styles.css
git commit -m "feat(css): form field styles — text-field, password-field, submit-button, error-label"

git push origin feature/core
```

---

### Μέρα 4 — Push 5  ⚠️ MERGE DAY
```bash
# Βήμα 1: Κάνε τις δικές σου αλλαγές και commit
# Αλλαγές στο: resources/css/styles.css
git add resources/css/styles.css
git commit -m "fix(css): missing card-shadow and form-card styles found during integration"

# Αλλαγές στο: src/com/citydamage/app/LanguageManager.java
git add src/com/citydamage/app/LanguageManager.java
git commit -m "feat(lang): add missing strings discovered after integration — how_it_works, steps, footer"

git push origin feature/core

# Βήμα 2: Merge feature/homepage → develop
git checkout develop
git pull origin develop
git merge --no-ff feature/homepage -m "merge: feature/homepage into develop"
git push origin develop

# Βήμα 3: Merge feature/auth → develop
git merge --no-ff feature/auth -m "merge: feature/auth into develop"
git push origin develop

# Βήμα 4: Επιστροφή στο branch σου
git checkout feature/core
```

---

### Μέρα 5 — Push 6
```bash
# Αλλαγές στο: src/com/citydamage/app/MainApp.java
git add src/com/citydamage/app/MainApp.java
git commit -m "feat(app): LangController — setGreek() triggers refreshTexts on active view"

# Αλλαγές στο: resources/css/styles.css
git add resources/css/styles.css
git commit -m "feat(css): light-theme overrides — .root-pane.light-theme color palette"

# Αλλαγές στο: src/com/citydamage/app/LanguageManager.java
git add src/com/citydamage/app/LanguageManager.java
git commit -m "feat(lang): add 10 map and report strings — select_location, use_gps, next_button"

git push origin feature/core
```

---

### Μέρα 6 — Push 7  ⚠️ MERGE DAY
```bash
# Βήμα 1: Αλλαγές + commits
# Αλλαγές στο: resources/css/styles.css
git add resources/css/styles.css
git commit -m "fix(css): report page split layout, map pane sizing after integration"

# Αλλαγές στο: src/com/citydamage/app/LanguageManager.java
git add src/com/citydamage/app/LanguageManager.java
git commit -m "feat(lang): add 12 remaining strings found during full-app testing"

git push origin feature/core

# Βήμα 2: Merge feature/map → develop
git checkout develop
git pull origin develop
git merge --no-ff feature/map -m "merge: feature/map into develop"
git push origin develop

# Βήμα 3: Merge feature/report → develop
git merge --no-ff feature/report -m "merge: feature/report into develop"
git push origin develop

# Βήμα 4: Επιστροφή
git checkout feature/core
```

---

### Μέρα 7 — Push 8 + Final Merge
```bash
# Αλλαγές + commits
# Αλλαγές στο: src/com/citydamage/app/LanguageManager.java
git add src/com/citydamage/app/LanguageManager.java
git commit -m "fix(lang): missing GR translations for error messages"

# Αλλαγές στο: resources/css/styles.css
git add resources/css/styles.css
git commit -m "chore(css): final consistency pass — spacing, font sizes, border-radius"

# Αλλαγές στο: README.md
git add README.md
git commit -m "chore: update README — build instructions, prerequisites, known limitations"

git push origin feature/core

# ── FINAL MERGE ──────────────────────────────────────
git checkout develop
git pull origin develop

git merge --no-ff feature/core     -m "merge: feature/core final"
git merge --no-ff feature/homepage -m "merge: feature/homepage final"
git merge --no-ff feature/auth     -m "merge: feature/auth final"
git merge --no-ff feature/map      -m "merge: feature/map final"
git merge --no-ff feature/report   -m "merge: feature/report final"
git push origin develop

git checkout main
git pull origin main
git merge --no-ff develop -m "release: v1.0 CityDamageReporter"
git push origin main
```

---
---

## ═══════════════════════════════════
## DEV 2 — branch: feature/homepage
## ═══════════════════════════════════

### Μέρα 0 — Setup
```bash
git fetch origin
git checkout feature/homepage
```

---

### Μέρα 1 — Push 1
```bash
# Αλλαγές στο: src/com/citydamage/app/HomePageView.java
git add src/com/citydamage/app/HomePageView.java
git commit -m "init(home): HomePageView class, build() returns empty BorderPane"

# Αλλαγές στο: src/com/citydamage/app/HomePageView.java
git add src/com/citydamage/app/HomePageView.java
git commit -m "init(home): constructor with onReport, onLogin, onUseful callbacks"

git push origin feature/homepage
```

---

### Μέρα 2 — Push 2
```bash
# Αλλαγές στο: src/com/citydamage/app/HomePageView.java
git add src/com/citydamage/app/HomePageView.java
git commit -m "feat(home): navbar layout — logo placeholder, nav links HBox"

# Αλλαγές στο: src/com/citydamage/app/HomePageView.java
git add src/com/citydamage/app/HomePageView.java
git commit -m "feat(home): hero section — title Label, subtitle Label, CTA Button"

# Αλλαγές στο: src/com/citydamage/app/HomePageView.java
git add src/com/citydamage/app/HomePageView.java
git commit -m "feat(home): how-it-works section — 3 step cards Locate, Submit, Track"

git push origin feature/homepage
```

---

### Μέρα 3 — Push 3
```bash
# Αλλαγές στο: src/com/citydamage/app/HomePageView.java
git add src/com/citydamage/app/HomePageView.java
git commit -m "feat(home): footer layout — app name, description text"

# Αλλαγές στο: src/com/citydamage/app/HomePageView.java
git add src/com/citydamage/app/HomePageView.java
git commit -m "feat(home): login button in navbar with onLogin callback"

git push origin feature/homepage
```

---

### Μέρα 4 — Push 4  ⚠️ SYNC με develop πρώτα
```bash
# Βήμα 1: Sync με develop (ο Lead μόλις έκανε merge)
git fetch origin
git merge origin/develop
git push origin feature/homepage

# Βήμα 2: Αλλαγές + commits
# Αλλαγές στο: src/com/citydamage/app/HomePageView.java
git add src/com/citydamage/app/HomePageView.java
git commit -m "feat(home): how-it-works strings moved to LanguageManager"

# Αλλαγές στο: src/com/citydamage/app/HomePageView.java
git add src/com/citydamage/app/HomePageView.java
git commit -m "feat(home): footer strings from LanguageManager"

git push origin feature/homepage
```

---

### Μέρα 5 — Push 5
```bash
# Αλλαγές στο: src/com/citydamage/app/HomePageView.java
git add src/com/citydamage/app/HomePageView.java
git commit -m "feat(home): LangToggle — GR/EN flag buttons with LanguageManager.setGreek()"

# Αλλαγές στο: src/com/citydamage/app/HomePageView.java
git add src/com/citydamage/app/HomePageView.java
git commit -m "feat(home): ThemeToggle — pill CheckBox toggles .light-theme CSS class"

git push origin feature/homepage
```

---

### Μέρα 6 — Push 6  ⚠️ SYNC με develop πρώτα
```bash
# Βήμα 1: Sync
git fetch origin
git merge origin/develop
git push origin feature/homepage

# Βήμα 2: Αλλαγές
# Αλλαγές στο: src/com/citydamage/app/HomePageView.java
git add src/com/citydamage/app/HomePageView.java
git commit -m "feat(home): refreshTexts() — update all Labels and Buttons on language change"

git push origin feature/homepage
```

---

### Μέρα 7 — Push 7
```bash
# Αλλαγές στο: src/com/citydamage/app/HomePageView.java
git add src/com/citydamage/app/HomePageView.java
git commit -m "fix(home): navbar link hover states and active state indicator"

git push origin feature/homepage
```

---
---

## ═══════════════════════════════════
## DEV 3 — branch: feature/auth
## ═══════════════════════════════════

### Μέρα 0 — Setup
```bash
git fetch origin
git checkout feature/auth
```

---

### Μέρα 1 — Push 1
```bash
# Αλλαγές στο: src/com/citydamage/app/AuthDialog.java
git add src/com/citydamage/app/AuthDialog.java
git commit -m "init(auth): AuthDialog class, build() returns empty BorderPane"

# Αλλαγές στο: src/com/citydamage/app/AuthDialog.java
git add src/com/citydamage/app/AuthDialog.java
git commit -m "init(auth): placeholder VBox for login and register card areas"

git push origin feature/auth
```

---

### Μέρα 2 — Push 2
```bash
# Αλλαγές στο: src/com/citydamage/app/AuthDialog.java
git add src/com/citydamage/app/AuthDialog.java
git commit -m "feat(auth): login card layout — email field, password field, login button"

# Αλλαγές στο: src/com/citydamage/app/AuthDialog.java
git add src/com/citydamage/app/AuthDialog.java
git commit -m "feat(auth): register card layout — 6 fields name, lastname, email, mobile, pwd, confirm"

# Αλλαγές στο: src/com/citydamage/app/AuthDialog.java
git add src/com/citydamage/app/AuthDialog.java
git commit -m "feat(auth): toggle link between login and register cards"

git push origin feature/auth
```

---

### Μέρα 3 — Push 3
```bash
# Αλλαγές στο: src/com/citydamage/app/AuthDialog.java
git add src/com/citydamage/app/AuthDialog.java
git commit -m "feat(auth): UserStore — static HashMap for email and mobile login"

# Αλλαγές στο: src/com/citydamage/app/AuthDialog.java
git add src/com/citydamage/app/AuthDialog.java
git commit -m "feat(auth): login validation — lookup identifier, compare password"

# Αλλαγές στο: src/com/citydamage/app/AuthDialog.java
git add src/com/citydamage/app/AuthDialog.java
git commit -m "feat(auth): inline ErrorMsg label — red text shown on failed login"

git push origin feature/auth
```

---

### Μέρα 4 — Push 4  ⚠️ SYNC με develop πρώτα
```bash
# Βήμα 1: Sync
git fetch origin
git merge origin/develop
git push origin feature/auth

# Βήμα 2: Αλλαγές
# Αλλαγές στο: src/com/citydamage/app/AuthDialog.java
git add src/com/citydamage/app/AuthDialog.java
git commit -m "feat(auth): register validation — empty fields and password mismatch check"

# Αλλαγές στο: src/com/citydamage/app/AuthDialog.java
git add src/com/citydamage/app/AuthDialog.java
git commit -m "feat(auth): UserSession — loggedIn flag and current identifier"

git push origin feature/auth
```

---

### Μέρα 5 — Push 5
```bash
# Αλλαγές στο: src/com/citydamage/app/AuthDialog.java
git add src/com/citydamage/app/AuthDialog.java
git commit -m "feat(auth): SuccessMsg — green label with PauseTransition before redirect"

# Αλλαγές στο: src/com/citydamage/app/AuthDialog.java
git add src/com/citydamage/app/AuthDialog.java
git commit -m "feat(auth): back button — returns to previous page via onBack callback"

git push origin feature/auth
```

---

### Μέρα 6 — Push 6  ⚠️ SYNC με develop πρώτα
```bash
# Βήμα 1: Sync
git fetch origin
git merge origin/develop
git push origin feature/auth

# Βήμα 2: Αλλαγές
# Αλλαγές στο: src/com/citydamage/app/AuthDialog.java
git add src/com/citydamage/app/AuthDialog.java
git commit -m "feat(auth): refreshTexts() and language support in login and register cards"

git push origin feature/auth
```

---

### Μέρα 7 — Push 7
```bash
# Αλλαγές στο: src/com/citydamage/app/AuthDialog.java
git add src/com/citydamage/app/AuthDialog.java
git commit -m "fix(auth): mobile number field accepts only digits — add numeric input filter"

git push origin feature/auth
```

---
---

## ═══════════════════════════════════
## DEV 4 — branch: feature/map
## ═══════════════════════════════════

### Μέρα 0 — Setup
```bash
git fetch origin
git checkout feature/map
```

---

### Μέρα 1 — Push 1
```bash
# Αλλαγές στο: src/com/citydamage/app/TileMapPane.java
git add src/com/citydamage/app/TileMapPane.java
git commit -m "init(map): TileMapPane extends Pane, basic constructor"

# Αλλαγές στο: src/com/citydamage/app/TileMapPane.java
git add src/com/citydamage/app/TileMapPane.java
git commit -m "init(map): define zoom range [2,18] and initial Patras coordinates"

git push origin feature/map
```

---

### Μέρα 2 — Push 2
```bash
# Αλλαγές στο: src/com/citydamage/app/TileMapPane.java
git add src/com/citydamage/app/TileMapPane.java
git commit -m "feat(map): tile URL builder for CartoDB Light provider"

# Αλλαγές στο: src/com/citydamage/app/TileMapPane.java
git add src/com/citydamage/app/TileMapPane.java
git commit -m "feat(map): Web Mercator projection — latLonToTile() and tileToLatLon()"

# Αλλαγές στο: src/com/citydamage/app/TileMapPane.java
git add src/com/citydamage/app/TileMapPane.java
git commit -m "feat(map): initial tile loading — fetch single tile, display as ImageView"

git push origin feature/map
```

---

### Μέρα 3 — Push 3
```bash
# Αλλαγές στο: src/com/citydamage/app/TileMapPane.java
git add src/com/citydamage/app/TileMapPane.java
git commit -m "feat(map): tile grid rendering — compute visible tiles for viewport"

# Αλλαγές στο: src/com/citydamage/app/TileMapPane.java
git add src/com/citydamage/app/TileMapPane.java
git commit -m "feat(map): drag-to-pan — MousePressed and MouseDragged on worldGroup"

# Αλλαγές στο: src/com/citydamage/app/TileMapPane.java
git add src/com/citydamage/app/TileMapPane.java
git commit -m "feat(map): scroll-to-zoom — ScrollEvent changes zoom level, clamp [2,18]"

git push origin feature/map
```

---

### Μέρα 4 — Push 4  ⚠️ SYNC με develop πρώτα
```bash
# Βήμα 1: Sync
git fetch origin
git merge origin/develop
git push origin feature/map

# Βήμα 2: Αλλαγές
# Αλλαγές στο: src/com/citydamage/app/TileMapPane.java
git add src/com/citydamage/app/TileMapPane.java
git commit -m "feat(map): LRU tile cache — LinkedHashMap with 500 tile limit"

# Αλλαγές στο: src/com/citydamage/app/TileMapPane.java
git add src/com/citydamage/app/TileMapPane.java
git commit -m "feat(map): 12-thread executor with 60ms debounce for tile requests"

git push origin feature/map
```

---

### Μέρα 5 — Push 5
```bash
# Αλλαγές στο: src/com/citydamage/app/TileMapPane.java
git add src/com/citydamage/app/TileMapPane.java
git commit -m "feat(map): click-to-select mode — crosshair marker on mouse click"

# Αλλαγές στο: src/com/citydamage/app/TileMapPane.java
git add src/com/citydamage/app/TileMapPane.java
git commit -m "feat(map): Nominatim reverse geocoding — HTTP GET with accept-language header"

# Αλλαγές στο: src/com/citydamage/app/TileMapPane.java
git add src/com/citydamage/app/TileMapPane.java
git commit -m "feat(map): Overpass API fallback — nearest addr:housenumber within 100m"

git push origin feature/map
```

---

### Μέρα 6 — Push 6  ⚠️ SYNC με develop πρώτα
```bash
# Βήμα 1: Sync
git fetch origin
git merge origin/develop
git push origin feature/map

# Βήμα 2: Αλλαγές
# Αλλαγές στο: src/com/citydamage/app/TileMapPane.java
git add src/com/citydamage/app/TileMapPane.java
git commit -m "feat(map): GPS via PowerShell GeoCoordinateWatcher with 10s timeout"

git push origin feature/map
```

---

### Μέρα 7 — Push 7
```bash
# Αλλαγές στο: src/com/citydamage/app/TileMapPane.java
git add src/com/citydamage/app/TileMapPane.java
git commit -m "fix(map): tile loading spinner not hidden after GPS failure"

git push origin feature/map
```

---
---

## ═══════════════════════════════════
## DEV 5 — branch: feature/report
## ═══════════════════════════════════

### Μέρα 0 — Setup
```bash
git fetch origin
git checkout feature/report
```

---

### Μέρα 1 — Push 1
```bash
# Αλλαγές στο: src/com/citydamage/app/ReportPageView.java
git add src/com/citydamage/app/ReportPageView.java
git commit -m "init(report): ReportPageView skeleton, split HBox layout placeholder"

# Αλλαγές στο: src/com/citydamage/app/ReportInfoPageView.java
git add src/com/citydamage/app/ReportInfoPageView.java
git commit -m "init(report): ReportInfoPageView skeleton, back and submit stubs"

git push origin feature/report
```

---

### Μέρα 2 — Push 2
```bash
# Αλλαγές στο: src/com/citydamage/app/ReportPageView.java
git add src/com/citydamage/app/ReportPageView.java
git commit -m "feat(report): left panel — street, number, ZIP TextFields with GridPane"

# Αλλαγές στο: src/com/citydamage/app/ReportPageView.java
git add src/com/citydamage/app/ReportPageView.java
git commit -m "feat(report): area dropdown — 15 Patras neighborhood options"

# Αλλαγές στο: src/com/citydamage/app/ReportInfoPageView.java
git add src/com/citydamage/app/ReportInfoPageView.java
git commit -m "feat(report): damage type ComboBox — 15 infrastructure categories"

git push origin feature/report
```

---

### Μέρα 3 — Push 3
```bash
# Αλλαγές στο: src/com/citydamage/app/ReportPageView.java
git add src/com/citydamage/app/ReportPageView.java
git commit -m "feat(report): Use My Location button — placeholder coords Patras center"

# Αλλαγές στο: src/com/citydamage/app/ReportInfoPageView.java
git add src/com/citydamage/app/ReportInfoPageView.java
git commit -m "feat(report): CommentsTextArea and PhotoPickerButton with FileChooser"

git push origin feature/report
```

---

### Μέρα 4 — Push 4  ⚠️ SYNC με develop πρώτα
```bash
# Βήμα 1: Sync
git fetch origin
git merge origin/develop
git push origin feature/report

# Βήμα 2: Αλλαγές
# Νέο αρχείο: src/com/citydamage/app/UsefulPageView.java
git add src/com/citydamage/app/UsefulPageView.java
git commit -m "feat(useful): UsefulPageView skeleton — 5 service card placeholders"

# Αλλαγές στο: src/com/citydamage/app/UsefulPageView.java
git add src/com/citydamage/app/UsefulPageView.java
git commit -m "feat(useful): ContactCard layout — name, phone, address, website Hyperlink"

git push origin feature/report
```

---

### Μέρα 5 — Push 5
```bash
# Αλλαγές στο: src/com/citydamage/app/UsefulPageView.java
git add src/com/citydamage/app/UsefulPageView.java
git commit -m "feat(useful): 5 service cards — Police, Fire, DEYAP, DEI, Municipality"

# Αλλαγές στο: src/com/citydamage/app/UsefulPageView.java
git add src/com/citydamage/app/UsefulPageView.java
git commit -m "feat(useful): website links — Desktop.getDesktop().browse(URI)"

# Αλλαγές στο: src/com/citydamage/app/ReportPageView.java
git add src/com/citydamage/app/ReportPageView.java
git commit -m "feat(report): Select on Map button — calls map.enableSelectMode(true)"

git push origin feature/report
```

---

### Μέρα 6 — Push 6  ⚠️ SYNC με develop πρώτα
```bash
# Βήμα 1: Sync
git fetch origin
git merge origin/develop
git push origin feature/report

# Βήμα 2: Αλλαγές
# Αλλαγές στο: src/com/citydamage/app/ReportInfoPageView.java
git add src/com/citydamage/app/ReportInfoPageView.java
git commit -m "feat(report): read-only TileMapPane preview in ReportInfoPageView"

# Αλλαγές στο: src/com/citydamage/app/UsefulPageView.java
git add src/com/citydamage/app/UsefulPageView.java
git commit -m "feat(useful): refreshTexts() — language support for service card labels"

# Αλλαγές στο: src/com/citydamage/app/ReportInfoPageView.java
git add src/com/citydamage/app/ReportInfoPageView.java
git commit -m "feat(report): SuccessMsg and ErrorMsg labels for submit feedback"

git push origin feature/report
```

---

### Μέρα 7 — Push 7
```bash
# Αλλαγές στο: src/com/citydamage/app/ReportInfoPageView.java
git add src/com/citydamage/app/ReportInfoPageView.java
git commit -m "fix(report): submit button active even when no damage type selected"

git push origin feature/report
```

---

## Υπενθυμίσεις

> **Μέρα 4 και Μέρα 6:** Dev 2, 3, 4, 5 κάνουν ΠΡΩΤΑ sync και μετά τις αλλαγές τους.
>
> **Conflicts:** Αν εμφανιστεί conflict κατά το `git merge origin/develop`,
> φώναξε τον Lead — μόνο αυτός αγγίζει τα κοινά αρχεία.
>
> **Ποτέ:** `git push origin main` ή `git push origin develop` από Dev 2–5.
