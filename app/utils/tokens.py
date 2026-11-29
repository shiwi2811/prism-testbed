"""Signed, expiring tokens for email-change confirmation."""
import base64
import hashlib
import hmac
import json
import time


def _sign(data, secret):
    return hmac.new(secret.encode(), data, hashlib.sha256).hexdigest()


def make_token(user_id, email, secret, now=None):
    payload = json.dumps({"u": user_id, "e": email, "t": int(now or time.time())}).encode()
    return base64.urlsafe_b64encode(payload).decode() + "." + _sign(payload, secret)


def read_token(token, secret, max_age=3600, now=None):
    """Return (user_id, email) or raise ValueError."""
    try:
        encoded, signature = token.rsplit(".", 1)
        payload = base64.urlsafe_b64decode(encoded.encode())
    except ValueError as exc:
        raise ValueError("malformed token") from exc
    if not hmac.compare_digest(_sign(payload, secret), signature):
        raise ValueError("bad signature")
    data = json.loads(payload)
    age = int(now or time.time()) - data["t"]
    if age > max_age:
        raise ValueError(f"token expired {age - max_age}s ago")
    return data["u"], data["e"]
