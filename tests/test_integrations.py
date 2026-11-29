from app.integrations import sign_payload, verify_signature


def test_sign_and_verify_roundtrip():
    sig = sign_payload({"b": 1, "a": 2}, secret="k")
    assert verify_signature({"a": 2, "b": 1}, sig, secret="k")


def test_verify_rejects_tampered_payload():
    sig = sign_payload({"a": 1}, secret="k")
    assert not verify_signature({"a": 2}, sig, secret="k")
    assert not verify_signature({"a": 1}, None, secret="k")
