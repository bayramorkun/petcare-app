# applications.py – Ilja: Bewerbungen und Vermittlung 
import sqlite3


class ApplicationError(Exception):
    """Fachlicher Fehler (Regelverstoß, fehlende Berechtigung)."""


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
    return db_con.execute("""
        SELECT cr.id, cr.start_date, cr.end_date, cr.city, cr.description,
               p.name, p.species, p.breed
        FROM care_requests cr
        JOIN pets p ON p.id = cr.pet_id
        WHERE cr.selected_sitter_id IS NULL
          AND cr.start_date >= date('now')
          AND (? IS NULL OR p.owner_id <> ?)
        ORDER BY cr.start_date
    """, (sitter_id, sitter_id)).fetchall()


def apply_for_request(db_con, request_id, sitter_id, message=None):
    req = _get_request(db_con, request_id)
    if req["owner_id"] == sitter_id:
        raise ApplicationError("Keine Bewerbung auf eigene Anfragen.")
    if req["selected_sitter_id"] is not None:
        raise ApplicationError("Anfrage ist bereits vergeben.")

    user = db_con.execute(
        "SELECT is_sitter FROM users WHERE id = ?", (sitter_id,)
    ).fetchone()
    if user is None or user["is_sitter"] != 1:
        raise ApplicationError("Nur Betreuer können sich bewerben.")

    message = (message or "").strip() or None
    if message and len(message) > 500:
        raise ApplicationError("Nachricht zu lang (max. 500 Zeichen).")

    try:
        with db_con:  # commit bei Erfolg, rollback bei Fehler
            cur = db_con.execute(
                "INSERT INTO applications (request_id, sitter_id, message) "
                "VALUES (?, ?, ?)",
                (request_id, sitter_id, message),
            )
    except sqlite3.IntegrityError:
        # UNIQUE(request_id, sitter_id) greift
        raise ApplicationError("Du hast dich bereits beworben.")
    return cur.lastrowid


def accept_application(db_con, application_id, owner_id):
    """Die eigentliche Buchung: alles in EINER Transaktion."""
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
        cur = db_con.execute("""
            UPDATE care_requests SET selected_sitter_id = ?
            WHERE id = ? AND selected_sitter_id IS NULL
        """, (row["sitter_id"], row["request_id"]))
        if cur.rowcount != 1:  # wurde parallel schon vergeben → Rollback
            raise ApplicationError("Anfrage ist bereits vergeben.")

        db_con.execute("""
            UPDATE applications
            SET status = 'accepted', decided_at = CURRENT_TIMESTAMP
            WHERE id = ?
        """, (application_id,))

        db_con.execute("""
            UPDATE applications
            SET status = 'rejected', decided_at = CURRENT_TIMESTAMP
            WHERE request_id = ? AND id <> ? AND status = 'pending'
        """, (row["request_id"], application_id))