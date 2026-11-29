import pytest
from devkit import retry


def test_retry_rejects_invalid_settings():
    with pytest.raises(ValueError):
        retry(attempts=0)


def test_retry_does_not_swallow_unlisted_exception():
    @retry(attempts=2, delay=0, exceptions=(ValueError,))
    def fail():
        raise TypeError('not retryable')
    with pytest.raises(TypeError):
        fail()
