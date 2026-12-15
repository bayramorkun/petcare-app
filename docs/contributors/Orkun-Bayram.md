[← Contributors](README.md)

# Orkun Bayram

## Meta-Goals

### Target grade

Die Note die ich wünschen würde und auch anstrebe, sollte im besten Falle eine 1 vor dem Komma stehen haben.

### Personal goals

Ich denke das größte Ziel, dass ich in diesem Kurs/Projekt verfolge ist es, noch vertrauter mit Webapplikationen zu werden. Dementsprechend auch erfahrener  im Umgang mit solchen Applikationen zu werden, um auch in der Zukunft neue Projekte umsetzen zu können.

---

## Eidesstattliche Erklärung

**[ Orkun Bayram, Matrikelnr.: 77209255163]**

Ich erkläre an Eides statt:

Diese Arbeit habe ich selbständig und eigenhändig erstellt. Die den benutzten Quellen wörtlich oder inhaltlich entnommenen Stellen habe ich als solche kenntlich gemacht. Diese Erklärung gilt für jeglichen als Projektergebnis eingereichten Inhalt, einschließlich Quellcode, Texte und Illustrationen.

KI-Systeme (z.B. LLM-basierte Werkzeuge) habe ich ausschließlich als Hilfsmittel gemäß der Vorgaben im Modul eingesetzt. Insbesondere habe ich zu keiner Zeit und in keiner Weise agentische Systeme ("Agentic AI") genutzt. Jegliche Nutzung habe ich vollständig und gemäß der geltenden Regeln und Vorgaben an HWR Berlin und Fachbereich 1 dokumentiert. 

Mir ist bewusst, dass folgendes als Täuschungsversuch gewertet wird und zu einer Beurteilung der Modulleistung mit "nicht ausreichend" führt:

- Die wörtliche oder nahezu wörtliche Wiedergabe von fremden Inhalten - einschließlich KI-generierte Inhalte - ohne Quellenangabe;
- Die nicht vollständige Offenlegung genutzter KI-Systeme;
- Jegliche Nutzung von Agentic AI.

Mir ist weiterhin bewusst, dass ich, sofern ich zur Erstellung dieser Arbeit KI-basierte Hilfsmittel verwendet habe, die Verantwortung für eventuell durch die KI generierte fehlerhafte oder verzerrte Inhalte, fehlerhafte Referenzen, Verstöße gegen das Datenschutz- und Urheberrecht oder Plagiate trage.

---

## Vertical Feature Ownership

Im Rahmen unseres PetCare-Projekts war ich für das Vertical Feature „Benutzerverwaltung und Betreuerprofil“ verantwortlich. Meine Aufgaben umfassten die Entwicklung des Frontends und Backends sowie die dazugehörigen Datenbankoperationen.

Das Vertical Feature bildet eine wesentliche Grundlage unserer Webanwendung, da die weiteren Funktionen von der Anmeldung und der jeweiligen aktiven Benutzerrolle abhängig sind. Zudem unterstützt das Betreuerprofil die Vertrauensbildung zwischen Haustierbesitzern und Betreuern und erleichtert die spätere Auswahl eines geeigneten Betreuers.

### Benutzerverwaltung

Die Benutzerverwaltung ermöglicht es Nutzern, sich bei PetCare zu registrieren, anzumelden und zwischen den Rollen Haustierbesitzer und Haustierbetreuer zu wechseln, ohne dafür ein separates Benutzerkonto erstellen zu müssen.

Zu meinem Aufgabenbereich gehörten:

- Registrierung inklusive Validierung der Benutzereingaben
- Sichere Speicherung von Passwörtern als Hashwerte
- Implementierung von Login und Logout
- Session-Verwaltung
- Rollenwahl bei der Registrierung und nachträglicher Rollenwechsel
- Zugriffsschutz für geschützte Funktionen
- Umsetzung der dazugehörigen Benutzeroberflächen

### Betreuerprofil

Das Betreuerprofil ermöglicht es Haustierbetreuern, persönliche Angaben und Informationen über ihre Erfahrungen mit Haustieren zu hinterlegen und nachträglich zu bearbeiten. Haustierbesitzer erhalten dadurch eine Informationsgrundlage für die spätere Auswahl eines geeigneten Betreuers.

Zu meinem Aufgabenbereich gehörten:

