from functools import wraps
import sqlite3

from flask import Blueprint, g, request, jsonify, current_app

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