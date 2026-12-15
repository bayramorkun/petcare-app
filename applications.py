# applications.py – Ilja: Bewerbungen und Vermittlung
from datetime import date
import sqlite3


from flask import Blueprint, g, request, render_template, flash, redirect, url_for, jsonify

from db import get_db_con
from auth import login_required
from sitter import sitter_required

# Blueprint für Bewerbungen und Betreuer-Dashboard
bp = Blueprint("applications", __name__)


# eigene Exception, damit man in den Routen fachliche Fehler (z.B. falscher User)
# von "echten" Fehlern unterscheiden kann
class ApplicationError(Exception):
    """Fachlicher Fehler (Regelverstoß, fehlende Berechtigung)."""


# Hilfsfunktion: holt eine Anfrage + owner_id vom Tier dazu,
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


def list_open_requests(db_con, sitter_id=None, city="", species=""):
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
          AND (? = '' OR cr.city LIKE ?)
          AND (? = '' OR p.species LIKE ?)
        ORDER BY cr.start_date
    """, (sitter_id, sitter_id, city, f"%{city}%", species, f"%{species}%")).fetchall()


def apply_for_request(db_con, request_id, sitter_id, message=None):
    # erst alle Regeln prüfen, dann erst einfügen
    req = _get_request(db_con, request_id)
    if req["owner_id"] == sitter_id:
        raise ApplicationError("Keine Bewerbung auf eigene Anfragen.")
    if req["selected_sitter_id"] is not None:
        raise ApplicationError("Anfrage ist bereits vergeben.")


    # Prüfen, ob die Anfrage noch aktuell ist
    if req["start_date"] < date.today().isoformat():
        raise ApplicationError("Diese Anfrage ist nicht mehr aktuell.")

    # nur wer als Betreuer registriert ist darf sich bewerben
    user = db_con.execute(
        "SELECT is_sitter FROM users WHERE id = ?", (sitter_id,)
    ).fetchone()
    if user is None or user["is_sitter"] != 1:
        raise ApplicationError("Nur Betreuer können sich bewerben.")
    
    # Prüfen, ob ein Betreuerprofil vorhanden ist
    profile = db_con.execute(
        "SELECT user_id FROM sitter_profiles WHERE user_id = ?", (sitter_id,)
    ).fetchone()
    if profile is None:
        raise ApplicationError("Bitte erst ein Betreuerprofil erstellen.")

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
# Profil kommt per LEFT JOIN dazu (falls ein Betreuer noch keins angelegt hat).
# E-Mail/Telefon vom Betreuer nur bei akzeptierter Bewerbung, sonst NULL
def list_applicants(db_con, request_id, owner_id):
    req = _get_request(db_con, request_id)
    if req["owner_id"] != owner_id:
        raise ApplicationError("Nur der Besitzer darf Bewerber sehen.")

    return db_con.execute("""
        SELECT a.id, a.sitter_id, a.message, a.status, a.created_at, a.decided_at,
               u.name AS sitter_name,
               sp.city AS sitter_city, sp.bio AS sitter_bio,
               sp.experience AS sitter_experience,
               sp.accepts_dogs, sp.accepts_cats,
               CASE WHEN a.status = 'accepted' THEN u.email END AS sitter_email,
               CASE WHEN a.status = 'accepted' THEN u.phone END AS sitter_phone
        FROM applications a
        JOIN users u ON u.id = a.sitter_id
        LEFT JOIN sitter_profiles sp ON sp.user_id = a.sitter_id
        WHERE a.request_id = ?
        ORDER BY a.created_at
    """, (request_id,)).fetchall()


def reject_application(db_con, application_id, owner_id):
    """Besitzer lehnt eine einzelne offene Bewerbung ab."""
    row = db_con.execute("""
        SELECT a.status, p.owner_id
        FROM applications a
        JOIN care_requests cr ON cr.id = a.request_id
        JOIN pets p ON p.id = cr.pet_id
        WHERE a.id = ?
    """, (application_id,)).fetchone()

    if row is None:
        raise ApplicationError("Bewerbung existiert nicht.")
    if row["owner_id"] != owner_id:
        raise ApplicationError("Nur der Besitzer darf ablehnen.")
    if row["status"] != "pending":
        raise ApplicationError("Bewerbung ist nicht mehr offen.")

    with db_con:
        # "AND status = 'pending'" falls zwischendurch schon entschieden wurde
        cur = db_con.execute("""
            UPDATE applications
            SET status = 'rejected', decided_at = CURRENT_TIMESTAMP
            WHERE id = ? AND status = 'pending'
        """, (application_id,))
        if cur.rowcount != 1:
            raise ApplicationError("Bewerbung ist nicht mehr offen.")


# zu welcher Anfrage gehört eine Bewerbung? (für den Redirect nach Akzeptieren/Ablehnen)
def _request_id_of(db_con, application_id):
    row = db_con.execute(
        "SELECT request_id FROM applications WHERE id = ?", (application_id,)
    ).fetchone()
    return row["request_id"] if row else None


# alle Infos für die Detailseite: Anfrage + Tier + Name vom Besitzer
def get_request_details(db_con, request_id):
    row = db_con.execute("""
        SELECT cr.id, cr.start_date, cr.end_date, cr.city, cr.description,
               cr.selected_sitter_id, cr.created_at,
               p.name AS pet_name, p.species, p.breed, p.age_years, p.special_notes,
               u.id AS owner_id, u.name AS owner_name
        FROM care_requests cr
        JOIN pets p ON p.id = cr.pet_id
        JOIN users u ON u.id = p.owner_id
        WHERE cr.id = ?
    """, (request_id,)).fetchone()
    if row is None:
        raise ApplicationError("Anfrage existiert nicht.")
    return row


# hat sich der Betreuer schon auf diese Anfrage beworben? (sonst None)
def get_my_application(db_con, request_id, sitter_id):
    return db_con.execute("""
        SELECT id, status, message
        FROM applications
        WHERE request_id = ? AND sitter_id = ?
    """, (request_id, sitter_id)).fetchone()


# Betreuer-Dashboard
@bp.route("/dashboard")
@sitter_required
def dashboard():
    db_con = get_db_con()

    # Filter aus der URL (?city=...&species=...)
    filter_city = request.args.get("city", "").strip()
    filter_species = request.args.get("species", "")

    open_requests = list_open_requests(db_con, g.user["id"], filter_city, filter_species)
    my_applications = list_my_applications(db_con, g.user["id"])

    return render_template(
        "sitter/sitter_dashboard.html",
        open_requests=open_requests,
        my_applications=my_applications,
        filter_city=filter_city,
        filter_species=filter_species,
        active_page=request.args.get("view", "dashboard")
    )


# Detailseite einer Anfrage, GET = anzeigen, POST = Interesse senden
@bp.route("/requests/<int:request_id>", methods=["GET", "POST"])
@login_required
def request_details(request_id):
    db_con = get_db_con()

    try:
        care_request = get_request_details(db_con, request_id)
    except ApplicationError as error:
        flash(str(error), "error")
        return redirect(url_for("home"))

    # Formular abgeschickt -> Bewerbung speichern
    if request.method == "POST":
        if g.user["active_role"] != "sitter":
            flash("Nur in der Betreuerrolle möglich.", "error")
        else:
            try:
                apply_for_request(db_con, request_id, g.user["id"], request.form.get("message"))
                flash("Dein Interesse wurde gesendet.", "success")
            except ApplicationError as error:
                flash(str(error), "error")
        # nach POST immer weiterleiten, damit F5 nicht doppelt sendet
        return redirect(url_for("applications.request_details", request_id=request_id), code=303)

    # Kontaktdaten vom Besitzer nur bei bestätigter Bewerbung
    my_application = get_my_application(db_con, request_id, g.user["id"])
    contact = None
    if my_application and my_application["status"] == "accepted":
        contact = get_contact_details(db_con, my_application["id"], g.user["id"])

    return render_template(
        "sitter/applications_details.html",
        care_request=care_request,
        owner={"id": care_request["owner_id"], "name": care_request["owner_name"]},
        my_application=my_application,
        contact=contact,
        back_url=url_for("applications.dashboard"),
        active_page="anfragen"
    )

# Zugriff nur für Benutzer mit aktiver Besitzerrolle
# (gleiches Prinzip wie sitter_required, kann später nach auth.py wandern)
def _is_owner():
    return g.user["is_owner"] == 1 and g.user["active_role"] == "owner"


# Bewerbungen verwalten (Entwurf: docs/assets/images/06-Bewerbungen-verwalten.png)
# nur der Besitzer der Anfrage sieht hier die Bewerber
@bp.route("/requests/<int:request_id>/applications")
@login_required
def manage_applications(request_id):
    if not _is_owner():
        flash("Nur in der Besitzerrolle möglich.", "error")
        return redirect(url_for("home"))

    db_con = get_db_con()
    try:
        care_request = get_request_details(db_con, request_id)
        applicants = list_applicants(db_con, request_id, g.user["id"])
    except ApplicationError as error:
        flash(str(error), "error")
        return redirect(url_for("home"))

    # Tab aus der URL (?tab=accepted), unbekannte Werte -> alle
    tab = request.args.get("tab", "all")
    if tab not in ("all", "pending", "accepted", "rejected"):
        tab = "all"

    return render_template(
        "owner/manage_applications.html",
        care_request=care_request,
        applicants=applicants,
        tab=tab,
        active_page="anfragen"
    )


# Betreuer akzeptieren -> Buchung, alle anderen werden automatisch abgelehnt
@bp.route("/applications/<int:application_id>/accept", methods=["POST"])
@login_required
def accept(application_id):
    db_con = get_db_con()
    request_id = _request_id_of(db_con, application_id)

    if not _is_owner():
        flash("Nur in der Besitzerrolle möglich.", "error")

    elif request.form.get("confirm") != "yes":
        flash("Bitte die Bestätigung anhaken.", "error")
    else:
        try:
            accept_application(db_con, application_id, g.user["id"])
            flash("Betreuer bestätigt. Die Kontaktdaten sind jetzt sichtbar.", "success")
        except ApplicationError as error:
            flash(str(error), "error")

    if request_id is None:
        return redirect(url_for("home"), code=303)
    return redirect(url_for("applications.manage_applications", request_id=request_id), code=303)


# einzelne Bewerbung ablehnen
@bp.route("/applications/<int:application_id>/reject", methods=["POST"])
@login_required
def reject(application_id):
    db_con = get_db_con()
    request_id = _request_id_of(db_con, application_id)

    if not _is_owner():
        flash("Nur in der Besitzerrolle möglich.", "error")
    else:
        try:
            reject_application(db_con, application_id, g.user["id"])
            flash("Bewerbung abgelehnt.", "success")
        except ApplicationError as error:
            flash(str(error), "error")

    if request_id is None:
        return redirect(url_for("home"), code=303)
    return redirect(url_for("applications.manage_applications", request_id=request_id), code=303)


# Alle eigenen Bewerbungen des Betreuers (offen, bestätigt, abgelehnt, zurückgezogen)
@bp.route("/my-applications")
@sitter_required
def my_applications():
    db_con = get_db_con()
    applications = list_my_applications(db_con, g.user["id"])

    # Kontaktdaten vom Besitzer nur für bestätigte Bewerbungen (application_id -> contact)
    contacts = {}
    for bewerbung in applications:
        if bewerbung["status"] == "accepted":
            contacts[bewerbung["id"]] = get_contact_details(db_con, bewerbung["id"], g.user["id"])

    return render_template(
        "sitter/my_application.html",
        applications=applications,
        contacts=contacts,
        active_page="dashboard"
    )

# REST-API: Offene Betreuungsanfragen als JSON-Datei (Teamleistung, Pflichtanforderung Nr. 7)
@bp.route("/api/requests", methods=["GET"])
@sitter_required
def export_requests():
    db_con = get_db_con()

    # Bestehende Abfrage wiederverwenden: nur offene, zukünftige,
    # nicht-eigene Anfragen, ohne Kontaktdaten
    open_requests = list_open_requests(db_con, g.user["id"])

    data = [
        {
            "id": row["id"],
            "species": row["species"],
            "city": row["city"],
            "start_date": row["start_date"],
            "end_date": row["end_date"],
        }
        for row in open_requests
    ]

    # Als Datei care_requests.json zum Download anbieten
    response = jsonify(data)
    response.headers["Content-Disposition"] = 'attachment; filename="care_requests.json"'
    return response, 200