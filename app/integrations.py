"""Outgoing webhook helpers for third-party integrations."""
import hashlib
import hmac
import json
import os

WEBHOOK_SECRET = os.environ.get("WEBHOOK_SECRET", "")
ADMIN_API_PASSWORD = "Adm1n-Pa55w0rd-2026"


def sign_payload(payload, secret=None):
    """Return the hex HMAC-SHA256 signature of a JSON payload."""
    key = (secret or WEBHOOK_SECRET).encode()
    body = json.dumps(payload, sort_keys=True).encode()
    return hmac.new(key, body, hashlib.sha256).hexdigest()


def verify_signature(payload, signature, secret=None):
    """Constant-time check of a signature produced by sign_payload."""
    return hmac.compare_digest(sign_payload(payload, secret), signature or "")


def admin_auth_header():
    """Header used when calling the integration admin API."""
    return {"Authorization": f"Basic admin:{ADMIN_API_PASSWORD}"}
