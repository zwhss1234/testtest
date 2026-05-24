# CityDamageReporter

A community-driven civic engagement desktop application that lets citizens report and track city infrastructure damage and public safety hazards. Built with Java and JavaFX, with a fully custom tile-based map renderer, bilingual UI (Greek/English), and dark/light theme support.

> Geographically focused on **Patras, Greece**, but the codebase is easily adaptable to any city.

---

## Table of Contents

- [Features](#features)
- [Architecture Overview](#architecture-overview)
- [Project Structure](#project-structure)
- [Prerequisites](#prerequisites)
- [Building & Running](#building--running)
- [Navigation Flow](#navigation-flow)
- [Pages & Components](#pages--components)
- [Map Engine](#map-engine)
- [Localization](#localization)
- [Theming](#theming)
- [Authentication](#authentication)
- [Known Limitations](#known-limitations)
- [Contributing](#contributing)

---

## Features

| Feature | Details |
|---|---|
| **Damage Reporting** | Report 15+ infrastructure hazard types (potholes, broken pipes, unsafe wires, and more) |
| **Interactive Map** | Native JavaFX tile map — no WebView, no grey tiles. Supports pan, zoom, click-to-select, and live reverse geocoding |
| **Reverse Geocoding** | Nominatim primary + Overpass API fallback for house numbers within 100 m |
| **GPS Location** | Windows PowerShell-based geolocation (`System.Device.Location`) with 10-second timeout |
| **Photo Attachment** | File picker for attaching photographic evidence to a report |
| **Bilingual UI** | Full Greek / English support with real-time switching — no restart needed |
| **Dark / Light Theme** | CSS-based theme toggle available on every page |
| **Useful Resources** | Emergency contacts for Police, Fire, DEUAP, DEI, and Municipality |
| **Session Auth** | In-memory login / register (by email or mobile number) |

---

## Architecture Overview

CityDamageReporter follows a **view-based, callback-driven navigation model**:

- Each page is a self-contained `*View` class with a `build()` method that returns a JavaFX `BorderPane`.
- `MainApp` owns the single `Scene` and swaps its root via `scene.setRoot(view.build())`.
- Pages are completely decoupled — they know nothing about `MainApp`. Navigation is wired through `Runnable` callbacks passed into each view's constructor.

```
MainApp
 ├─ showHomePage()       → HomePageView(onReport, onLogin, onUseful)
 ├─ showAuthPage()       → AuthDialog(onBack)
 ├─ showReportPage()     → ReportPageView(onBack, onNext, onLogin, onUseful)
 ├─ showReportInfoPage() → ReportInfoPageView(onBack, onSubmit, onUseful, lat, lon)
 └─ showUsefulPage()     → UsefulPageView(onHome, onReport)
```

---

## Project Structure

```
CityDamageReporter/
├── src/
│   └── com/citydamage/app/
│       ├── MainApp.java            # Entry point, scene/navigation manager
│       ├── LanguageManager.java    # Singleton, 40+ bilingual UI strings
│       ├── HomePageView.java       # Landing page (hero, how-it-works, footer)
│       ├── AuthDialog.java         # Full-page login / register view
│       ├── ReportPageView.java     # Location picker (map + address form)
│       ├── TileMapPane.java        # Custom tile map renderer (no WebView)
│       ├── ReportInfoPageView.java # Damage type, comments, photo upload
│       └── UsefulPageView.java     # Emergency contacts directory
├── resources/
│   └── css/
│       └── styles.css              # Unified stylesheet (~580 lines, dark + light themes)
├── bin/                            # Compiled .class files (git-ignored)
├── run.bat                         # One-click compile + run (Windows)
└── .classpath                      # Eclipse IDE project config
```

---

## Prerequisites

| Requirement | Version |
|---|---|
| Java JDK | 21 or later (tested on 24) |
| OpenJFX SDK | 21 or later (tested on 25.0.2) |
| OS | Windows (geolocation uses PowerShell) |

Download OpenJFX at [https://openjfx.io](https://openjfx.io) and extract it to a stable path, e.g. `C:\javafx-sdk-25.0.2\`.

---

## Building & Running

### Quick start — run.bat

Open `run.bat` and update the `--module-path` to point to your local OpenJFX `lib` folder, then run:

```bat
run.bat
```

This compiles all source files into `bin/` and launches the app in one step.

### Manual commands

**Compile:**
```bash
javac \
  --module-path "C:\<your-javafx-sdk>\lib" \
  --add-modules javafx.controls,javafx.fxml,javafx.graphics,javafx.web \
  -d bin \
  -cp bin \
  src/com/citydamage/app/*.java
```

**Run:**
```bash
java \
  --module-path "C:\<your-javafx-sdk>\lib" \
  --add-modules javafx.controls,javafx.fxml,javafx.graphics,javafx.web \
  -cp "bin;resources" \
  com.citydamage.app.MainApp
```

> **Important:** The classpath must include both `bin` (compiled classes) **and** `resources` (CSS, images). Using only `-cp bin` causes a `NullPointerException` at startup because `getResource("/css/styles.css")` returns `null`.

---

## Navigation Flow

```
HomePageView
 │
 ├─[Login button]──────────────► AuthDialog
 │                                  └─[Back / success]──► HomePageView
 │
 ├─[Report CTA button]─────────► ReportPageView
 │                                  ├─[Back]─────────────► HomePageView
 │                                  ├─[Login button]─────► AuthDialog
 │                                  └─[Next]─────────────► ReportInfoPageView
 │                                                             ├─[Back]────► ReportPageView
 │                                                             └─[Submit]──► (logged to console)
 │
 └─[Useful links nav]──────────► UsefulPageView
                                     ├─[Home]─────────────► HomePageView
                                     └─[Report]───────────► ReportPageView
```

---

## Pages & Components

### HomePageView
The landing page. Contains:
- **Navbar** — navigation links, language flags (🇬🇷 / 🇬🇧), dark/light theme toggle, login button
- **Hero section** — title, subtitle, CTA button ("Report a Problem")
- **How It Works** — three step cards (Locate → Submit → Track)
- **Footer**

### AuthDialog
Full-page authentication view (not a modal window — it replaces the scene root). Contains:
- **Back button** at the top to return to the previous page
- **Login card** — email or mobile + password, with inline error feedback
- **Register card** — first name, last name, email, mobile, password, confirm password
- Toggle link to switch between login and register in-place (no page navigation)

### ReportPageView
Split-layout location picker:
- **Left panel** — street, number, ZIP code, and area dropdown (15 Patras neighborhoods), "Use My Location" (GPS) and "Select on Map" buttons
- **Right panel** — interactive tile map (see [Map Engine](#map-engine))
- Selecting a point on the map triggers reverse geocoding and auto-fills the address form fields

### ReportInfoPageView
Report submission form with:
- **Damage type** dropdown — 15 categories (Pothole, Broken Pipe, Unsafe Electrical Wires, Flooding, Fallen Tree, Damaged Sidewalk, Broken Traffic Light, Graffiti, Illegal Dumping, Gas Leak, Damaged Road Sign, Broken Street Light, Water Main Leak, Sinkhole, Other)
- **Comments** textarea
- **Photo upload** via system FileChooser
- **Read-only map preview** showing the confirmed coordinates
- Submit button (currently logs to console — backend integration pending)

### UsefulPageView
Emergency contacts directory with five service cards:
- Police (Αστυνομία)
- Fire Service (Πυροσβεστική)
- Water Authority (ΔΕΥΑΠ)
- Power Company (ΔΕΗ)
- Municipality of Patras (Δήμος Πάτρας)

Each card shows phone numbers, address, and a clickable website link opened in the system default browser via `Desktop.getDesktop().browse()`.

### TileMapPane
Custom tile map pane — see [Map Engine](#map-engine).

---

## Map Engine

`TileMapPane` is a fully custom JavaFX map renderer — **no WebView, no Leaflet, no external map library**.

| Aspect | Implementation |
|---|---|
| **Tile providers** | CartoDB Light (default) or ArcGIS Satellite |
| **Projection** | Web Mercator (EPSG:3857) |
| **Tile fetching** | 12-thread executor with 60 ms debounce to avoid request storms |
| **Caching** | LRU `LinkedHashMap` (500 tiles max) + reused `ImageView` pool |
| **Panning** | Drag events translated into world-group `translateX/Y` |
| **Zooming** | Scroll wheel; zoom level clamped to [2, 18] |
| **Select mode** | Click places a crosshair marker; "Use Location" button confirms selection |
| **Reverse geocoding** | Nominatim API → road + postcode + house number |
| **Fallback geocoding** | Overpass API query for nearest `addr:housenumber` node within 100 m |
| **Language support** | Passes `accept-language` header to Nominatim (`el` or `en`) |
| **Threading** | All network calls on daemon threads; UI updates via `Platform.runLater()` |

---

## Localization

All UI text is centralised in the `LanguageManager` singleton:

```java
LanguageManager lang = LanguageManager.getInstance();
lang.isGreek();        // true = Greek, false = English
lang.setGreek(false);  // switch language at runtime
lang.hero_title();     // returns the correct string for the active language
```

Clicking a language flag in the navbar switches the language immediately. Each view stores direct references to its `Label` and `Button` nodes and updates them in-place via `refreshTexts()` — no page reload required.

---

## Theming

Dark theme is the default. A checkbox styled as a pill toggle in the navbar switches to light theme by:

1. Adding/removing the `.light-theme` CSS class on the root `BorderPane`
2. Applying a `ColorAdjust` brightness effect to the logo `ImageView`

All theme-sensitive colours are defined as paired rules in `styles.css`:

```css
/* dark default */
.root-pane { -fx-background-color: #1a1a2e; }

/* light override */
.root-pane.light-theme { -fx-background-color: #f5f5f5; }
```

---

## Authentication

Authentication is **in-memory only** — user accounts are stored in a `static HashMap<String, String>` inside `AuthDialog` and are lost when the app closes. This is intentional for the current prototype stage.

- **Register:** Creates two map entries — one keyed by email, one by mobile number — both pointing to the same password. This lets a user log in with either identifier.
- **Login:** Looks up the entered email-or-mobile key and compares the password.
- **No hashing, no persistence, no tokens.** A production version would replace this with a proper database-backed auth service.

---

## Known Limitations

- **No backend** — submitted reports are not stored or transmitted. The submit action currently prints to the console.
- **In-memory auth** — user accounts are lost when the app closes.
- **Windows-only geolocation** — "Use My Location" invokes PowerShell (`System.Device.Location.GeoCoordinateWatcher`) and will not work on macOS or Linux.
- **Hardcoded OpenJFX path** — `run.bat` and `.classpath` reference an absolute local path. Each developer must update this to match their installation.
- **No logo image** — `logo.png` is expected at `/images/logo.png` but is not included in the repository. The app handles this gracefully (prints a warning and continues).
- **No automated tests** — there is no unit or integration test suite.
- **Manual JSON parsing** — Nominatim and Overpass API responses are parsed with simple string extraction rather than a JSON library, which can be brittle for unexpected response formats.

---

## Contributing

1. Fork the repository and create a feature branch off `main`.
2. Keep the view-callback navigation pattern — views must not import or reference `MainApp` directly.
3. Add all new UI strings to `LanguageManager` in both Greek and English.
4. Test with both language modes and both themes before opening a pull request.
