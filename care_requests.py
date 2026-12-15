from datetime import date
import sqlite3

from flask import Blueprint, g, request, current_app, render_template, flash, redirect, url_for

from db import get_db_con
from pets import owner_required


# Blueprint für Betreuungsanfragen
bp = Blueprint("care_requests", __name__, url_prefix="/care-requests")


# Anfragedaten auslesen und überprüfen
def validate_request_data(db_con, owner_id):

    pet_id = request.form.get("pet_id", "").strip()
    start_date = request.form.get("start_date", "").strip()
    end_date = request.form.get("end_date", "").strip()
    city = request.form.get("city", "").strip()
    description = request.form.get("description", "").strip()

    # Haustier überprüfen
    try:
        pet_id = int(pet_id)
    except ValueError:
        return None, "Bitte ein Haustier auswählen."

    # Nur eigene Haustiere sind erlaubt
    pet = db_con.execute(
        """
        SELECT id
        FROM pets
        WHERE id = ? AND owner_id = ?
        """,
        (pet_id, owner_id)
    ).fetchone()

    if pet is None:
        return None, "Bitte eines deiner Haustiere auswählen." 

        # Zeitraum überprüfen
    try:
        start = date.fromisoformat(start_date)
        end = date.fromisoformat(end_date)
    except ValueError:
        return None, "Bitte einen gültigen Zeitraum angeben."

    if start < date.today():
        return None, "Der Beginn darf nicht in der Vergangenheit liegen."

    if end < start:
        return None, "Das Ende darf nicht vor dem Beginn liegen."

        # Ort überprüfen
    if not city:
        return None, "Bitte einen Ort angeben."

    if len(city) > 50:
        return None, "Der Ort darf maximal 50 Zeichen enthalten."

    # Beschreibung überprüfen
    if len(description) > 1000:
        return None, "Die Beschreibung darf maximal 1000 Zeichen enthalten."

    # Validierte Anfragedaten zusammenfassen
    request_data = {
        "pet_id": pet_id,
        "start_date": start.isoformat(),
        "end_date": end.isoformat(),
        "city": city,
        "description": description or None
    }

    return request_data, None


# Eigene Betreuungsanfrage anhand der ID laden
def get_own_request(db_con, request_id, owner_id):

    return db_con.execute(
        """
        SELECT
            care_requests.id,
            care_requests.pet_id,
            care_requests.start_date,
            care_requests.end_date,
            care_requests.city,
            care_requests.description,
            care_requests.selected_sitter_id,
            care_requests.created_at,
            pets.name AS pet_name,
            pets.species
        FROM care_requests
        JOIN pets
            ON care_requests.pet_id = pets.id
        WHERE care_requests.id = ? AND pets.owner_id = ?
        """,
        (request_id, owner_id)
    ).fetchone()


# Eigene Haustiere für die Auswahl im Formular laden
def get_own_pets(db_con, owner_id):

    return db_con.execute(
        """
        SELECT id, name
        FROM pets
        WHERE owner_id = ?
        ORDER BY name
        """,
        (owner_id,)
    ).fetchall()


