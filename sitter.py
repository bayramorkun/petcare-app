from functools import wraps
import re

from flask import Blueprint, g, request, jsonify

from db import get_db_con
from auth import login_required


#Blueprint für Betreuerprofil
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
