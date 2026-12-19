import math

MAX_MEAN_ABSOLUTE_ERROR = 0.5


def validate_mean_absolute_error(mean_absolute_error, max_mean_absolute_error=MAX_MEAN_ABSOLUTE_ERROR):
    if (
        isinstance(mean_absolute_error, bool)
        or not isinstance(mean_absolute_error, (int, float))
        or not math.isfinite(mean_absolute_error)
    ):
        raise ValueError('Mean absolute error must be a finite number')
    if mean_absolute_error < 0.0:
        raise ValueError(f'Mean absolute error {mean_absolute_error:.4f} must not be negative')
    if mean_absolute_error > max_mean_absolute_error:
        raise ValueError(
            f'Mean absolute error {mean_absolute_error:.4f} is above the maximum allowed error '
            f'of {max_mean_absolute_error:.4f}'
        )
