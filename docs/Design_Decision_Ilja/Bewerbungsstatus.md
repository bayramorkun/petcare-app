# Bewerbungsstatus als eigenes Feld mit Entscheidungszeitpunkt

## Meta

Status
: Work in progress - **Decided** - Obsolete

Updated
: 26-Nov-2026

## Problem statement

Eine Bewerbung kann offen, angenommen, abgelehnt oder zurückgezogen sein. Besitzer und Betreuer müssen den aktuellen Stand sehen können, und pro Anfrage darf höchstens ein Betreuer angenommen werden. Wie speichern wir das?

## Decision

Wir speichern den Status direkt in der Tabelle `applications` als Spalte `status` mit den festen Werten `pending`, `accepted`, `rejected` und `withdrawn` (CHECK-Constraint). Dazu kommt `decided_at`. Ein zweiter CHECK erzwingt: offene Bewerbungen haben keinen Entscheidungszeitpunkt, entschiedene haben einen. Ein partieller Unique-Index (`WHERE status = 'accepted'`) stellt sicher, dass es pro Anfrage höchstens eine angenommene Bewerbung gibt. Beim Akzeptieren werden alle übrigen offenen Bewerbungen in derselben Transaktion auf `rejected` gesetzt.

*Decision was taken by:* Ilja Makarchuk

Proof: [a1a1d97](https://github.com/bayramorkun/petcare-app/commit/a1a1d97645bcd55d42ba1f5aa19674c2b8f7b507), [0cbed52](https://github.com/bayramorkun/petcare-app/commit/0cbed524d2052cbaa9068aea0524c66bbb5e3b08)

## Regarded options

| Criterion | Status-Spalte in `applications` | Status nur aus `care_requests.selected_sitter_id` ableiten |
| --- | --- | --- |
| **Status pro Bewerbung sichtbar** | ✔️ direkt abfragbar | ❌ „abgelehnt“ und „offen“ nicht unterscheidbar |
| **Konsistenz durch DB** | ✔️ CHECK + partieller Index | ❔ nur über Anwendungslogik |
| **Nachvollziehbarkeit** | ✔️ `decided_at` speichert den Zeitpunkt | ❌ kein Zeitpunkt |
| **Aufwand** | ❔ zusätzliche Spalten und Constraints | ✔️ keine Schemaänderung |

---