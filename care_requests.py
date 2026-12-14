from datetime import date
import sqlite3

from flask import Blueprint, g, request, current_app, render_template, flash, redirect, url_for

from db import get_db_con
from pets import owner_required


# Blueprint für Betreuungsanfragen
bp = Blueprint("care_requests", __name__, url_prefix="/care-requests")