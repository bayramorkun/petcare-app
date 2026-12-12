
from flask import Flask, render_template, request
import applications as appl

# applications.py – Ilja: Bewerbungen und Vermittlung
import sqlite3


# eigene Exception, damit man in den Routen fachliche Fehler (z.B. falscher User)
# von "echten" Fehlern unterscheiden kann
class ApplicationError(Exception):
    """Fachlicher Fehler (Regelverstoß, fehlende Berechtigung)."""


# Hilfsfunktion: holt eine Anfrage + owner_id vom Tier dazu,
# brauchen wir in mehreren Funktionen unten , 
# falls Arian die Funktion selber noch macht kann die gelöscht werden
def _get_request(db_con, request_id):
    row = db_con.execute("""
        SELECT cr.*, p.owner_id
        FROM care_requests cr
        JOIN pets p ON p.id = cr.pet_id
        WHERE cr.id = ?
    """, (request_id,)).fetchone()
    if row is None:
        raise ApplicationError("Anfrage existiert nicht.")
    return row


def list_open_requests(db_con, sitter_id=None):
    # offen = noch kein Betreuer gewählt, Start nicht in der Vergangenheit,
    # eigene Anfragen ausblenden. KEINE Kontaktdaten!
    # sitter_id ist optional -> wenn None, werden einfach alle offenen angezeigt
    # (deswegen das "? IS NULL OR ..." im WHERE)
    return db_con.execute("""
        SELECT cr.id, cr.start_date, cr.end_date, cr.city, cr.description,
               p.name AS pet_name, p.species, p.breed
        FROM care_requests cr
        JOIN pets p ON p.id = cr.pet_id
        WHERE cr.selected_sitter_id IS NULL
          AND cr.start_date >= date('now')
          AND (? IS NULL OR p.owner_id <> ?)
        ORDER BY cr.start_date
    """, (sitter_id, sitter_id)).fetchall()


def apply_for_request(db_con, request_id, sitter_id, message=None):
    # erst alle Regeln prüfen, dann erst einfügen
    req = _get_request(db_con, request_id)
    if req["owner_id"] == sitter_id:
        raise ApplicationError("Keine Bewerbung auf eigene Anfragen.")
    if req["selected_sitter_id"] is not None:
        raise ApplicationError("Anfrage ist bereits vergeben.")

    # nur wer als Betreuer registriert ist darf sich bewerben
    user = db_con.execute(
        "SELECT is_sitter FROM users WHERE id = ?", (sitter_id,)
    ).fetchone()
    if user is None or user["is_sitter"] != 1:
        raise ApplicationError("Nur Betreuer können sich bewerben.")

    # leere Nachricht oder nur Leerzeichen -> None speichern statt ""
    message = (message or "").strip() or None
    if message and len(message) > 500:
        raise ApplicationError("Nachricht zu lang (max. 500 Zeichen).")

    try:
        with db_con:  # with = automatisch commit bzw. rollback bei Fehler
            cur = db_con.execute(
                "INSERT INTO applications (request_id, sitter_id, message) "
                "VALUES (?, ?, ?)",
                (request_id, sitter_id, message),
            )
    except sqlite3.IntegrityError:
        # UNIQUE(request_id, sitter_id) greift
        raise ApplicationError("Du hast dich bereits beworben.")
    # id der neuen Bewerbung zurückgeben
    return cur.lastrowid


