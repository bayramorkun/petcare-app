# Kontaktdaten erst nach bestätigter Vermittlung

## Meta

Status
: Work in progress - **Decided** - Obsolete

Updated
: 24-Nov-2026

## Problem statement

Betreuer und Besitzer müssen sich am Ende absprechen können. Wenn E-Mail und Telefon aber schon in offenen Anfragen oder Bewerbungen sichtbar sind, kann jeder angemeldete Nutzer sie einsammeln. Wann werden Kontaktdaten angezeigt?

## Decision

Kontaktdaten werden erst angezeigt, wenn die Bewerbung den Status `accepted` hat, und nur den beiden beteiligten Personen. `get_contact_details()` prüft Status und Berechtigung, `list_applicants()` gibt E-Mail und Telefon des Betreuers per `CASE WHEN a.status = 'accepted'` nur bei angenommener Bewerbung zurück. Offene Anfragen (Dashboard und `/api/requests`) enthalten nie Kontaktdaten.

*Decision was taken by:* Ilja Makarchuk

Proof: [0cbed52](https://github.com/bayramorkun/petcare-app/commit/0cbed524d2052cbaa9068aea0524c66bbb5e3b08) („KEINE Kontaktdaten!“), [c1d04b9](https://github.com/bayramorkun/petcare-app/commit/c1d04b92597723d75f0ede514fd4f67c73c8449c), [336a4f7](https://github.com/bayramorkun/petcare-app/commit/336a4f7bbc0c748df542f2b94fba815358fdcc01)

## Regarded options

| Criterion | Freigabe nach Bestätigung | Kontaktdaten immer sichtbar |
| --- | --- | --- |
| **Datenschutz** | ✔️ nur Beteiligte sehen Daten | ❌ für alle Nutzer sichtbar |
| **Absprache möglich** | ✔️ nach Vermittlung | ✔️ sofort |
| **Umgehung der Plattform** | ✔️ erschwert | ❌ leicht möglich |
| **Aufwand** | ❔ zusätzliche Prüfungen | ✔️ keiner |

---