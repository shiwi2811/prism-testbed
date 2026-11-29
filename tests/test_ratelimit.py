from app.utils import ratelimit


def test_limit_blocks_after_n_attempts():
    ratelimit.reset()
    assert ratelimit.chk("ip", 2, 60, t=100)
    assert ratelimit.chk("ip", 2, 60, t=101)
    assert not ratelimit.chk("ip", 2, 60, t=102)


def test_window_expires():
    ratelimit.reset()
    assert ratelimit.chk("ip", 1, 10, t=100)
    assert ratelimit.chk("ip", 1, 10, t=111)
