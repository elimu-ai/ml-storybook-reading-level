import math

import pytest

try:
    from utils.mae_utils import MAX_MEAN_ABSOLUTE_ERROR
    from utils.mae_utils import validate_mean_absolute_error
except ModuleNotFoundError:
    from mae_utils import MAX_MEAN_ABSOLUTE_ERROR
    from mae_utils import validate_mean_absolute_error


def test_validate_mean_absolute_error_accepts_errors_at_threshold():
    validate_mean_absolute_error(MAX_MEAN_ABSOLUTE_ERROR)


def test_validate_mean_absolute_error_accepts_errors_below_threshold():
    validate_mean_absolute_error(0.0)
    validate_mean_absolute_error(0.17)


def test_validate_mean_absolute_error_rejects_errors_above_threshold():
    with pytest.raises(ValueError, match='above the maximum allowed error'):
        validate_mean_absolute_error(0.51)


def test_validate_mean_absolute_error_rejects_non_finite_errors():
    for value in (math.nan, math.inf, -math.inf):
        with pytest.raises(ValueError, match='finite number'):
            validate_mean_absolute_error(value)


def test_validate_mean_absolute_error_rejects_bool_errors():
    for value in (True, False):
        with pytest.raises(ValueError, match='finite number'):
            validate_mean_absolute_error(value)


def test_validate_mean_absolute_error_rejects_negative_errors():
    with pytest.raises(ValueError, match='must not be negative'):
        validate_mean_absolute_error(-0.1)
