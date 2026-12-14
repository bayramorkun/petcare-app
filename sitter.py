
from functools import wraps
import re
import sqlite3

from flask import Blueprint, g, request, jsonify, current_app, render_template, flash, redirect, url_for

from db import get_db_con
from auth import login_required


# Blueprint für Betreuerprofil
bp = Blueprint("sitter", __name__, url_prefix="/sitter")


# Zugriff nur für Benutzer mit aktiver Betreuerrolle
def sitter_required(view):

    @wraps(view)
    @login_required
    def wrapped_view(**kwargs):

        if g.user["is_sitter"] != 1 or g.user["active_role"] != "sitter":
            return jsonify({
                "error": "Die aktive Betreuerrolle ist erforderlich."
            }), 403

        return view(**kwargs)

    return wrapped_view


# Profildaten auslesen und validieren
def validate_profile_data():

    city = request.form.get("city", "").strip()
    bio = request.form.get("bio", "").strip()
    experience = request.form.get("experience", "").strip()
    phone = request.form.get("phone", "").strip()

    accepts_dogs = request.form.get("accepts_dogs", "0")
    accepts_cats = request.form.get("accepts_cats", "0")

    # Wohnort überprüfen
    if not city:
        return None, "Bitte einen Wohnort angeben."

    if len(city) > 50:
        return None, "Der Wohnort darf maximal 50 Zeichen enthalten."

    # Kurzbeschreibung überprüfen
    if not bio:
        return None, "Bitte eine Kurzbeschreibung angeben."

    if len(bio) > 500:
        return None, "Die Kurzbeschreibung darf maximal 500 Zeichen enthalten."

    # Erfahrungen überprüfen
    if len(experience) > 1000:
        return None, "Die Erfahrungen dürfen maximal 1000 Zeichen enthalten."

    # Telefonnummer überprüfen
    if phone:

        if len(phone) > 30:
            return None, "Die Telefonnummer darf maximal 30 Zeichen enthalten."

        if not re.fullmatch(r"\+?[0-9 ()/-]+", phone):
            return None, "Bitte eine gültige Telefonnummer angeben."

        if not any(char.isdigit() for char in phone):
            return None, "Die Telefonnummer muss Ziffern enthalten."

    # Tierarten überprüfen
    if accepts_dogs not in ("0", "1") or accepts_cats not in ("0", "1"):
        return None, "Ungültige Auswahl der Tierarten."

    accepts_dogs = int(accepts_dogs)
    accepts_cats = int(accepts_cats)

    if accepts_dogs == 0 and accepts_cats == 0:
        return None, "Bitte mindestens eine Tierart auswählen."

    # Validierte Profildaten zusammenfassen
    profile_data = {
        "city": city,
        "bio": bio,
        "experience": experience or None,
        "phone": phone or None,
        "accepts_dogs": accepts_dogs,
        "accepts_cats": accepts_cats
    }

    return profile_data, None


# Eigenes Betreuerprofil erstellen
@bp.route("/profile", methods=["POST"])
@sitter_required
def create_profile():

    # Profildaten überprüfen
    profile_data, error = validate_profile_data()

    if error:
        flash(error, "error")

        return render_template(
            "sitter/profile_form.html",
            profile=None,
            editing=False
        ), 400

    # Benutzer-ID aus dem angemeldeten Benutzer übernehmen
    user_id = g.user["id"]

    # Verbindung zur Datenbank herstellen
    db_con = get_db_con()

    try:

        # Betreuerprofil speichern
        cursor = db_con.execute(
            """
            INSERT INTO sitter_profiles (
                user_id,
                city,
                bio,
                experience,
                accepts_dogs,
                accepts_cats
            )
            VALUES (?, ?, ?, ?, ?, ?)
            ON CONFLICT(user_id) DO NOTHING
            """,
            (
                user_id,
                profile_data["city"],
                profile_data["bio"],
                profile_data["experience"],
                profile_data["accepts_dogs"],
                profile_data["accepts_cats"]
            )
        )

        # Überprüfen, ob bereits ein Profil vorhanden ist
        if cursor.rowcount == 0:
            db_con.rollback()

            flash("Es existiert bereits ein Betreuerprofil.", "error")
            return redirect(url_for("sitter.get_profile"), code=303)

        # Optionale Telefonnummer im Benutzerkonto speichern
        if profile_data["phone"] is not None:

            db_con.execute(
                """
                UPDATE users
                SET phone = ?
                WHERE id = ?
                """,
                (profile_data["phone"], user_id)
            )

        # Änderungen dauerhaft speichern
        db_con.commit()

    except sqlite3.Error:

        # Änderungen bei einem Datenbankfehler rückgängig machen
        db_con.rollback()

        current_app.logger.exception(
            "Fehler beim Erstellen des Betreuerprofils."
        )

        flash("Das Betreuerprofil konnte nicht gespeichert werden.", "error")

        return render_template(
            "sitter/profile_form.html",
            profile=None,
            editing=False
        ), 500

    # Erfolgreiche Profilerstellung bestätigen
    flash("Dein Betreuerprofil wurde erfolgreich erstellt.", "success")
    return redirect(url_for("sitter.get_profile"), code=303)


