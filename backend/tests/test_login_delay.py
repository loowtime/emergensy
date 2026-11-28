import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from main import (
    LOGIN_FAIL_DELAY_MAX_ATTEMPTS,
    LOGIN_FAIL_DELAY_SECONDS,
    login_failure_delay,
)


def test_delay_starts_at_base():
    # attempts starts at 1 on the first failure, so delay is always >= base.
    assert login_failure_delay(1) == LOGIN_FAIL_DELAY_SECONDS


def test_delay_grows_with_attempts():
    assert login_failure_delay(2) > login_failure_delay(1)
    assert login_failure_delay(5) > login_failure_delay(2)


def test_delay_is_capped():
    assert login_failure_delay(LOGIN_FAIL_DELAY_MAX_ATTEMPTS) == (
        LOGIN_FAIL_DELAY_MAX_ATTEMPTS * LOGIN_FAIL_DELAY_SECONDS
    )
    assert login_failure_delay(1000) == (
        LOGIN_FAIL_DELAY_MAX_ATTEMPTS * LOGIN_FAIL_DELAY_SECONDS
    )


def test_delay_never_negative():
    assert login_failure_delay(0) == 0
    assert login_failure_delay(-5) == 0
