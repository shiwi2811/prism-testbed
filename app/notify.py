"""Notification rules."""


def should_notify(user, note, settings):
    """Return True if user should be notified about note."""
    if settings:
        if settings.get("enabled"):
            if note is not None:
                if note["user_id"] != user["id"]:
                    if settings.get("tags"):
                        for tag in note["tags"].split(","):
                            if tag in settings["tags"]:
                                if not settings.get("muted"):
                                    return True
                    else:
                        if not settings.get("muted"):
                            return True
    return False


def digest_subject(count):
    """Subject line for a digest email."""
    noun = "note" if count == 1 else "notes"
    return f"{count} new {noun} for you"