def accept_application(db_con, application_id, owner_id):
    """Die eigentliche Buchung: alles in EINER Transaktion."""
    # Bewerbung zusammen mit Anfrage und Besitzer laden
    row = db_con.execute("""
        SELECT a.request_id, a.sitter_id, a.status,
               cr.selected_sitter_id, p.owner_id
        FROM applications a
        JOIN care_requests cr ON cr.id = a.request_id
        JOIN pets p ON p.id = cr.pet_id
        WHERE a.id = ?
    """, (application_id,)).fetchone()

    if row is None:
        raise ApplicationError("Bewerbung existiert nicht.")
    if row["owner_id"] != owner_id:
        raise ApplicationError("Nur der Besitzer darf bestätigen.")
    if row["status"] != "pending":
        raise ApplicationError("Bewerbung ist nicht mehr offen.")

    with db_con:
        # Betreuer bei der Anfrage eintragen. Das "selected_sitter_id IS NULL"
        # ist wichtig, falls zwei Leute gleichzeitig bestätigen -> nur einer gewinnt
        cur = db_con.execute("""
            UPDATE care_requests SET selected_sitter_id = ?
            WHERE id = ? AND selected_sitter_id IS NULL
        """, (row["sitter_id"], row["request_id"]))
        if cur.rowcount != 1:
            # Exception im with-Block -> rollback, es wird also nix halb gespeichert
            raise ApplicationError("Anfrage ist bereits vergeben.")

        # die gewählte Bewerbung auf accepted setzen
        db_con.execute("""
            UPDATE applications
            SET status = 'accepted', decided_at = CURRENT_TIMESTAMP
            WHERE id = ?
        """, (application_id,))

        # alle anderen offenen Bewerbungen für die Anfrage ablehnen
        db_con.execute("""
            UPDATE applications
            SET status = 'rejected', decided_at = CURRENT_TIMESTAMP
            WHERE request_id = ? AND id <> ? AND status = 'pending'
        """, (row["request_id"], application_id))


# Übersicht für den Betreuer: wo hab ich mich beworben + Status
# neueste zuerst
def list_my_applications(db_con, sitter_id):
    return db_con.execute("""
        SELECT a.id, a.request_id, a.message, a.status,
               cr.start_date, cr.end_date, cr.city,
               p.name AS pet_name, p.species, p.breed
        FROM applications a
        JOIN care_requests cr ON cr.id = a.request_id
        JOIN pets p ON p.id = cr.pet_id
        WHERE a.sitter_id = ?
        ORDER BY a.created_at DESC
    """, (sitter_id,)).fetchall()



# Kontaktdaten vom Besitzer (email/telefon) gibts erst nach der Bestätigung
# und auch nur für die zwei beteiligten Personen
def get_contact_details(db_con, application_id, user_id):
    row = db_con.execute("""
        SELECT a.request_id, a.sitter_id, a.status,
               cr.selected_sitter_id, p.owner_id,
               u.email AS owner_email, u.phone AS owner_phone
        FROM applications a
        JOIN care_requests cr ON cr.id = a.request_id
        JOIN pets p ON p.id = cr.pet_id
        JOIN users u ON u.id = p.owner_id
        WHERE a.id = ?
    """, (application_id,)).fetchone()

    if row is None:
        raise ApplicationError("Bewerbung existiert nicht.")
    # nur Betreuer der Bewerbung oder der Besitzer selbst
    if user_id not in (row["sitter_id"], row["owner_id"]):
        raise ApplicationError("Keine Berechtigung für Kontaktdaten.")
    if row["status"] != "accepted":
        raise ApplicationError("Kontaktdaten nur bei bestätigter Bewerbung.")

    return {
        "email": row["owner_email"],
        "phone": row["owner_phone"],
    }



# für den Besitzer: wer hat sich auf meine Anfrage beworben
# (sortiert nach Eingang, älteste zuerst)
def list_applicants(db_con, request_id, owner_id):
    req = _get_request(db_con, request_id)
    if req["owner_id"] != owner_id:
        raise ApplicationError("Nur der Besitzer darf Bewerber sehen.")

    return db_con.execute("""
        SELECT a.id, a.sitter_id, a.message, a.status,
               u.name AS sitter_name
        FROM applications a
        JOIN users u ON u.id = a.sitter_id
        WHERE a.request_id = ?
        ORDER BY a.created_at
    """, (request_id,)).fetchall()