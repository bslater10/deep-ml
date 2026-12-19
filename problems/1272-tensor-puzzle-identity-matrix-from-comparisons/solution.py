import numpy as np

def eye(n: int) -> np.ndarray:
    """n x n identity matrix without np.eye."""
    i = np.arange(0, n)
    j = np.arange(0, n)

    A = (i + j[:, None]) * 0.

    #A = np.zeros((n, n), dtype=np.float64)
    A[i, j] = 1.
    return A

