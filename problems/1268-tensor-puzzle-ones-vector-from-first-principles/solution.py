import numpy as np

def ones(n: int) -> np.ndarray:
    """Return a length-n float vector of ones without calling np.ones."""
    ones: np.ndarray = np.arange(0, n, 1) * 0. + 1.
    return ones
