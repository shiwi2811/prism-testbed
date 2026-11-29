from app.moderation import contains_banned


def test_contains_banned():
    assert contains_banned("Buynow, cheap!")
    assert not contains_banned("hello world")


def test_note_with_banned_word_rejected(logged_in):
    assert logged_in.post("/notes", json={"title": "x", "body": "spamword"}).status_code == 400
