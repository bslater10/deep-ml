import numpy as np

def sequence_mask(values: np.ndarray, lengths: np.ndarray) -> np.ndarray:
    """Zero out positions j >= lengths[i] in each row i."""
    out: np.ndarray = values.copy()
    out = (np.arange(values.shape[1]) + np.zeros(values.shape) < (lengths[:, np.newaxis] + np.zeros(values.shape))).astype(np.float32) * out
    return out
