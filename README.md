# PetCare

PetCare ist eine Peer-to-Peer-Plattform zur Vermittlung von Haustierbetreuung.
Haustierbesitzer legen Profile für ihre Tiere an und erstellen Betreuungsanfragen.
Haustierbetreuer finden offene Anfragen, können diese nach Ort und Tierart filtern, bewerben sich und werden vom Besitzer ausgewählt.

Projekt im Modul Full-Stack Web Development (HWR Berlin), Team: Orkun Bayram, Ilja Makarchuk, Arian Ismaili.

## Technik

- Python 3.11 oder neuer
- Flask, Jinja2
- SQLite (Datenbankdatei: `instance/petcare.sqlite`)
- HTML und CSS

## Installation

Voraussetzung: Python 3.11 oder neuer sowie Git sind installiert.

```
git clone https://github.com/bayramorkun/petcare-app.git
cd petcare-app
python -m venv .venv
```

Unter macOS gegebenenfalls `python3 -m venv .venv` verwenden.

Virtuelle Umgebung aktivieren:

- Windows (CMD): `.venv\Scripts\activate`
- macOS: `source .venv/bin/activate`

Abhängigkeiten installieren:

```
pip install -r requirements.txt
```

## App starten

Für Login und Sessions wird ein Secret Key benötigt. Der hier angegebene Schlüssel ist ausschließlich für die lokale Entwicklung und Demonstration vorgesehen.

- Windows (CMD): `set PETCARE_SECRET_KEY=petcare-test-key`
- macOS: `export PETCARE_SECRET_KEY=petcare-test-key`

Dann starten:

```
flask --app app run --debug
```

Die App läuft unter http://127.0.0.1:5000

Die Datenbank mit Testdaten liegt bereits im Repository, `init-db` muss nicht ausgeführt werden.
Falls keine Datenbankdatei vorhanden ist, kann sie mit `flask --app app init-db` neu erstellt werden. Die mitgelieferten Testdaten sind dann allerdings nicht enthalten.

## Test-Logins

| Rolle | E-Mail | Passwort |
| :-- | :-- | :-- |
| Haustierbesitzer | besitzer@gmail.com | besitzer123 |
| Haustierbetreuer | betreuer@gmail.com | betreuer123 |

Für die Besitzer- und die Betreuerfunktionen jeweils das passende Konto verwenden.

## Funktionen

- Registrierung, Login, Logout und Rollenwechsel zwischen Besitzer und Betreuer
- Betreuerprofil anlegen und bearbeiten
- Haustierprofile anlegen, anzeigen, bearbeiten, löschen
- Betreuungsanfragen erstellen, anzeigen, bearbeiten, löschen (solange kein Betreuer gewählt ist)
- Betreuer: offene Anfragen finden (`/dashboard`), nach Ort und Tierart filtern und sich bewerben
- Besitzer: Bewerbungen ansehen und einen Betreuer auswählen; nach erfolgreicher Vermittlung werden die Kontaktdaten freigegeben

## REST-API

`GET /api/requests` liefert die offenen Betreuungsanfragen als JSON-Datei.
Voraussetzung: angemeldet mit aktiver Betreuerrolle.

Zum direkten Testen im Browser aufrufen: http://127.0.0.1:5000/api/requests

## Dokumentation

Siehe Ordner `docs/` (Value Proposition, Product Discovery, ER-Diagramm, Contributor-Seiten).