import numpy as np

def outer(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """Outer product of 1-D arrays a and b via broadcasting."""
    return np.expand_dims(a, axis = 1) * np.expand_dims(b, axis = 0)
