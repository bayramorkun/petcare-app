[← Contributors](README.md)

# Ilja Makarchuk

## Meta-Goals

### Target grade

Ich strebe in diesem Modul mindestens eine Note von 2,0 an, um meine praktischen Leistungen im Web-Development angemessen widerzuspiegeln.

### Personal goals

Mein Ziel in diesem Kurs Full Stack Web Development ist es, die Grundlagen der Webentwicklung besser zu verstehen und praktisch anzuwenden. Ich möchte lernen, wie Frontend, Backend und Datenbanken zusammenarbeiten, um eigene Webanwendungen erstellen zu können.

---

## Eidesstattliche Erklärung

**[ Ilja Makarchuk, Matrikelnr.: 77211988053 ]**

Ich erkläre an Eides statt:

Diese Arbeit habe ich selbständig und eigenhändig erstellt. Die den benutzten Quellen wörtlich oder inhaltlich entnommenen Stellen habe ich als solche kenntlich gemacht. Diese Erklärung gilt für jeglichen als Projektergebnis eingereichten Inhalt, einschließlich Quellcode, Texte und Illustrationen.

KI-Systeme (z.B. LLM-basierte Werkzeuge) habe ich ausschließlich als Hilfsmittel gemäß der Vorgaben im Modul eingesetzt. Insbesondere habe ich zu keiner Zeit und in keiner Weise agentische Systeme ("Agentic AI") genutzt. Jegliche Nutzung habe ich vollständig und gemäß der geltenden Regeln und Vorgaben an HWR Berlin und Fachbereich 1 dokumentiert. 

Mir ist bewusst, dass folgendes als Täuschungsversuch gewertet wird und zu einer Beurteilung der Modulleistung mit "nicht ausreichend" führt:

- Die wörtliche oder nahezu wörtliche Wiedergabe von fremden Inhalten - einschließlich KI-generierte Inhalte - ohne Quellenangabe;
- Die nicht vollständige Offenlegung genutzter KI-Systeme;
- Jegliche Nutzung von Agentic AI.

Mir ist weiterhin bewusst, dass ich, sofern ich zur Erstellung dieser Arbeit KI-basierte Hilfsmittel verwendet habe, die Verantwortung für eventuell durch die KI generierte fehlerhafte oder verzerrte Inhalte, fehlerhafte Referenzen, Verstöße gegen das Datenschutz- und Urheberrecht oder Plagiate trage.

---
## Note

Die REST-API wurde gemeinschaftlich im Team entwickelt. Dabei übernahm jedes Teammitglied einen bestimmten Teilbereich der API. Die verschiedenen Beiträge umfassten die Authentifizierung und Rechteverwaltung, die Datenstruktur, die bestehende Geschäftslogik sowie den JSON-Export. Die Implementierung wurde von Ilja stellvertretend für das gesamte Team committet und auf GitHub hochgeladen.

## Vertical Feature Ownership

