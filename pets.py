from functools import wraps
import sqlite3

from flask import Blueprint, g, request, jsonify, current_app, render_template, flash, redirect, url_for

from db import get_db_con
from auth import login_required


# Blueprint für Haustierprofile
bp = Blueprint("pets", __name__, url_prefix="/pets")


# Zugriff nur für Benutzer mit aktiver Besitzerrolle
def owner_required(view):

    @wraps(view)
    @login_required
    def wrapped_view(**kwargs):

        if g.user["is_owner"] != 1 or g.user["active_role"] != "owner":
            return jsonify({
                "error": "Die aktive Besitzerrolle ist erforderlich."
            }), 403

        return view(**kwargs)

    return wrapped_view


# Haustierdaten auslesen und validieren
def validate_pet_data():

    name = request.form.get("name", "").strip()
    species = request.form.get("species", "").strip()
    breed = request.form.get("breed", "").strip()
    age_years = request.form.get("age_years", "").strip()
    special_notes = request.form.get("special_notes", "").strip()

    # Name überprüfen
    if not name:
        return None, "Bitte einen Namen angeben."


    if len(name) > 50:
        return  None, "Der Name darf maximal 50 Zeichen enthalten."

    #Tierart überprüfen 
    if species not in ("dog" ,"cat"):
       return None, "Bitte Hund oder Katze auswählen."

    #Rasse überprüfen
    if len(breed) > 50:
        return None, "Die Rasse darf maximal 50 Zeichen enthalten."

    # Alter überprüfen
    if age_years:
        try:
            age_years = int(age_years)
        except ValueError:
            return None, "Das Alter muss eine ganze Zahl sein."

        if age_years < 0 or age_years > 40:
            return None, "Bitte ein gültiges Alter angeben."
    else:
        age_years = None

    # Besondere Hinweise überprüfen
    if len(special_notes) > 500:
        return None, "Die Hinweise dürfen maximal 500 Zeichen enthalten."

    # Validierte Haustierdaten zusammenfassen
    pet_data = {
        "name": name,
        "species": species, 
        "breed": breed or None,
        "age_years": age_years,
        "special_notes": special_notes or None
  }

    return pet_data, None 


# Eigenes Haustier anhand der ID laden
def get_own_pet(db_con, pet_id, owner_id):

    return db_con.execute(
        """
        SELECT id, name, species, breed, age_years, special_notes
        FROM pets
        WHERE id = ? AND owner_id = ?
        """,
        (pet_id, owner_id)
    ).fetchone()


