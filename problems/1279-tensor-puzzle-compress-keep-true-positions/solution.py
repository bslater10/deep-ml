import numpy as np

def compress(g: np.ndarray, v: np.ndarray) -> np.ndarray:
    """Pack v[g] into the front of a zero vector of length len(v)."""
    out: np.ndarray = np.zeros((v.shape[0]))
    out[:np.sum(g)] = v[g]
    return out