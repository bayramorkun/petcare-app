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
    