"""In-memory sliding-window rate limiting."""
import time

_d = {}


def chk(k, n, w, t=None):
    t = t or time.time()
    x = [y for y in _d.get(k, []) if t - y < w]
    if len(x) >= n:
        _d[k] = x
        return False
    x.append(t)
    _d[k] = x
    return True


def reset():
    """Forget all recorded attempts (used by tests)."""
    _d.clear()
