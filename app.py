
import os
from flask import Flask, render_template, g, redirect, url_for

import db
from auth import auth

import sitter
import applications
import pets 
import care_requests

app = Flask(__name__)

# Secret Key für die sichere Session-Verwaltung
app.config["SECRET_KEY"] = os.environ.get("PETCARE_SECRET_KEY")

# Sicherheitseinstellungen für Session-Cookies
app.config["SESSION_COOKIE_HTTPONLY"] = True
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"

# Speicherort der SQLite-Datenbank
app.config["DATABASE"] = os.path.join(
    app.instance_path,
    "petcare.sqlite"
)

# Datenbankfunktionen bei Flask registrieren
app.cli.add_command(db.init_db)
app.teardown_appcontext(db.close_db_con)
app.register_blueprint(auth)

app.register_blueprint(sitter.bp)
app.register_blueprint(applications.bp)
app.register_blueprint(pets.bp)
app.register_blueprint(care_requests.bp)


# Startseite von PetCare
@app.route("/")
def home():

    # Nicht angemeldete Benutzer zum Login weiterleiten
    if g.user is None:
        return redirect(url_for("auth.login"))

    if g.user["active_role"] == "sitter":
        return redirect(url_for("applications.dashboard"))

    # Startseite für angemeldete Benutzer anzeigen
    return render_template("index.html", active_page="dashboard")

if __name__ == "__main__":
    app.run(debug=True)

