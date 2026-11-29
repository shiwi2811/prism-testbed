from app.notify import digest_subject, should_notify

USER = {"id": 1}
NOTE = {"user_id": 2, "tags": "python,web"}


def test_notify_on_followed_tag():
    assert should_notify(USER, NOTE, {"enabled": True, "tags": ["web"]})


def test_no_notify_when_muted_or_own_note():
    assert not should_notify(USER, NOTE, {"enabled": True, "muted": True})
    assert not should_notify(USER, {"user_id": 1, "tags": ""}, {"enabled": True})
    assert not should_notify(USER, NOTE, {"enabled": True, "tags": ["go"]})
    assert not should_notify(USER, NOTE, {})


def test_notify_without_tag_filter():
    assert should_notify(USER, NOTE, {"enabled": True})


def test_digest_subject():
    assert digest_subject(1) == "1 new note for you"
    assert digest_subject(3) == "3 new notes for you"
