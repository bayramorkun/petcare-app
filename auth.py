import re
import sqlite3

from functools import wraps
from flask import Blueprint, request, jsonify, session, g, render_template, flash, redirect, url_for
from werkzeug.security import generate_password_hash, check_password_hash

from db import get_db_con


# Blueprint 
auth = Blueprint("auth", __name__)

# Formular bei einem Validierungsfehler erneut anzeigen
def form_error(template, message, status=400):
    flash(message, "error")
    return render_template(template), status


# Registrierung eines neuen Benutzers
@auth.route("/register", methods=["GET", "POST"])
def register():

      # Registrierungsformular anzeigen
    if request.method == "GET":
        return render_template("auth/register.html")


    # 1. Übermittelte Registrierungsdaten auslesen
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip().lower()
    password = request.form.get("password", "")
    password_confirm = request.form.get("password_confirm", "")
    role = request.form.get("role", "")

    
    # 2. Pflichtfelder überprüfen
    if not name or not email or not password or not password_confirm:
        return form_error(
            "auth/register.html",
            "Bitte alle Pflichtfelder ausfüllen."
        )

    # 3. E-Mail-Format überprüfen
    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
        return form_error(
            "auth/register.html",
            "Bitte eine gültige E-Mail-Adresse eingeben."
        )

    # 4. Mindestlänge des Passworts überprüfen
    if len(password) < 8:
        return form_error(
            "auth/register.html",
            "Das Passwort muss mindestens 8 Zeichen enthalten."
        )

    # 5. Passwörter vergleichen
    if password != password_confirm:
        return form_error(
            "auth/register.html",
            "Die Passwörter stimmen nicht überein."
        )

    # 6. Ausgewählte Rolle überprüfen
    if role not in ("owner", "sitter"):
        return form_error(
            "auth/register.html",
            "Bitte eine gültige Rolle auswählen."
        )

    # 7. Rollenwerte für die Datenbank festlegen
    if role == "owner":
        is_owner = 1
        is_sitter = 0
    else:
        is_owner = 0
        is_sitter = 1

    # 8. Passwort sicher hashen
    password_hash = generate_password_hash(password)

    # 9. Verbindung zur bestehenden Datenbank herstellen
    db_con = get_db_con()

    # 10. Benutzer in der Datenbank speichern
    try:
        db_con.execute(
            """
            INSERT INTO users (
                name,
                email,
                password_hash,
                is_owner,
                is_sitter,
                active_role
            )
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                name,
                email,
                password_hash,
                is_owner,
                is_sitter,
                role
            )
        )

        db_con.commit()

    except sqlite3.IntegrityError as error:
        db_con.rollback()

               # Doppelte E-Mail-Adresse abfangen
        if error.sqlite_errorcode == sqlite3.SQLITE_CONSTRAINT_UNIQUE:
            return form_error(
                "auth/register.html",
                "Diese E-Mail-Adresse ist bereits registriert.",
                409
            )

        raise

       # 11. Erfolgreiche Registrierung bestätigen
    flash("Registrierung erfolgreich. Du kannst dich jetzt anmelden.", "success")
    return redirect(url_for("auth.login"), code=303)



# Anmeldung eines registrierten Benutzers
@auth.route("/login", methods=["GET", "POST"])
def login():

    # Anmeldeformular anzeigen
    if request.method == "GET":
        return render_template("auth/login.html")

    # 1. Anmeldedaten auslesen
    email = request.form.get("email", "").strip().lower()
    password = request.form.get("password", "")

    # 2. Pflichtfelder überprüfen
    if not email or not password:
        return form_error(
            "auth/login.html",
            "Bitte E-Mail-Adresse und Passwort eingeben."
        )

    # 3. Benutzer anhand der E-Mail-Adresse suchen
    db_con = get_db_con()

    user = db_con.execute(
        """
        SELECT id, password_hash
        FROM users
        WHERE email = ?
        """,
        (email,)
    ).fetchone()

    # 4. Benutzer und Passwort überprüfen
    if user is None or not check_password_hash(
        user["password_hash"], password
    ):
        return form_error(
            "auth/login.html",
            "E-Mail-Adresse oder Passwort ist falsch.",
            401
        )

    # 5. Vorherige Session leeren
    session.clear()

    # 6. Benutzer-ID in der Session speichern
    session["user_id"] = user["id"]

    # 7. Zum Dashboard weiterleiten
    return redirect(url_for("home"), code=303)


# Angemeldeten Benutzer bei jeder Anfrage ermitteln
@auth.before_app_request
def load_logged_in_user():

    # Benutzer-ID aus der Session auslesen
    user_id = session.get("user_id")

    # Standardmäßig ist kein Benutzer angemeldet
    g.user = None

    # Falls eine Benutzer-ID vorhanden ist
    if user_id is not None:

        db_con = get_db_con()

        # Aktuelle Benutzerdaten aus der Datenbank laden
        g.user = db_con.execute(
            """
            SELECT id, name, email,
                   is_owner, is_sitter, active_role
            FROM users
            WHERE id = ?
            """,
            (user_id,)
        ).fetchone()

        # Session leeren, falls der Benutzer nicht mehr existiert
        if g.user is None:
            session.clear()





# Zugriff auf geschützte Funktionen kontrollieren
def login_required(view):

    @wraps(view)
    def wrapped_view(*args, **kwargs):

        # Prüfen, ob ein Benutzer angemeldet ist
        if g.user is None:
            return jsonify({
                "error": "Bitte zuerst anmelden."
            }), 401

        # Geschützte Funktion ausführen
        return view(*args, **kwargs)

    return wrapped_view



#
# Angemeldeten Benutzer abmelden
@auth.route("/logout", methods=["POST"])
def logout():

    # Session-Daten entfernen
    session.clear()

    # Erfolgreiche Abmeldung bestätigen
    flash("Du wurdest erfolgreich abgemeldet.", "success")

    # Zur Login-Seite weiterleiten
    return redirect(url_for("auth.login"), code=303)



# Aktive Benutzerrolle wechseln
@auth.route("/switch-role", methods=["POST"])
@login_required
def switch_role():

    # 1. Gewünschte Rolle auslesen
    role = request.form.get("role", "")

       # 2. Ausgewählte Rolle überprüfen
    if role not in ("owner", "sitter"):
        flash("Bitte eine gültige Rolle auswählen.", "error")
        return redirect(url_for("home"), code=303)

    # 3. ID des angemeldeten Benutzers ermitteln
    user_id = g.user["id"]

    # 4. Verbindung zur Datenbank herstellen
    db_con = get_db_con()

    # 5. Gewünschte Rolle aktivieren und wechseln
    if role == "owner":
        db_con.execute(
            """
            UPDATE users
            SET is_owner = 1,
                active_role = ?
            WHERE id = ?
            """,
            (role, user_id)
        )

    else:
        db_con.execute(
            """
            UPDATE users
            SET is_sitter = 1,
                active_role = ?
            WHERE id = ?
            """,
            (role, user_id)
        )

    # 6. Änderungen dauerhaft speichern
    db_con.commit()

       # 7. Erfolgreichen Rollenwechsel bestätigen
    flash("Deine Rolle wurde erfolgreich gewechselt.", "success")
    return redirect(url_for("home"), code=303)