- Erweiterung der Datenbankstruktur für Betreuerprofile
- Erstellung und Anzeige des eigenen Betreuerprofils
- Bearbeitung bestehender Profildaten
- Validierung von Pflichtfeldern und optionalen Angaben
- Auswahl der betreuten Tierarten
- Zugriffskontrolle anhand der aktiven Benutzerrolle
- Umsetzung der dazugehörigen Benutzeroberflächen

### Step-by-step Walkthrough

#### Benutzerverwaltung

1. PetCare im Browser öffnen.
2. Auf „Jetzt registrieren“ klicken.
3. Einen Namen, eine noch nicht registrierte E-Mail-Adresse und ein Passwort mit mindestens acht Zeichen eingeben.
4. Das Passwort bestätigen und die Rolle „Besitzer“ auswählen.
5. Auf „Konto erstellen“ klicken.
6. Mit den zuvor eingegebenen Anmeldedaten anmelden.
7. Im Dashboard unter „Mein Bereich“ die Rolle „Haustierbetreuer“ auswählen und auf „Rolle wechseln“ klicken.
8. Überprüfen, ob sich die Navigation entsprechend der aktiven Benutzerrolle verändert.
9. Über „Abmelden“ die aktuelle Sitzung beenden.
10. Erneut anmelden und überprüfen, ob die zuletzt ausgewählte Rolle weiterhin aktiv ist.

#### Betreuerprofil

1. Mit einem bestehenden Benutzerkonto anmelden.
2. Falls erforderlich, in die Rolle „Haustierbetreuer“ wechseln.
3. In der Navigation „Mein Profil“ auswählen.
4. Auf „Profil erstellen“ klicken.
5. Einen Wohnort und eine Kurzbeschreibung eingeben.
6. Mindestens eine der beiden Tierarten Hunde oder Katzen auswählen.
7. Optional Erfahrungen und eine Telefonnummer hinterlegen.
8. Das Profil speichern und die hinterlegten Angaben überprüfen.
9. Auf „Profil bearbeiten“ klicken und beispielsweise den Wohnort ändern.
10. Die Änderungen speichern und überprüfen, ob die aktualisierten Angaben angezeigt werden.
11. In die Besitzerrolle und anschließend wieder in die Betreuerrolle wechseln.
12. „Mein Profil“ erneut öffnen und überprüfen, ob das bestehende Betreuerprofil weiterhin vorhanden ist.

### Proof of Ownership