| Activities | Proof, e.g., git commits | Sources used |
| :-- | :-- | :-- |
| Datenbanktabelle für Bewerbungen mit Status und Entscheidungszeitpunkt angelegt; doppelte Bewerbungen und mehrere angenommene Bewerbungen pro Anfrage werden verhindert. | [857686a](https://github.com/bayramorkun/petcare-app/commit/857686a), [a1a1d97](https://github.com/bayramorkun/petcare-app/commit/a1a1d97); `sql/create_tables.sql` – Tabelle `applications` | [SQLite – CREATE TABLE](https://www.sqlite.org/lang_createtable.html), [SQLite – Partial Indexes](https://www.sqlite.org/partialindex.html), AI |
| Dashboard für Haustierbetreuer mit offenen Betreuungsanfragen und Filter nach Stadt und Tierart erstellt. | [8e8231f](https://github.com/bayramorkun/petcare-app/commit/8e8231f), [4d96799](https://github.com/bayramorkun/petcare-app/commit/4d96799); `applications.py` – `dashboard()`, `list_open_requests()` | [Flask – Blueprints](https://flask.palletsprojects.com/en/stable/blueprints/), [Flask – request.args](https://flask.palletsprojects.com/en/stable/quickstart/#the-request-object) |
| Detailansicht für Betreuungsanfragen aus Sicht der Betreuer erstellt. | [1c523a1](https://github.com/bayramorkun/petcare-app/commit/1c523a1), [4d96799](https://github.com/bayramorkun/petcare-app/commit/4d96799); `applications.py` – `request_details()`, `get_request_details()`; `templates/sitter/applications_details.html` | [Jinja – Templates](https://jinja.palletsprojects.com/en/stable/templates/), AI |
| Bewerbungsprozess mit optionaler Nachricht und Regelprüfung umgesetzt (nur Betreuer mit Profil, keine eigenen, vergebenen oder vergangenen Anfragen, keine doppelte Bewerbung). | [0cbed52](https://github.com/bayramorkun/petcare-app/commit/0cbed52), [199cb6a](https://github.com/bayramorkun/petcare-app/commit/199cb6a); `applications.py` – `apply_for_request()` | [Python – sqlite3](https://docs.python.org/3/library/sqlite3.html) |
| Verwaltungsansicht für Bewerbungen aus Sicht der Tierbesitzer erstellt. | [336a4f7](https://github.com/bayramorkun/petcare-app/commit/336a4f7); `applications.py` – `manage_applications()`, `list_applicants()`; `templates/owner/manage_applications.html` | [Jinja – Templates](https://jinja.palletsprojects.com/en/stable/templates/) |
| Annehmen und Ablehnen von Bewerbungen umgesetzt; nach der Annahme werden alle anderen Bewerbungen automatisch abgelehnt| [0cbed52](https://github.com/bayramorkun/petcare-app/commit/0cbed52), [336a4f7](https://github.com/bayramorkun/petcare-app/commit/336a4f7), [24e54ae](https://github.com/bayramorkun/petcare-app/commit/24e54ae); `applications.py` – `accept_application()`, `reject_application()`, `accept()`, `reject()` | [Python – sqlite3 Transaktionen](https://docs.python.org/3/library/sqlite3.html#transaction-control), AI |
| Übersicht und Nachverfolgung des Bewerbungsstatus für Betreuer erstellt. | [336a4f7](https://github.com/bayramorkun/petcare-app/commit/336a4f7); `applications.py` – `my_applications()`, `list_my_applications()`; `templates/sitter/my_application.html` | [Flask – Templates](https://flask.palletsprojects.com/en/stable/tutorial/templates/) |
| Freigabe der Kontaktdaten erst nach erfolgreicher Vermittlung und nur für die beiden Beteiligten umgesetzt. | [c1d04b9](https://github.com/bayramorkun/petcare-app/commit/c1d04b9), [336a4f7](https://github.com/bayramorkun/petcare-app/commit/336a4f7); `applications.py` – `get_contact_details()`, `list_applicants()` | [SQLite – CASE](https://www.sqlite.org/lang_expr.html#the_case_expression) |
| REST API (team contribution): Reuse of existing query logic and implementation of JSON file export | [24e54ae](https://github.com/bayramorkun/petcare-app/commit/24e54ae) |



---

### Shared Portfolio Contributions

| Portfolio Task | Gemeinsame Arbeit | Proof |
| :-- | :-- | :-- |
| *Discovery Process* | Entwicklung der Produktidee, Definition der Problemstellung und Zielgruppen sowie Diskussion offener Fragestellungen. | [Product Discovery](../product-discovery/04-product-discovery.md), [b764b9c](https://github.com/bayramorkun/petcare-app/commit/b764b9c) |
| *App Scope* | Festlegung der Value Proposition, Eingrenzung des Funktionsumfangs und Überarbeitung des Konzepts nach Dozentenfeedback. | [26d5b03](https://github.com/bayramorkun/petcare-app/commit/26d5b03), [c5b9847](https://github.com/bayramorkun/petcare-app/commit/c5b9847) |
| *Product Rules* | Gemeinsame Festlegung der Geschäftsregeln und Abstimmung der Funktionen zwischen den Vertical Features. | [Product Discovery, Kap. 9](../product-discovery/04-product-discovery.md) |
| *Data Integration* | Gemeinsame Planung der Tabellen, Tabellenbeziehungen und Constraints sowie schrittweise Erstellung der create_tables.sql durch alle Teammitglieder. | [c34a036](https://github.com/bayramorkun/petcare-app/commit/c34a036), [b3d6dde](https://github.com/bayramorkun/petcare-app/commit/b3d6dde), [857686a](https://github.com/bayramorkun/petcare-app/commit/857686a) |
| *User Experience* | Gemeinsame Entwicklung der Happy Paths und Abstimmung der UI-Scribbles, Seitenstruktur und Benutzerführung. | [26d5b03](https://github.com/bayramorkun/petcare-app/commit/26d5b03), [c5b9847](https://github.com/bayramorkun/petcare-app/commit/c5b9847) |
| *Design + Code Coherence* | Abstimmung der gemeinsamen technischen Projektstruktur und der Schnittstellen zwischen den Vertical Features. | Gemeinsamer Quellcode und Repository-Struktur |
| *Documentation Quality* | Gemeinsame Ausarbeitung der Projektdokumentation anhand der HWR-Vorlagen. | Projektdokumentation, [b764b9c](https://github.com/bayramorkun/petcare-app/commit/b764b9c) |
|

### Individual Portfolio Contributions

| Portfolio Task | Individueller Beitrag | Proof |
| :-- | :-- | :-- |
| *Repository Delivery* | Zusammenführung der Feature-Branches von Orkun und Arian in meinen Branch inklusive Konfliktlösung sowie Mergen der Pull Requests in `main`. | [8e8231f](https://github.com/bayramorkun/petcare-app/commit/8e8231f), [7f87e3b](https://github.com/bayramorkun/petcare-app/commit/7f87e3b), [b4de757](https://github.com/bayramorkun/petcare-app/commit/b4de757), [PR #3](https://github.com/bayramorkun/petcare-app/pull/3), [PR #4](https://github.com/bayramorkun/petcare-app/pull/4), [PR #8](https://github.com/bayramorkun/petcare-app/pull/8) |
| *Data Integration* | Erstellung des ER-Modells für die gesamte Datenbank (`users`, `sitter_profiles`, `pets`, `care_requests`, `applications`) sowie Ergänzung der Tabelle `applications` mit Constraints, die die Verbindung zu den Tabellen von Orkun und Arian herstellt. | [ER-Diagramm](../ER-Diagramm/PetCare_ER-Diagramm.pdf), [3fbfb11](https://github.com/bayramorkun/petcare-app/commit/3fbfb11), [857686a](https://github.com/bayramorkun/petcare-app/commit/857686a), [a1a1d97](https://github.com/bayramorkun/petcare-app/commit/a1a1d97) |
| *API* | Implementierung der REST-API `GET /api/requests` :Mein Anteil: Wiederverwendung von list_open_requests() und JSON-Export in export_requests() | [24e54ae](https://github.com/bayramorkun/petcare-app/commit/24e54ae), `applications.py` – `export_requests()` |



## Abschließende Funktionstests

| Teammitglied | Testverantwortung |
|---|---|
| Orkun | Authentifizierung, Rollenprüfung und HTTP-Statuscodes |
| Arian | Korrektheit der ausgegebenen Daten und Einhaltung der Produktregeln |
| Ilja | Funktion des Endpunkts, JSON-Format und Dateidownload |

---

## Design Decisions that I led

- [00: Title](../design-decisions/dd-00.md)
- [01: Bewerbungsstatus als eigenes Feld mit Entscheidungszeitpunkt](../Design_Decision_Ilja/Bewerbungsstatus)
- [02: Betreuer Navigation](../Design_Decision_Ilja/Betreuer-Navigation)
- [03: Kontaktdatenfreigabe](../Design_Decision_Ilja/Kontaktdatenfreigabe)

---

## AI Directory

| #   | AI Tool | Purpose of Use | Affected Sections (Code + Docs) | Remarks, Procedure, Prompts |
| :-- | :--     | :--            | :--                             | :--                         |
|     | ***UI / Frontend*** | | | |
| 01  | Figma AI | Erstellung von UI-Scribbles anhand eigener Vorlage. | Product Discovery – UI-Scribbles (`docs/assets/images/`) | Prompt (sinngemäß): Erstelle anhand unserer Vorlage ein modernes und übersichtliches Design unter Beibehaltung der vorgesehenen Seitenstruktur. |
| 02  | Claude | Erstellung der gemeinsamen HTML- und CSS-Basis anhand der vorhandenen UI-Scribbles. | `templates/base.html`, `templates/_icons.html`, `static/css/petcare.css` ([c1d04b9](https://github.com/bayramorkun/petcare-app/commit/c1d04b9), [8e8231f](https://github.com/bayramorkun/petcare-app/commit/8e8231f)) | Ich habe die gemeinsame Frontendbasis mithilfe von KI erstellt, anschließend angepasst und kommentiert und als Grundlage für meine eigenen Seiten verwendet.|
| 03  | ChatGPT | Unterstützung bei der Fertigstellung und Anpassung des Designs der Benutzeroberflächen. | `static/css/petcare.css`, Login, Registrierung und Betreuerprofil | Die von mir erstellte HTML- und CSS-Basis sowie die vorhandenen UI-Scribbles dienten als Grundlage. Die ergänzenden Design- und Codevorschläge wurden nach leichter Überarbeitung übernommen. Prompt: Unterstütze mich bei der Fertigstellung des Designs meiner Seiten. Orientiere dich dabei an unseren UI-Scribbles und behalte die vorhandene gemeinsame HTML- und CSS-Basis bei. |
| 04  | Claude | Erstellung der Seiten-Templates meines Features anhand der UI-Scribbles und der gemeinsamen HTML/CSS-Basis. | `templates/sitter/sitter_dashboard.html`, `templates/sitter/applications_details.html`, `templates/sitter/my_application.html`, `templates/owner/manage_applications.html` ([8e8231f](https://github.com/bayramorkun/petcare-app/commit/8e8231f), [1c523a1](https://github.com/bayramorkun/petcare-app/commit/1c523a1), [336a4f7](https://github.com/bayramorkun/petcare-app/commit/336a4f7)) | Die KI-Vorschläge für Aufbau und Markup der Seiten habe ich an unsere Routen und Datenbankfelder angepasst (z. B. Status-Texte, Datumsformat, Tierarten) und kommentiert.|
|     | ***Backend / Datenbank*** | | | |
| 05  | ChatGPT | Unterstützung beim Entwurf der Datenbank-Constraints für Bewerbungen. | `sql/create_tables.sql` – Tabelle `applications`, CHECK-Constraints für `status`/`decided_at`, partieller Index `idx_applications_one_accepted` ([857686a](https://github.com/bayramorkun/petcare-app/commit/857686a), [a1a1d97](https://github.com/bayramorkun/petcare-app/commit/a1a1d97)) | Ich habe die KI gefragt, wie sich doppelte Bewerbungen und mehrere angenommene Bewerbungen pro Anfrage auf Datenbankebene verhindern lassen. Die Vorschläge habe ich übernommen und mit der SQLite-Dokumentation geprüft.|
| 06  | Claude | Unterstützung bei der Bewerbungs- und Vermittlungslogik, insbesondere der Transaktion beim Annehmen. | `applications.py` – `apply_for_request()`, `accept_application()`, `list_open_requests()` ([0cbed52](https://github.com/bayramorkun/petcare-app/commit/0cbed52), [c1d04b9](https://github.com/bayramorkun/petcare-app/commit/c1d04b9)) | Die Absicherung gegen gleichzeitiges Bestätigen (`WHERE selected_sitter_id IS NULL` + `rowcount`) und das automatische Ablehnen der übrigen Bewerbungen in einer Transaktion habe ich mit KI-Unterstützung umgesetzt. Danach habe ich den Code angepasst und ausführlich kommentiert ([c1d04b9](https://github.com/bayramorkun/petcare-app/commit/c1d04b9)).|
|     | ***Dokumentation*** | | | |
| 07  | ChatGPT | Unterstützung bei Struktur und Formulierung der Product Discovery. | `docs/product-discovery/04-product-discovery.md` ([b764b9c](https://github.com/bayramorkun/petcare-app/commit/b764b9c), [8aae571](https://github.com/bayramorkun/petcare-app/commit/8aae571)) | Die Inhalte (Problem, Zielgruppen, Anforderungen) stammen aus unserer Teamarbeit. Die KI hat bei Gliederung und Ausformulierung geholfen; den Text habe ich überarbeitet.|
| 08  | Claude (Anthropic) | Erstellung des ER-Diagramms auf Grundlage des vorhandenen Datenbankschemas. | `docs/ER-Diagramm/PetCare_ER-Diagramm.pdf` ([3fbfb11](https://github.com/bayramorkun/petcare-app/commit/3fbfb11)) | Grundlage war unser eigenes Schema in `sql/create_tables.sql`. Das Ergebnis wurde mit den Tabellen, Schlüsseln und Beziehungen im Schema abgeglichen. Prompt Erstelle aus diesem SQL-Schema ein ER-Diagramm mit allen Tabellen, Primär- und Fremdschlüsseln und Kardinalitäten. |