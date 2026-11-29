"""Notes app: a small Flask application with login, profiles and search."""
import os
import secrets

from flask import Flask, jsonify


def create_app(test_config=None):
    """Application factory."""
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_mapping(
        SECRET_KEY=os.environ.get("APP_SECRET_KEY") or secrets.token_hex(32),
        DATABASE=os.path.join(app.instance_path, "notes.db"),
        MAX_PER_PAGE=50,
    )
    if test_config is not None:
        app.config.update(test_config)
    os.makedirs(app.instance_path, exist_ok=True)

    from . import auth, db, notes, profile, search, preferences

    db.init_app(app)
    app.register_blueprint(auth.bp)
    app.register_blueprint(profile.bp)
    app.register_blueprint(search.bp)
    app.register_blueprint(notes.bp)
    app.register_blueprint(preferences.bp)

    @app.get("/health")
    def health():
        return jsonify(status="ok")

    return app
