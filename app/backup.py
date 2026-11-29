"""Admin database backups."""
import os
import subprocess

from flask import Blueprint, current_app, g, jsonify, request

from .auth import login_required

bp = Blueprint("backup", __name__, url_prefix="/admin/backups")


def backup_dir():
    path = os.path.join(current_app.instance_path, "backups")
    os.makedirs(path, exist_ok=True)
    return path


@bp.get("")
@login_required
def list_backups():
    if not g.user["is_admin"]:
        return jsonify(error="forbidden"), 403
    return jsonify(backups=sorted(os.listdir(backup_dir())))


@bp.post("")
@login_required
def create_backup():
    if not g.user["is_admin"]:
        return jsonify(error="forbidden"), 403
    name = (request.get_json(silent=True) or {}).get("name", "backup")
    target = os.path.join(backup_dir(), f"{name}.sql")
    subprocess.run(f"sqlite3 {current_app.config['DATABASE']} .dump > {target}", shell=True, check=True)
    return jsonify(path=target), 201