# Neue Betreuungsanfrage erstellen
@bp.route("", methods=["POST"])
@owner_required
def create_request():

    # Besitzer ist immer der angemeldete Benutzer
    owner_id = g.user["id"]

    db_con = get_db_con()

    try:

        # Anfragedaten überprüfen
        request_data, error = validate_request_data(db_con, owner_id)

        if error:
            flash(error, "error")

            return render_template(
                "care_requests/form.html",
                pets=get_own_pets(db_con, owner_id)
            ), 400

                # Betreuungsanfrage speichern
        db_con.execute(
            """
            INSERT INTO care_requests (
                pet_id,
                start_date,
                end_date,
                city,
                description
            )
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                request_data["pet_id"],
                request_data["start_date"],
                request_data["end_date"],
                request_data["city"],
                request_data["description"]
            )
        )

        db_con.commit()

    except sqlite3.Error:

        # Änderungen bei einem Datenbankfehler rückgängig machen
        db_con.rollback()

        current_app.logger.exception(
            "Fehler beim Erstellen der Betreuungsanfrage."
        )

        flash("Die Betreuungsanfrage konnte nicht gespeichert werden.", "error")

        return redirect(url_for("care_requests.list_requests"), code=303)

    flash("Deine Betreuungsanfrage wurde erfolgreich erstellt.", "success")

    return redirect(url_for("care_requests.list_requests"), code=303)


# Eigene Betreuungsanfragen anzeigen
@bp.route("", methods=["GET"])
@owner_required
def list_requests():

    owner_id = g.user["id"]

    try:

        db_con = get_db_con()

        # Formular zum Erstellen anzeigen
        if request.args.get("form") == "1":
            return render_template(
                "care_requests/form.html",
                pets=get_own_pets(db_con, owner_id)
            )

                # Alle eigenen Betreuungsanfragen abrufen
        my_requests = db_con.execute(
            """
            SELECT
                care_requests.id,
                care_requests.start_date,
                care_requests.end_date,
                care_requests.city,
                care_requests.selected_sitter_id,
                pets.name AS pet_name,
                pets.species
            FROM care_requests
            JOIN pets
                ON care_requests.pet_id = pets.id
            WHERE pets.owner_id = ?
            ORDER BY care_requests.start_date
            """,
            (owner_id,)
        ).fetchall()

    except sqlite3.Error:

        current_app.logger.exception(
            "Fehler beim Abrufen der Betreuungsanfragen."
        )

        flash("Deine Betreuungsanfragen konnten nicht geladen werden.", "error")
        my_requests = []

    return render_template(
        "care_requests/list.html",
        requests=my_requests
    )


# Details einer eigenen Betreuungsanfrage anzeigen
@bp.route("/<int:request_id>", methods=["GET"])
@owner_required
def request_detail(request_id):

    try:

        db_con = get_db_con()

        # Nur eigene Anfrage laden
        care_request = get_own_request(db_con, request_id, g.user["id"])

    except sqlite3.Error:

        current_app.logger.exception(
            "Fehler beim Abrufen der Betreuungsanfrage."
        )

        flash("Die Betreuungsanfrage konnte nicht geladen werden.", "error")

        return redirect(url_for("care_requests.list_requests"), code=303)

    # Anfrage existiert nicht oder gehört einem anderen Benutzer
    if care_request is None:
        flash("Diese Betreuungsanfrage wurde nicht gefunden.", "error")

        return redirect(url_for("care_requests.list_requests"), code=303)

    return render_template(
        "care_requests/detail.html",
        care_request=dict(care_request)
    )


# Formular zum Bearbeiten einer Betreuungsanfrage anzeigen
@bp.route("/<int:request_id>/edit", methods=["GET"])
@owner_required
def edit_request_form(request_id):

    owner_id = g.user["id"]

    try:

        db_con = get_db_con()

        # Nur eigene Anfrage laden
        care_request = get_own_request(db_con, request_id, owner_id)

        # Eigene Haustiere für die Auswahl laden
        pets = get_own_pets(db_con, owner_id)

    except sqlite3.Error:

        current_app.logger.exception(
            "Fehler beim Abrufen der Betreuungsanfrage."
        )

        flash("Die Betreuungsanfrage konnte nicht geladen werden.", "error")

        return redirect(url_for("care_requests.list_requests"), code=303)

    # Anfrage existiert nicht oder gehört einem anderen Benutzer
    if care_request is None:
        flash("Diese Betreuungsanfrage wurde nicht gefunden.", "error")

        return redirect(url_for("care_requests.list_requests"), code=303)

    # Anfrage mit gewähltem Betreuer ist verbindlich
    if care_request["selected_sitter_id"] is not None:
        flash("Diese Anfrage kann nicht mehr bearbeitet werden, da bereits ein Betreuer gewählt wurde.", "error")

        return redirect(url_for("care_requests.request_detail", request_id=request_id), code=303)

    return render_template(
        "care_requests/form.html",
        care_request=dict(care_request),
        pets=pets,
        editing=True
    )


# Änderungen an einer Betreuungsanfrage speichern
@bp.route("/<int:request_id>/edit", methods=["POST"])
@owner_required
def edit_request(request_id):

    owner_id = g.user["id"]

    db_con = get_db_con()

    try:

        # Anfragedaten überprüfen
        request_data, error = validate_request_data(db_con, owner_id)

        if error:
            flash(error, "error")

            return render_template(
                "care_requests/form.html",
                care_request={"id": request_id},
                pets=get_own_pets(db_con, owner_id),
                editing=True
            ), 400

        # Nur eigene, noch offene Anfrage aktualisieren
        cursor = db_con.execute(
            """
            UPDATE care_requests
            SET
                pet_id = ?,
                start_date = ?,
                end_date = ?,
                city = ?,
                description = ?
            WHERE id = ?
              AND selected_sitter_id IS NULL
              AND pet_id IN (
                  SELECT id
                  FROM pets
                  WHERE owner_id = ?
              )
            """,
            (
                request_data["pet_id"],
                request_data["start_date"],
                request_data["end_date"],
                request_data["city"],
                request_data["description"],
                request_id,
                owner_id
            )
        )

        # Überprüfen, ob eine passende Anfrage geändert wurde
        if cursor.rowcount == 0:
            db_con.rollback()

            flash("Diese Anfrage wurde nicht gefunden oder kann nicht mehr bearbeitet werden.", "error")

            return redirect(url_for("care_requests.list_requests"), code=303)

        db_con.commit()

    except sqlite3.Error:

        # Änderungen bei einem Datenbankfehler rückgängig machen
        db_con.rollback()

        current_app.logger.exception(
            "Fehler beim Bearbeiten der Betreuungsanfrage."
        )

        flash("Die Betreuungsanfrage konnte nicht aktualisiert werden.", "error")

        return redirect(url_for("care_requests.list_requests"), code=303)

    flash("Deine Betreuungsanfrage wurde erfolgreich bearbeitet.", "success")

    return redirect(url_for("care_requests.request_detail", request_id=request_id), code=303)


# Betreuungsanfrage löschen
@bp.route("/<int:request_id>/delete", methods=["POST"])
@owner_required
def delete_request(request_id):

    db_con = get_db_con()

    try:

        # Nur eigene, noch offene Anfrage löschen
        cursor = db_con.execute(
            """
            DELETE FROM care_requests
            WHERE id = ?
              AND selected_sitter_id IS NULL
              AND pet_id IN (
                  SELECT id
                  FROM pets
                  WHERE owner_id = ?
              )
            """,
            (request_id, g.user["id"])
        )

        # Überprüfen, ob eine passende Anfrage gelöscht wurde
        if cursor.rowcount == 0:
            db_con.rollback()

            flash("Diese Anfrage wurde nicht gefunden oder kann nicht mehr gelöscht werden.", "error")

            return redirect(url_for("care_requests.list_requests"), code=303)

        db_con.commit()

    except sqlite3.Error:

        # Änderungen bei einem Datenbankfehler rückgängig machen
        db_con.rollback()

        current_app.logger.exception(
            "Fehler beim Löschen der Betreuungsanfrage."
        )

        flash("Die Betreuungsanfrage konnte nicht gelöscht werden.", "error")

        return redirect(url_for("care_requests.list_requests"), code=303)

    flash("Deine Betreuungsanfrage wurde gelöscht.", "success")

    return redirect(url_for("care_requests.list_requests"), code=303)