# Neues Haustier anlegen
@bp.route("", methods=["POST"])
@owner_required
def create_pet():

    #Haustierdaten Prüfen
    pet_data, error = validate_pet_data()

    if error:
        flash(error, "error")

        return render_template("pets/form.html"), 400

    # Besitzer ist immer der angemeldete Benutzer
    owner_id = g.user["id"]

    # Verbindung zur Datenbank
    db_con = get_db_con()
   
    try:

        # Haustier speichern
        cursor = db_con.execute(
            """
            INSERT INTO pets (
                owner_id,
                name,
                species,
                breed,
                age_years,
                special_notes
            )
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                owner_id,
                pet_data["name"],
                pet_data["species"],
                pet_data["breed"],
                pet_data["age_years"],
                pet_data["special_notes"]
            )
        )

        # Änderungen dauerhaft speichern
        db_con.commit()

    except sqlite3.Error:

        # Änderungen bei einem Datenbankfehler rückgängig machen
        db_con.rollback()

        current_app.logger.exception(
            "Fehler beim Anlegen des Haustiers."
        )

        flash("Das Haustier konnte nicht gespeichert werden.", "error")

        return render_template("pets/form.html"), 500
        
    flash("Dein Haustier wurde erfolgreich angelegt.", "success")

    return redirect(url_for("pets.list_pets"), code=303)


# Eigene Haustiere anzeigen
@bp.route("", methods=["GET"])
@owner_required
def list_pets():

    # Formular zum Anlegen anzeigen
    if request.args.get("form") == "1":
        return render_template("pets/form.html")

  #Besitzer ist der angemeldete Benutzer   
    owner_id = g.user["id"]

    try:

        db_con = get_db_con()

        # Alle eigenen Haustiere abrufen
        pets = db_con.execute(
            """
            SELECT id, name, species, breed, age_years, special_notes
            FROM pets
            WHERE owner_id = ?
            ORDER BY name
            """,
            (owner_id,)
        ).fetchall()

    except sqlite3.Error:

        current_app.logger.exception(
            "Fehler beim Abrufen der Haustiere."
        )

        flash("Deine Haustiere konnten nicht geladen werden.", "error")
        pets = []

    return render_template("pets/list.html", pets=pets)


# Formular zum Bearbeiten eines Haustiers anzeigen
@bp.route("/<int:pet_id>/edit", methods=["GET"])
@owner_required
def edit_pet_form(pet_id):

    try:

        db_con = get_db_con()

        # Nur eigenes Haustier laden
        pet = get_own_pet(db_con, pet_id, g.user["id"])

    except sqlite3.Error:

        current_app.logger.exception(
            "Fehler beim Abrufen des Haustiers."
        )

        flash("Das Haustier konnte nicht geladen werden.", "error")

        return redirect(url_for("pets.list_pets"), code=303)

    # Haustier existiert nicht oder gehört einem anderen Benutzer
    if pet is None:
        flash("Dieses Haustier wurde nicht gefunden.", "error")

        return redirect(url_for("pets.list_pets"), code=303)

    return render_template(
        "pets/form.html",
        pet=dict(pet),
        editing=True
    )


# Änderungen an einem Haustier speichern
@bp.route("/<int:pet_id>/edit", methods=["POST"])
@owner_required
def edit_pet(pet_id):

    # Haustierdaten überprüfen
    pet_data, error = validate_pet_data()

    if error:
        flash(error, "error")

        return render_template(
            "pets/form.html",
            pet={"id": pet_id},
            editing=True
        ), 400

    owner_id = g.user["id"]

    db_con = get_db_con()

    try:

        # Nur eigenes Haustier aktualisieren
        cursor = db_con.execute(
            """
            UPDATE pets
            SET
                name = ?,
                species = ?,
                breed = ?,
                age_years = ?,
                special_notes = ?
            WHERE id = ? AND owner_id = ?
            """,
            (
                pet_data["name"],
                pet_data["species"],
                pet_data["breed"],
                pet_data["age_years"],
                pet_data["special_notes"],
                pet_id,
                owner_id
            )
        )

        # Überprüfen, ob ein eigenes Haustier gefunden wurde
        if cursor.rowcount == 0:
            db_con.rollback()

            flash("Dieses Haustier wurde nicht gefunden.", "error")

            return redirect(url_for("pets.list_pets"), code=303)

        db_con.commit()

    except sqlite3.Error:

        # Änderungen bei einem Datenbankfehler rückgängig machen
        db_con.rollback()

        current_app.logger.exception(
            "Fehler beim Bearbeiten des Haustiers."
        )

        flash("Das Haustier konnte nicht aktualisiert werden.", "error")

        return render_template(
            "pets/form.html",
            pet={"id": pet_id},
            editing=True
        ), 500

    flash("Dein Haustier wurde erfolgreich bearbeitet.", "success")

    return redirect(url_for("pets.list_pets"), code=303)


# Haustier löschen
@bp.route("/<int:pet_id>/delete", methods=["POST"])
@owner_required
def delete_pet(pet_id):

    db_con = get_db_con()

    try:

        # Nur eigenes Haustier löschen
        cursor = db_con.execute(
            """
            DELETE FROM pets
            WHERE id = ? AND owner_id = ?
            """,
            (pet_id, g.user["id"])
        )

        # Überprüfen, ob ein eigenes Haustier gefunden wurde
        if cursor.rowcount == 0:
            db_con.rollback()

            flash("Dieses Haustier wurde nicht gefunden.", "error")

            return redirect(url_for("pets.list_pets"), code=303)

        db_con.commit()

    except sqlite3.IntegrityError:

        # Haustier wird noch in Betreuungsanfragen verwendet
        db_con.rollback()

        flash(
            "Das Haustier kann nicht gelöscht werden, "
            "weil noch Betreuungsanfragen dazu existieren.",
            "error"
        )

        return redirect(url_for("pets.list_pets"), code=303)

    except sqlite3.Error:

        # Änderungen bei einem Datenbankfehler rückgängig machen
        db_con.rollback()

        current_app.logger.exception(
            "Fehler beim Löschen des Haustiers."
        )

        flash("Das Haustier konnte nicht gelöscht werden.", "error")

        return redirect(url_for("pets.list_pets"), code=303)

    flash("Dein Haustier wurde gelöscht.", "success")

    return redirect(url_for("pets.list_pets"), code=303)