# Eigenes Betreuerprofil abrufen
@bp.route("/profile", methods=["GET"])
@sitter_required
def get_profile():

    # Benutzer-ID des angemeldeten Benutzers übernehmen
    user_id = g.user["id"]

    try:

        db_con = get_db_con()

        # Benutzer- und Profildaten gemeinsam abrufen
        profile = db_con.execute(
            """
            SELECT
                users.id AS user_id,
                users.name,
                users.email,
                users.phone,
                sitter_profiles.city,
                sitter_profiles.bio,
                sitter_profiles.experience,
                sitter_profiles.accepts_dogs,
                sitter_profiles.accepts_cats
            FROM sitter_profiles
            JOIN users
                ON sitter_profiles.user_id = users.id
            WHERE sitter_profiles.user_id = ?
            """,
            (user_id,)
        ).fetchone()

    except sqlite3.Error:

        current_app.logger.exception(
            "Fehler beim Abrufen des Betreuerprofils."
        )

        return jsonify({
            "error": "Das Betreuerprofil konnte nicht abgerufen werden."
        }), 500

    # Vorhandene Profildaten für Jinja vorbereiten
    profile = dict(profile) if profile is not None else None

    # Formular zum Erstellen oder Bearbeiten anzeigen
    if request.args.get("form") == "1":
        return render_template(
            "sitter/profile_form.html",
            profile=profile,
            editing=profile is not None
        )

    # Eigenes Betreuerprofil anzeigen
    return render_template(
        "sitter/profile.html",
        profile=profile
    )


# Eigenes Betreuerprofil bearbeiten
@bp.route("/profile/edit", methods=["POST"])
@sitter_required
def edit_profile():

    # Profildaten überprüfen
    profile_data, error = validate_profile_data()

    if error:
        flash(error, "error")

        return render_template(
            "sitter/profile_form.html",
            profile=None,
            editing=True
        ), 400

    # Benutzer-ID des angemeldeten Benutzers übernehmen
    user_id = g.user["id"]

    db_con = None

    try:

        # Verbindung zur Datenbank herstellen
        db_con = get_db_con()

        # Vorhandenes Betreuerprofil aktualisieren
        cursor = db_con.execute(
            """
            UPDATE sitter_profiles
            SET
                city = ?,
                bio = ?,
                experience = ?,
                accepts_dogs = ?,
                accepts_cats = ?
            WHERE user_id = ?
            """,
            (
                profile_data["city"],
                profile_data["bio"],
                profile_data["experience"],
                profile_data["accepts_dogs"],
                profile_data["accepts_cats"],
                user_id
            )
        )

        # Überprüfen, ob ein Profil vorhanden ist
        if cursor.rowcount == 0:
            db_con.rollback()

            flash("Es wurde noch kein Betreuerprofil erstellt.", "error")
            return redirect(url_for("sitter.get_profile"), code=303)

        # Telefonnummer im Benutzerkonto aktualisieren
        db_con.execute(
            """
            UPDATE users
            SET phone = ?
            WHERE id = ?
            """,
            (profile_data["phone"], user_id)
        )

        # Änderungen dauerhaft speichern
        db_con.commit()

    except sqlite3.Error:

        # Änderungen bei einem Datenbankfehler rückgängig machen
        if db_con is not None:
            db_con.rollback()

        current_app.logger.exception(
            "Fehler beim Bearbeiten des Betreuerprofils."
        )

        flash("Das Betreuerprofil konnte nicht aktualisiert werden.", "error")

        return render_template(
            "sitter/profile_form.html",
            profile=None,
            editing=True
        ), 500

    # Erfolgreiche Profilbearbeitung bestätigen
    flash("Dein Betreuerprofil wurde erfolgreich bearbeitet.", "success")
    return redirect(url_for("sitter.get_profile"), code=303)
