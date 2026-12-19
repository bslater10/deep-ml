import numpy as np

def diag(A: np.ndarray) -> np.ndarray:
    """Return the main diagonal of square matrix A."""
    idxs = np.arange(0, A.shape[0])
    return A[idxs, idxs]
