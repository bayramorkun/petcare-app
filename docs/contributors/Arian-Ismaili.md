[← Contributors](README.md)

# Arian Ismaili

## Meta-Goals

### Target grade

Ich strebe in diesem Modul eine Note mit einer 1 vor dem Komma an (Bereich 1,0 bis 1,7), um meine praktischen Leistungen im Web-Development adäquat widerzuspiegeln.

### Personal goals

Mein zentrales Ziel in diesem Semesterprojekt ist es, meine Kenntnisse in Python vertiefend auf moderne Webarchitekturen anzuwenden. Neben der serverseitigen Anwendungslogik möchte ich ein tiefes Verständnis für das Zusammenspiel aus relationalen Datenbanken, sauberem Routing und modularer Template-Struktur entwickeln. Zudem ist es mir wichtig, professionelle Git- und Branching-Workflows in einem kollaborativen Teamkontext routiniert einzusetzen.

---

## Eidesstattliche Erklärung

**[ Arian Ismaili, Matrikelnr.: 77208859277 ]**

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

| Activities | Proof, e.g., git commits | Sources used |
| :-- | :-- | :-- |
| Tabellen `pets` und `care_requests` in `create_tables.sql` angelegt (Fremdschlüssel, Constraints) | [b3d6dde](https://github.com/bayramorkun/petcare-app/commit/b3d6dde) | [Notebook Intro, Kap. 3.1](https://hwrberlin.github.io/fswd/fswd-intro.html) |
| Blueprint `pets` und Rollenprüfung `owner_required` (nur aktive Besitzerrolle) | [d991502](https://github.com/bayramorkun/petcare-app/commit/d991502), [71fc30e](https://github.com/bayramorkun/petcare-app/commit/71fc30e) | Aufbau von `sitter.py` (Orkun); [W3Schools Decorators](https://www.w3schools.com/python/python_decorators.asp); [YouTube: Python Website Full Tutorial - Flask, Authentication, Databases & More](https://www.youtube.com/watch?v=dam0GPOAvVI);|
| Überprüfung der Haustierdaten (Pflichtfelder, Tierart, Alter, Längen) | [9ab6fad](https://github.com/bayramorkun/petcare-app/commit/9ab6fad) | Aufbau von `sitter.py` (Orkun); [W3Schools Try Except](https://www.w3schools.com/python/python_try_except.asp); [YouTube: Flask Tutorial Part 3 - Forms and User Input](https://www.youtube.com/watch?v=UIJKdCIEXUQ);|
| Haustier anlegen und eigene Haustiere anzeigen (Route, SQL mit Platzhaltern, Templates `form.html` und `list.html`) | [d423c32](https://github.com/bayramorkun/petcare-app/commit/d423c32), [27f206a](https://github.com/bayramorkun/petcare-app/commit/27f206a) | [Notebook Flask, Kap. 6.2](https://hwrberlin.github.io/fswd/flask.html); [Notebook User Interfaces, Kap. 2.1](https://hwrberlin.github.io/fswd/user-interfaces.html); [W3Schools SQL Injection](https://www.w3schools.com/sql/sql_injection.asp); [W3Schools SQL Parameters](https://www.w3schools.com/sql/sql_parameterized_queries.asp); [W3Schools SQLite Injection](https://www.w3schools.com/sqlite/sqlite_injection.asp); [W3Schools SQLite with Python](https://www.w3schools.com/sqlite/sqlite_python.asp); [YouTube: Flask SQLite Web Application Step by Step Tutorial](https://www.youtube.com/watch?v=v3CSQkPJtAc); [YouTube: Flask Tutorial Part 3 - Forms and User Input](https://www.youtube.com/watch?v=UIJKdCIEXUQ); |
| Navigation „Meine Haustiere“ in `base.html` | [44a6c97](https://github.com/bayramorkun/petcare-app/commit/44a6c97), [17dc4a2](https://github.com/bayramorkun/petcare-app/commit/17dc4a2) | `base.html`  |
| Haustier bearbeiten (nur eigene Haustiere, gemeinsames Formular für Anlegen und Bearbeiten) | [2088c89](https://github.com/bayramorkun/petcare-app/commit/2088c89) | [Notebook Flask, Kap. 5.3](https://hwrberlin.github.io/fswd/flask.html);|
| Haustier löschen per POST, mit Schutz bei bestehenden Betreuungsanfragen (`ON DELETE RESTRICT`) | [26fa478](https://github.com/bayramorkun/petcare-app/commit/26fa478), [e93dd61](https://github.com/bayramorkun/petcare-app/commit/e93dd61) | Folie 9 „Flask URL Path Routing“ (HTML-Formulare nur GET/POST); [Notebook Intro, Kap. 3.1](https://hwrberlin.github.io/fswd/fswd-intro.html);|
| Grundgerüst und Überprüfung der Betreuungsanfragen (eigenes Haustier, Zeitraum, Ort) | [d6720bb](https://github.com/bayramorkun/petcare-app/commit/d6720bb), [765336a](https://github.com/bayramorkun/petcare-app/commit/765336a) | [W3Schools Python Datetime](https://www.w3schools.com/python/python_datetime.asp); [W3Schools datetime Module](https://www.w3schools.com/python/ref_module_datetime.asp); [YouTube: Flask Tutorial Part 3 - Forms and User Input](https://www.youtube.com/watch?v=UIJKdCIEXUQ);|
| Betreuungsanfragen erstellen und anzeigen (Besitzerprüfung über `JOIN` mit `pets`, Templates mit Datumsfeldern) | [954b845](https://github.com/bayramorkun/petcare-app/commit/954b845), [e2246fe](https://github.com/bayramorkun/petcare-app/commit/e2246fe) | [W3Schools INNER JOIN](https://www.w3schools.com/sql/sql_join_inner.asp); [W3Schools input type date](https://www.w3schools.com/tags/att_input_type_date.asp); [Notebook User Interfaces, Kap. 2.2](https://hwrberlin.github.io/fswd/user-interfaces.html); [YouTube: Flask SQLite Web Application Step by Step Tutorial](https://www.youtube.com/watch?v=v3CSQkPJtAc) |
| Detailansicht, Bearbeiten und Löschen von Anfragen (nur solange kein Betreuer gewählt ist), Navigation „Meine Anfragen“ | [e9bf05a](https://github.com/bayramorkun/petcare-app/commit/e9bf05a), [48e710b](https://github.com/bayramorkun/petcare-app/commit/48e710b) |[W3Schools SQL UPDATE](https://www.w3schools.com/sql/sql_update.asp); [W3Schools SQL DELETE](https://www.w3schools.com/sql/sql_delete.asp); [W3Schools SQL NULL Values](https://www.w3schools.com/sql/sql_null_values.asp); [W3Schools SQL IN](https://www.w3schools.com/sql/sql_in.asp) |
| Datenbank mit Testdaten für die Abgabe erstellt | [94a79b8](https://github.com/bayramorkun/petcare-app/commit/94a79b8) | [Notebook Intro, Kap. 3.3–3.4](https://hwrberlin.github.io/fswd/fswd-intro.html) |
| REST-API (Teamleistung): Bereitstellung der Haustier- und Anfragedaten und Festlegung der JSON-Felder (`id`, `species`, `city`, `start_date`, `end_date`) in `applications.py` | [24e54ae](https://github.com/bayramorkun/petcare-app/commit/24e54ae) (gemeinsamer Commit, gepusht von Ilja) | [Notebook API](https://hwrberlin.github.io/fswd/api.html); Folien „Designing REST APIs for Web Apps“ |
---

## Portfolio Ownership

| Portfolio Task | Proof |
| :-- | :-- |
## Portfolio Ownership

Meine Portfolios laut Aufgabenverteilung: **App Scope, Product Rules, Documentation Quality**.

Die übergreifenden Aufgaben wurden in unserem Dreierteam größtenteils gemeinsam bearbeitet. Gemeinsame Arbeiten sind als Teamleistung gekennzeichnet.

| Portfolio Task | Proof |
| :-- | :-- |
| **App Scope** (eigenes Portfolio, Teamleistung, Commits von Orkun): Value Proposition und Target Scope mit dem Team abgestimmt, Dozentenfeedback aufgenommen, Zusatzfunktionen bewusst begrenzt | [26d5b03](https://github.com/bayramorkun/petcare-app/commit/26d5b03), [c5b9847](https://github.com/bayramorkun/petcare-app/commit/c5b9847) |
| **Product Rules** (eigenes Portfolio): Besitzrechte und erlaubte Aktionen umgesetzt: Betreuungsanfragen nur für eigene Haustiere; Bearbeiten und Löschen nur, solange kein Betreuer gewählt ist; Haustiere mit bestehenden Anfragen können nicht gelöscht werden | [765336a](https://github.com/bayramorkun/petcare-app/commit/765336a), [e9bf05a](https://github.com/bayramorkun/petcare-app/commit/e9bf05a), [26fa478](https://github.com/bayramorkun/petcare-app/commit/26fa478) |
| **Product Rules** (eigenes Portfolio, Teamleistung): Abstimmung zwischen Webanwendung und API, damit die API dieselben Regeln für offene Anfragen nutzt wie die Weboberfläche | [24e54ae](https://github.com/bayramorkun/petcare-app/commit/24e54ae) |
| **Documentation Quality** (eigenes Portfolio): Contributor-Seite angelegt und gepflegt; README mit Installation, Start und Test-Logins; Vorlagen-Datei im Ordner `docs/contributors` entfernt | [8916cf8](https://github.com/bayramorkun/petcare-app/commit/8916cf8), [023dd3c](https://github.com/bayramorkun/petcare-app/commit/023dd3c), [b5b6467](https://github.com/bayramorkun/petcare-app/commit/b5b6467) |
| **Discovery Process** (Teamleistung, Commit von Ilja): Mitarbeit an Produktidee, Problemstellung und Zielgruppen | [Product Discovery](../product-discovery/04-product-discovery.md), [b764b9c](https://github.com/bayramorkun/petcare-app/commit/b764b9c) |
| **Data Integration**: Tabellen `pets` und `care_requests` mit Fremdschlüsseln und Constraints; Verknüpfung von Anfragen und Haustieren über `JOIN` | [b3d6dde](https://github.com/bayramorkun/petcare-app/commit/b3d6dde), [954b845](https://github.com/bayramorkun/petcare-app/commit/954b845) |
| **API** (Teamleistung): Datengrundlage und Festlegung der JSON-Felder für `GET /api/requests` | [24e54ae](https://github.com/bayramorkun/petcare-app/commit/24e54ae) |
| **User Experience**: Leere Zustände mit direktem Link zum nächsten Schritt, verständliche Fehlermeldungen, Navigation „Meine Haustiere“ und „Meine Anfragen“ | [27f206a](https://github.com/bayramorkun/petcare-app/commit/27f206a), [e2246fe](https://github.com/bayramorkun/petcare-app/commit/e2246fe), [44a6c97](https://github.com/bayramorkun/petcare-app/commit/44a6c97), [e9bf05a](https://github.com/bayramorkun/petcare-app/commit/e9bf05a) |
| **Design + Code Coherence**: Aufbau von `pets.py` und `care_requests.py` nach dem gemeinsamen Muster aus `sitter.py`; eigenes URL-Präfix `/care-requests`; JavaScript aus dem Lösch-Button entfernt | [d991502](https://github.com/bayramorkun/petcare-app/commit/d991502), [d6720bb](https://github.com/bayramorkun/petcare-app/commit/d6720bb), [e93dd61](https://github.com/bayramorkun/petcare-app/commit/e93dd61) |

---

## Design Decisions that I led

- [03: Haustierdaten in der Anfrage – Verweis auf Haustierprofil oder Kopie?](../design-decisions/dd-03.md)
- [04: Eine Betreuungsanfrage für ein Haustier oder für mehrere?](../design-decisions/dd-04.md)

---

## AI Directory

| #   | AI Tool | Purpose of Use | Affected Sections (Code + Docs) | Remarks, Procedure, Prompts |
| :-- | :--     | :--            | :--                             | :--                         |
| 1 | Claude | Fachliche Abwägung zur Datenintegrität (Löschverhalten bei Fremdschlüsseln) | `sql/create_tables.sql` (Commit: `b3d6dde`) | **Vorgehen:** Schema nach Notebook Intro (Kap. 3.1) selbst entworfen und lokal getestet. **Prompt:** *„Welche logischen Vor- und Nachteile hat `ON DELETE RESTRICT` gegenüber `ON DELETE CASCADE`, wenn ein Haustier gelöscht werden soll, für das noch laufende Betreuungsanfragen existieren?“* |
| 2 | Claude | Konzeptionelles Verständnis von Python-Decorators vor eigener Umsetzung | Blueprint & `@owner_required` (Commits: `d991502`, `71fc30e`) | **Vorgehen:** W3Schools-Kapitel zu Python Decorators durchgearbeitet und Blueprint/Decorator selbst geschrieben. **Prompt:** *„Erkläre mir an einem alltagsnahen Beispiel ohne Code, wie das Grundprinzip von Python-Decorators funktioniert, nachdem ich mir das Kapitel auf W3Schools durchgelesen habe.“* |
| 3 | Claude | Brainstorming fachlicher Randfälle (Edge Cases) für Formular-Eingaben | Validierung der Haustierdaten (Commit: `9ab6fad`) | **Vorgehen:** Serverseitige `try/except`-Validierung eigenständig gecodet. **Prompt:** *„Welche fachlichen Randfälle (z. B. unrealistisches Alter oder fehlende Pflichtangaben) sollte ich bei einem Haustier-Formular aus Nutzersicht abfangen?“* |
| 4 | Claude | Vertiefung des Sicherheitskonzepts hinter parametrisierten SQL-Abfragen | Haustiere anlegen & anzeigen (Commits: `d423c32`, `27f206a`) | **Vorgehen:** Grundlagen aus Notebook Flask (Kap. 6.2) & W3Schools erarbeitet; Routen und Templates komplett selbst entwickelt. **Prompt:** *„Erkläre mir bildlich, warum das Trennen von SQL-Befehl und Nutzerdaten bei parametrisierten Abfragen vor SQL-Injection schützt.“* |
| 5 | Claude | UX-Überlegung zur Vermeidung versehentlicher Löschvorgänge | Haustier bearbeiten & löschen (Commits: `2088c89`, `26fa478`, `e93dd61`) | **Vorgehen:** Auf Basis von Folie 9 (*Flask URL Path Routing*) und W3Schools Update-/Delete-Routen samt Sicherheitsabfrage selbst umgesetzt. **Prompt:** *„Worauf muss man bei der Nutzerführung achten, damit ein Nutzer ein Haustier nicht aus Versehen mit einem Klick endgültig löscht?“* |
| 6 | Claude | Klärung fachlicher Status-Übergänge im Vermittlungsprozess | Detailansicht & Statusprüfung (Commits: `e9bf05a`, `48e710b`) | **Vorgehen:** SQL-Abfragen und UI-Buttons in der Detailansicht eigenständig implementiert. **Prompt:** *„Welche Status-Übergänge sind im Lebenszyklus einer Betreuungsanfrage (z. B. offen, vergeben, abgeschlossen) fachlich sinnvoll?“* |
| 7 | Claude | Fachliche Checkliste für zeitliche Plausibilitätsprüfungen | Betreuungsanfragen erstellen & anzeigen (Commits: `d6720bb`, `765336a`, `954b845`, `e2246fe`) | **Vorgehen:** Auf Basis von Notebook UI (Kap. 2.2), W3Schools (`datetime`, `INNER JOIN`) und YouTube-Tutorials `datetime`-Prüfung und Templates komplett selbst geschrieben. **Prompt:** *„Welche zeitlichen Plausibilitätsprüfungen (z. B. Startdatum in der Vergangenheit oder Enddatum vor Startdatum) sind bei einer Buchungsanfrage sinnvoll?“* |
| 8 | Claude | Erstellung eines manuellen Testplans für verschiedene Nutzer-Szenarien | Testdatenbank mit Demo-Konten (Commit: `9ffdf9c`) | **Vorgehen:** Demo-Datensätze auf Basis von Notebook Intro (Kap. 3.3–3.4) selbst erstellt und alle User Flows manuell im Browser geprüft. **Prompt:** *„Welche realistischen Test-Szenarien (z. B. Besitzer mit mehreren Tieren, offene vs. vergebene Anfragen) sollte ich beim manuellen Durchklicken meiner App testen?“* |
| 9 | Claude | Rein sprachliches Gegenlesen eigener Architekturentscheidungen | Design Decisions DD-03 & DD-04 (Commits: `47c9eb9`, `ed72ffb`) | **Vorgehen:** Eigene technische Begründungen zur Normalisierung und zu parametrisierten `INNER JOIN`-Queries verfasst und auf Verständlichkeit prüfen lassen. **Prompt**: *„Lies dir meine selbst geschriebenen Notizen zu DD-03 und DD-04 durch – ist die Argumentation zur Normalisierung und Datensicherheit für einen Außenstehenden schlüssig?“* |