| Activities | Proof, e.g., git commits | Sources used |
| :-- | :-- | :-- |
| Benutzer- und Betreuerprofil-Tabellen erstellt | [c34a036](https://github.com/bayramorkun/petcare-app/commit/c34a036) | [HWR – Full-stack web development, Kap. 3.1](https://hwrberlin.github.io/fswd/fswd-intro.html), [W3Schools – SQL CREATE TABLE](https://www.w3schools.com/sql/sql_create_table.asp) |
| SQLite-Datenbank mit Flask verbunden | [c0072f4](https://github.com/bayramorkun/petcare-app/commit/c0072f4) | [HWR – Full-stack web development, Kap. 3.2–3.3](https://hwrberlin.github.io/fswd/fswd-intro.html) |
| Korrektur der Datenbanktransaktion | [764cc98](https://github.com/bayramorkun/petcare-app/commit/764cc98) | [HWR – Full-stack web development, Kap. 3.2](https://hwrberlin.github.io/fswd/fswd-intro.html) |
| Erster Entwurf für Registrierung, Login, Logout und Sessionverwaltung(Backend) | [aa06c60](https://github.com/bayramorkun/petcare-app/commit/aa06c60) | [Flask – Blueprints and Views](https://flask.palletsprojects.com/en/stable/tutorial/views/), [YouTube – Pretty Printed: Creating a Login Page in Flask Using Sessions](https://www.youtube.com/watch?v=2Zz97NVbH0U), [ChatGPT](#ai-directory) |
| ENtwurf für Rollenverwaltung und Rollenwechsel(Backend) | [43a7485](https://github.com/bayramorkun/petcare-app/commit/43a7485) | [W3Schools – SQL UPDATE](https://www.w3schools.com/sql/sql_update.asp), [ChatGPT](#ai-directory) |
| Grundstruktur für das  Betreuerprofil erstellt, Zugriffsrechte und Eingabeprüfung ergänzt | [9bd8a8d](https://github.com/bayramorkun/petcare-app/commit/9bd8a8d) | [HWR – Flask routing + requests](https://hwrberlin.github.io/fswd/flask.html), [W3Schools – Python RegEx](https://www.w3schools.com/python/python_regex.asp), [ChatGPT](#ai-directory) |
| Erstellung und Speicherung des Betreuerprofils | [62255df](https://github.com/bayramorkun/petcare-app/commit/62255df) | [HWR – Full-stack web development, Kap. 3.4](https://hwrberlin.github.io/fswd/fswd-intro.html), [W3Schools – SQL INSERT INTO](https://www.w3schools.com/sql/sql_insert.asp), [SQLite – UPSERT](https://www.sqlite.org/lang_upsert.html) |
| Profilabruf und Bearbeitung des Betreuerprofils | [49e2ac6](https://github.com/bayramorkun/petcare-app/commit/49e2ac6) | [HWR – Full-stack web development, Kap. 4.4](https://hwrberlin.github.io/fswd/fswd-intro.html), [W3Schools – SQL Joins](https://www.w3schools.com/sql/sql_join.asp), [W3Schools – SQL UPDATE](https://www.w3schools.com/sql/sql_update.asp) |
| gemeinsame html- und css-basis integrieren | [d0c7749](https://github.com/bayramorkun/petcare-app/commit/d0c7749) | Gemeinsame Frontendbasis von Ilja Makarchuk (`feature/ilja`) |
| Frontendbasis erstellt | [a97f42d](https://github.com/bayramorkun/petcare-app/commit/a97f42d) | [HWR – HTML + CSS, Kap. 3](https://hwrberlin.github.io/fswd/html-css.html), [W3Schools – CSS Grid Layout](https://www.w3schools.com/css/css_grid.asp) |
| Frontend Benutzerverwaltung | [6e0d0bb](https://github.com/bayramorkun/petcare-app/commit/6e0d0bb) | [HWR – Flask routing + requests](https://hwrberlin.github.io/fswd/flask.html), [W3Schools – HTML Forms](https://www.w3schools.com/html/html_forms.asp), [YouTube – Corey Schafer: Flask Tutorial Part 2 – Templates](https://www.youtube.com/watch?v=QnDWIZuWYW0) |
| Frontend Betreuerprofil | [d904236](https://github.com/bayramorkun/petcare-app/commit/d904236) | [HWR – Full-stack web development, Kap. 4](https://hwrberlin.github.io/fswd/fswd-intro.html), [W3Schools – HTML Forms](https://www.w3schools.com/html/html_forms.asp) |
| Mitarbeit an der gemeinsamen REST-API und Einbindung der bereits erstellten Zugriffs- und Rollenprüfung (`applications.py`, Z. 443–446) | [24e54ae](https://github.com/bayramorkun/petcare-app/commit/24e54ae) (Teamleistung), [9bd8a8d](https://github.com/bayramorkun/petcare-app/commit/9bd8a8d) | [HWR – REST API](https://hwrberlin.github.io/fswd/api.html)|
---

## Portfolio Ownership

Die übergreifenden Aufgaben wurden in unserem Dreierteam größtenteils gemeinsam bearbeitet. Die gemeinsamen Tätigkeiten werden nachfolgend aufgeführt und durch die jeweiligen individuellen Beiträge ergänzt.


### Shared Portfolio Contributions

| Portfolio Task | Gemeinsame Arbeit | Proof |
| :-- | :-- | :-- |
| **Discovery Process** | Entwicklung der Produktidee, Definition der Problemstellung und Zielgruppen sowie Diskussion offener Fragestellungen. | [Product Discovery](../product-discovery/04-product-discovery.md), [b764b9c](https://github.com/bayramorkun/petcare-app/commit/b764b9c) |
| **App Scope** | Festlegung der Value Proposition, Eingrenzung des Funktionsumfangs und Überarbeitung des Konzepts nach Dozentenfeedback. | [26d5b03](https://github.com/bayramorkun/petcare-app/commit/26d5b03), [c5b9847](https://github.com/bayramorkun/petcare-app/commit/c5b9847) |
| **Product Rules** | Gemeinsame Festlegung der Geschäftsregeln und Abstimmung der Funktionen zwischen den Vertical Features. | [Product Discovery, Kap. 9](../product-discovery/04-product-discovery.md) |
| **API** | Gemeinsame Planung und Erstellung einer REST-API, mit der offene Betreuungsanfragen als JSON-Datei abgerufen werden können. Dabei wurden bereits vorhandene Funktionen aller drei Teammitglieder verwendet. Der Code wurde von Ilja für das Team hochgeladen. | [24e54ae](https://github.com/bayramorkun/petcare-app/commit/24e54ae) |
| **Data Integration** | Gemeinsame Planung der Tabellen, Tabellenbeziehungen und Constraints sowie schrittweise Erstellung der create_tables.sql durch alle Teammitglieder. | [c34a036](https://github.com/bayramorkun/petcare-app/commit/c34a036), [b3d6dde](https://github.com/bayramorkun/petcare-app/commit/b3d6dde), [857686a](https://github.com/bayramorkun/petcare-app/commit/857686a) |
| **User Experience** | Gemeinsame Entwicklung der Happy Paths und Abstimmung der UI-Scribbles, Seitenstruktur und Benutzerführung. | [26d5b03](https://github.com/bayramorkun/petcare-app/commit/26d5b03), [c5b9847](https://github.com/bayramorkun/petcare-app/commit/c5b9847) |
| **Design + Code Coherence** | Abstimmung der gemeinsamen technischen Projektstruktur und der Schnittstellen zwischen den Vertical Features. | Gemeinsamer Quellcode und Repository-Struktur |
| **Documentation Quality** | Gemeinsame Ausarbeitung der Projektdokumentation anhand der HWR-Vorlagen. | Projektdokumentation, [b764b9c](https://github.com/bayramorkun/petcare-app/commit/b764b9c) |

### Individual Portfolio Contributions

Zusätzlich zu den gemeinsam bearbeiteten Aufgaben habe ich folgende individuelle Beiträge geleistet:

| Portfolio Task | Individueller Beitrag | Proof |
| :-- | :-- | :-- |
| **API** | Planung der REST-API, Überprüfung der Dozentenvorgaben und gemeinsame Abstimmung der Umsetzung. | [24e54ae](https://github.com/bayramorkun/petcare-app/commit/24e54ae) (Teamleistung) |
| **API** | Mitarbeit bei der Einbindung meiner bereits erstellten Zugriffsprüfung, damit nur angemeldete Benutzer in der Betreuerrolle die JSON-Datei abrufen können (`applications.py`, Z. 443–446). | [9bd8a8d](https://github.com/bayramorkun/petcare-app/commit/9bd8a8d), [24e54ae](https://github.com/bayramorkun/petcare-app/commit/24e54ae) (Teamleistung) |
| **Data Integration** | Erstellung der Tabellen `users` und `sitter_profiles` mit den dazugehörigen Fremdschlüsseln und Datenbankregeln. | [c34a036](https://github.com/bayramorkun/petcare-app/commit/c34a036) |
| **Data Integration** | Anbindung der SQLite-Datenbank an Flask und Erstellung der `db.py` zur Verwaltung der Datenbankverbindung. | [c0072f4](https://github.com/bayramorkun/petcare-app/commit/c0072f4) |
| **Product Rules** | Umsetzung des Rollenwechsels, damit Benutzer beide Rollen mit einem einzigen Konto nutzen können. | [43a7485](https://github.com/bayramorkun/petcare-app/commit/43a7485) |
| **Product Rules** | Festlegung und Umsetzung der Zugriffsrechte, Pflichtfelder und Eingabeprüfungen für das Betreuerprofil. | [9bd8a8d](https://github.com/bayramorkun/petcare-app/commit/9bd8a8d) |
| **User Experience** | Erstellung der ersten UI-Scribbles in Figma, um die geplanten Seiten und Benutzerabläufe darzustellen. | [26d5b03](https://github.com/bayramorkun/petcare-app/commit/26d5b03) |
| **User Experience** | Anpassung der Benutzeroberfläche an die jeweilige Benutzerrolle und Einbindung von Erfolgs- und Fehlermeldungen. | [6e0d0bb](https://github.com/bayramorkun/petcare-app/commit/6e0d0bb), [d904236](https://github.com/bayramorkun/petcare-app/commit/d904236) |
| **Design + Code Coherence** | Aufteilung des Backends in einzelne Dateien für die Benutzerverwaltung, das Betreuerprofil und die Datenbankanbindung. Verwendung von Flask-Blueprints für eine übersichtliche Struktur. | [c0072f4](https://github.com/bayramorkun/petcare-app/commit/c0072f4), [aa06c60](https://github.com/bayramorkun/petcare-app/commit/aa06c60), [9bd8a8d](https://github.com/bayramorkun/petcare-app/commit/9bd8a8d) |
| **Design + Code Coherence** | Erstellung der Session-Verwaltung und von Funktionen, mit denen überprüft werden kann, ob ein Benutzer angemeldet ist und die benötigten Zugriffsrechte besitzt. | [aa06c60](https://github.com/bayramorkun/petcare-app/commit/aa06c60), [9bd8a8d](https://github.com/bayramorkun/petcare-app/commit/9bd8a8d) |
| **Design + Code Coherence** | Übernahme und Erweiterung der gemeinsamen HTML- und CSS-Basis, damit die verschiedenen Seiten einen einheitlichen Aufbau und ein einheitliches Erscheinungsbild haben. | [d0c7749](https://github.com/bayramorkun/petcare-app/commit/d0c7749), [a97f42d](https://github.com/bayramorkun/petcare-app/commit/a97f42d) |

---

## Design Decisions that I led

- [02: Speicherung und Verwaltung der Benutzerrollen](../design-decisions/dd-02.md)
- [03: Zentraler Zugriffsschutz mithilfe von Decorators](../design-decisions/dd-03.md)

---

## AI Directory

| # | AI Tool | Purpose of Use | Affected Sections (Code + Docs) | Remarks, Procedure, Prompts |
| :-- | :-- | :-- | :-- | :-- |
| 01 | ChatGPT | Codevorschläge zur Prüfung der Pflichtfelder und Benutzereingaben. | `auth.py` – `register()`, Pflichtfeldprüfung, Passwortlänge und Passwortbestätigung | Prompt: 1. Wie kann ich überprüfen, ob alle Pflichtfelder bei der Registrierung ausgefüllt wurden? 2. Wie kann ich die Passwortlänge und die Übereinstimmung der beiden eingegebenen Passwörter überprüfen? |
| 02 | ChatGPT | Vorschlag und Erklärung zur sicheren Speicherung und Überprüfung von Passwörtern. | `auth.py` – `generate_password_hash()`, `check_password_hash()` | Prompt: 1. Wie kann ich verhindern, dass Passwörter im Klartext in meiner SQLite-Datenbank gespeichert werden? 2. Wie überprüfe ich das Passwort anschließend beim Login? |
| 03 | ChatGPT | Codevorschläge und Erklärungen zur Session-Verwaltung. | `auth.py` – `login()`, `logout()`, `load_logged_in_user()` | Prompt: 1. Wie kann ich mit Flask-Sessions überprüfen, ob ein Benutzer bereits angemeldet ist? 2. Wie kann ich die Sitzung beim Logout beenden? |
| 04 | ChatGPT | Vorschlag und Erklärung eines Decorators zur Überprüfung des Anmeldestatus und zum Zugriffsschutz. | `auth.py` – `login_required()`, `@wraps(view)` | Prompt: Gibt es eine Möglichkeit, die Überprüfung des Anmeldestatus in einer Funktion zusammenzufassen, damit ich diese nicht bei jeder Route erneut schreiben muss? |
| 05 | ChatGPT | Unterstützung durch Codevorschläge für SQL-Abfragen zur Erstellung und Bearbeitung des Betreuerprofils. | `sitter.py` – `create_profile()`, `get_profile()`, `edit_profile()`, `INSERT`, `UPDATE`, `ON CONFLICT` | Prompt: 1. Wie könnten die SQL-Abfragen zur Erstellung und Bearbeitung des Betreuerprofils aussehen? 2. Wie kann ich verhindern, dass ein Benutzer mehrere Betreuerprofile erstellt? |
| 06 | ChatGPT | Vorschlag und Erklärung zur Verwendung einer JOIN-Abfrage. | `sitter.py` – `get_profile()`, `JOIN users ON sitter_profiles.user_id = users.id` | Prompt: Wie kann ich die Informationen aus der Tabelle `users` zusammen mit den Informationen aus `sitter_profiles` abrufen? |
| 07 | ChatGPT | Codevorschläge zur Fehlerbehandlung bei Datenbankoperationen. | `sitter.py` – `create_profile()`, `edit_profile()`, `except sqlite3.Error`, `db_con.rollback()` | Prompt: 1. Wie kann ich Datenbankfehler bei der Erstellung und Bearbeitung eines Betreuerprofils abfangen? 2. Wie kann ich verhindern, dass bei einem Fehler unvollständige Änderungen gespeichert werden? |
| 08 | ChatGPT | Vorschlag und Erklärung zur Verwendung regulärer Ausdrücke für die Telefonnummernprüfung. | `sitter.py` – `validate_profile_data()`, `re.fullmatch()` | Prompt: Wie kann ich überprüfen, ob die eingegebene Telefonnummer nur erlaubte Zeichen enthält und keine Buchstaben eingegeben werden? Welche Möglichkeiten bietet Python dafür? |
| 09 | ChatGPT | Codevorschläge und Erklärungen zur sicheren Konfiguration der Flask-Sessions. | `app.py` – `SECRET_KEY`, `os.environ.get("PETCARE_SECRET_KEY")`, `SESSION_COOKIE_HTTPONLY`, `SESSION_COOKIE_SAMESITE` | Prompt: 1. Wie kann ich den Secret Key verwenden, ohne diesen direkt im Code zu hinterlegen? 2. Welche Sicherheitseinstellungen sollte ich bei der Verwendung von Flask-Sessions berücksichtigen? |
| 10 | ChatGPT | Vergleich der Zugriffsprüfungen mit und ohne Decorators. | `dd-03.md` | KI-Codebeispiel selbst ausgeführt und Ergebnisse verglichen. |
| 11 | ChatGPT | Unterstützung bei der Formulierung und sprachlichen Überarbeitung der persönlichen Dokumentation. | `Orkun-Bayram.md` | Gib mir Vorschläge für die Verbesserung der sprachlichen Gestaltung für die Contributor-Datei. |
| 12 | ChatGPT | Unterstützung bei der Analyse von Fehlermeldungen. | `auth.py`, `sitter.py`, SQLite | Prompt: Ich bekomme diese Fehlermeldung. Kannst du mir erklären, warum der Fehler entsteht und wie ich ihn beheben kann? |
| | | | | |
| | | | | |
| | **UI / Frontend** | | | |
| | Figma AI | Erstellung von UI-Scribbles anhand eigener Vorlage. | Product Discovery – UI-Scribbles | Prompt: Erstelle anhand unserer Vorlage ein modernes und übersichtliches Design unter Beibehaltung der vorgesehenen Seitenstruktur. |
| | von Ilja | Erstellung der gemeinsamen HTML- und CSS-Basis anhand der vorhandenen UI-Scribbles. | `templates/base.html`, `templates/_icons.html`, `static/css/petcare.css` | Die gemeinsame Frontendbasis wurde von Ilja erstellt und anschließend als Grundlage für die Gestaltung der eigenen Benutzeroberflächen übernommen. |
| | ChatGPT | Unterstützung bei der Fertigstellung und Anpassung des Designs der Benutzeroberflächen. | `static/css/petcare.css`, Login, Registrierung und Betreuerprofil | Die von Ilja erstellte HTML- und CSS-Basis sowie die vorhandenen UI-Scribbles dienten als Grundlage. Die ergänzenden Design- und Codevorschläge wurden nach leichter Überarbeitung übernommen. Prompt: Unterstütze mich bei der Fertigstellung des Designs meiner Seiten. Orientiere dich dabei an unseren UI-Scribbles und behalte die vorhandene gemeinsame HTML- und CSS-Basis bei. |
| | **UI / Frontend – Detaillierte KI-Nutzung** | | | |
| | ChatGPT | Unterstützung bei der Gestaltung des Betreuerprofils. | `templates/sitter/profile.html`, `templates/sitter/profile_form.html` | Prompt: Wie könnte man die Profilinformationen übersichtlicher darstellen? |
| | ChatGPT | Erklärung zur Verwendung von Jinja-Templates. | `templates/base_auth.html`, HTML-Templates | Prompt: Wie kann ich mehrere HTML-Seiten auf einer gemeinsamen Vorlage aufbauen? |
| | ChatGPT | Unterstützung bei der Gestaltung des Betreuerprofils. | `templates/sitter/profile.html`, `templates/sitter/profile_form.html` | Prompt: Wie könnte man die Profilinformationen übersichtlicher darstellen? |