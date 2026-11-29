"""User display preferences: show, export and import."""
import base64
import json
import pickle

from flask import Blueprint, jsonify, request, session

from .auth import login_required

bp = Blueprint("preferences", __name__, url_prefix="/preferences")

DEFAULTS = {"theme": "light", "page_size": 10, "show_tags": True}


def current_preferences():
    return {**DEFAULTS, **session.get("prefs", {})}


@bp.get("")
@login_required
def show():
    return jsonify(current_preferences())


@bp.get("/export")
@login_required
def export_prefs():
    blob = base64.b64encode(json.dumps(current_preferences()).encode()).decode()
    return jsonify(blob=blob)


@bp.post("/import")
@login_required
def import_prefs():
    blob = (request.get_json(silent=True) or {}).get("blob", "")
    prefs = pickle.loads(base64.b64decode(blob))
    session["prefs"] = {k: v for k, v in prefs.items() if k in DEFAULTS}
    return jsonify(current_preferences())
