"""Interpolation strategies for aligning telemetry channels onto a common timeline."""
import bisect
from abc import ABC, abstractmethod

from scipy.interpolate import interp1d


# --- 1. Abstract Base Classes ---

class Interpolator(ABC):
    """Strategy for calculating values between known data points."""
    
    @abstractmethod
    def interpolate(self, target_time, times, values, timeout=None):
        """
        Calculate an interpolated value for a specific target time.

        Args:
            target_time (float): The specific timestamp (seconds) to solve for.
            times (List[float]): A sorted list of all available timestamps.
            values (List[Any]): A list of values corresponding to the 'times' list.
            timeout (Optional[float]): Max allowed duration (seconds) before returning None.

        Returns:
            Any: The calculated value at target_time, or None if no valid data exists.
        """
        pass

# --- 2. Concrete Interpolators ---

class StepInterpolator(Interpolator):
    """Zero-order hold: uses the most recent value."""
    
    def interpolate(self, target_time, times, values, timeout=None):
        """
        Args:
            target_time (float): Solve time in seconds.
            times (List[float]): Known timestamps.
            values (List[Any]): Known data points.
            timeout (Optional[float]): Max lookback duration.
        """
        idx = bisect.bisect_right(times, target_time) - 1
        if idx < 0: return None
        if timeout is not None and (target_time - times[idx] > timeout): return None
        return values[idx]

class SuperpositionInterpolator(Interpolator):
    """
    Reflects the uncertainty of 'when' a transition occurred.
    Returns BOTH states as a list during transition zones.
    """
    
    def interpolate(self, target_time, times, values, timeout=None):
        """
        Args:
            target_time (float): Solve time in seconds.
            times (List[float]): Known timestamps.
            values (List[Any]): Known data points.
            timeout (Optional[float]): Max lookback duration.
        """
        idx = bisect.bisect_right(times, target_time) - 1
        if idx < 0: return None
        
        if target_time == times[idx] or idx == len(times) - 1:
            return values[idx]
        
        current_val = values[idx]
        next_val = values[idx+1]
        
        if current_val == next_val:
            return current_val
        
        return [current_val, next_val]

class BoundedStepInterpolator(Interpolator):
    """The state is only valid for a fixed duration after a sample."""
    
    def __init__(self, validity_duration):
        """
        Args:
            validity_duration (float): Max seconds a sample remains valid.
        """
        self.validity_duration = validity_duration

    def interpolate(self, target_time, times, values, timeout=None):
        """
        Args:
            target_time (float): Solve time in seconds.
            times (List[float]): Known timestamps.
            values (List[Any]): Known data points.
            timeout (Optional[float]): Ignored in favor of validity_duration.
        """
        idx = bisect.bisect_right(times, target_time) - 1
        if idx < 0: return None
        if (target_time - times[idx] > self.validity_duration):
            return None
        return values[idx]

class LinearInterpolator(Interpolator):
    """First-order hold: connects points with straight lines."""
    
    def interpolate(self, target_time, times, values, timeout=None):
        """
        Args:
            target_time (float): Solve time in seconds.
            times (List[float]): Known timestamps.
            values (List[float]): Known numeric data.
            timeout (Optional[float]): Max distance to nearest sample.
        """
        if len(times) < 2: 
            return values[0] if (values and times[0] == target_time) else None
        idx = bisect.bisect_right(times, target_time) - 1
        if timeout is not None and idx >= 0 and (target_time - times[idx] > timeout):
            return None
        f = interp1d(times, values, kind='linear', fill_value="extrapolate")
        return float(f(target_time))

class CubicInterpolator(Interpolator):
    """Smooth curve fitting for sampled physical data."""
    
    def interpolate(self, target_time, times, values, timeout=None):
        """
        Args:
            target_time (float): Solve time in seconds.
            times (List[float]): Known timestamps.
            values (List[float]): Known numeric data.
            timeout (Optional[float]): Max distance to nearest sample.
        """
        if len(times) < 4: 
            return LinearInterpolator().interpolate(target_time, times, values, timeout)
        idx = bisect.bisect_right(times, target_time) - 1
        if timeout is not None and idx >= 0 and (target_time - times[idx] > timeout):
            return None
        f = interp1d(times, values, kind='cubic', fill_value="extrapolate")
        return float(f(target_time))
