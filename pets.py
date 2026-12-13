from functools import wraps

from flask import Blueprint, g, request, jsonify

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