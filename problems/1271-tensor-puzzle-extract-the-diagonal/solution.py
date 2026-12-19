import numpy as np

def diag(A: np.ndarray) -> np.ndarray:
    """Return the main diagonal of square matrix A."""
    diag = np.zeros((A.shape[0],))
    for i in range(diag.shape[0]):
        diag[i] = A[i, i]
    return diag
