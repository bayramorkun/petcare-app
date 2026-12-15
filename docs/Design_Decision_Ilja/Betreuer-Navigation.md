# Betreuer navigieren nur über das Dashboard

## Meta

Status
: Work in progress - **Decided** - Obsolete

Updated
: 14-Dec-2026

## Problem statement

In der ersten Version hatte die Betreuerrolle eigene Sidebar-Einträge („Offene Anfragen“, „Meine Bewerbungen“). Das Dashboard zeigte aber schon die offenen Anfragen und die eigenen Bewerbungen. Wie sollen Betreuer durch die App navigieren?

## Decision

Die zusätzlichen Sidebar-Einträge für Betreuer wurden entfernt. Das Dashboard ist der zentrale Einstieg: Es zeigt offene Anfragen mit Filter und eine Kurzliste der eigenen Bewerbungen. Über die Kennzahl „Meine Interessen“ und den Link „Alle anzeigen“ kommt man zu „Meine Bewerbungen“. In der Sidebar bleiben für Betreuer nur Dashboard und Profil.

*Decision was taken by:* Ilja Makarchuk

Proof: [4d96799](https://github.com/bayramorkun/petcare-app/commit/4d96799a79f294171f6ee8aa8ca8344f6e83f8eb) (erste Sidebar, „noch nicht ideal“), [336a4f7](https://github.com/bayramorkun/petcare-app/commit/336a4f7bbc0c748df542f2b94fba815358fdcc01) („sidebar entfernt für Betreuer (überflüssig)“)

## Regarded options

| Criterion | Nur Dashboard | Eigene Sidebar-Einträge |
| --- | --- | --- |
| **Doppelte Inhalte** | ✔️ keine | ❌ gleiche Listen an zwei Orten |
| **Übersicht** | ✔️ alles Wichtige auf einer Seite | ❔ verteilt |
| **Wege zu „Meine Bewerbungen“** | ❔ ein Klick vom Dashboard | ✔️ direkt aus der Sidebar |
| **Wartung** | ✔️ weniger Routen/Templates | ❌ mehr Seiten synchron halten |

---