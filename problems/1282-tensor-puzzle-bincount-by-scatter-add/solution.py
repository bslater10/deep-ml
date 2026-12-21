import numpy as np

def bincount(a: np.ndarray, n_bins: int) -> np.ndarray:
    """Count occurrences of 0..n_bins-1 in integer array a."""
    bincounts = np.zeros((n_bins,), dtype=np.int32)
    np.add.at(bincounts, a[:], np.ones(a.shape[0]))
    return bincounts
