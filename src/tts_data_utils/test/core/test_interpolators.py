import pytest
from tts_data_utils.core.interpolators import (
    StepInterpolator, LinearInterpolator, SuperpositionInterpolator,
    BoundedStepInterpolator
)

# --- 1. Interpolator Fixtures & Tests ---

@pytest.fixture
def basic_series():
    """Standard setup: 3 points at t=10, 20, 30 with values 100, 200, 100"""
    return [10.0, 20.0, 30.0], [100, 200, 100]

@pytest.mark.parametrize("target, expected", [
    (10.0, 100),   # Exact match
    (15.0, 100),   # Step hold
    (29.9, 200),   # Just before next point
    (5.0, None),   # Before data starts
])
def test_step_interpolator(basic_series, target, expected):
    times, values = basic_series
    assert StepInterpolator().interpolate(target, times, values) == expected

def test_step_timeout(basic_series):
    times, values = basic_series
    # t=25 is 5 seconds after t=20. Timeout=2 should return None.
    assert StepInterpolator().interpolate(25.0, times, values, timeout=2.0) is None

def test_linear_interpolator(basic_series):
    times, values = basic_series
    # Halfway between 100 and 200
    assert LinearInterpolator().interpolate(15.0, times, values) == 150.0

def test_superposition_interpolator(basic_series):
    times, values = basic_series
    interp = SuperpositionInterpolator()
    # At exact point: no uncertainty
    assert interp.interpolate(20.0, times, values) == 200
    # Between points with different values: returns both
    assert interp.interpolate(15.0, times, values) == [100, 200]
    # Between points with same value: returns single value (if values were 100, 100)
    assert interp.interpolate(25.0, [20, 30], [100, 100]) == 100

def test_bounded_step_interpolator():
    times, values = [10.0], [100]
    interp = BoundedStepInterpolator(validity_duration=5.0)
    assert interp.interpolate(12.0, times, values) == 100
    assert interp.interpolate(16.0, times, values) is None
