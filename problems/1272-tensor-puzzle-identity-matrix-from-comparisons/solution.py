import numpy as np

def eye(n: int) -> np.ndarray:
    """n x n identity matrix without np.eye."""
    row_idx = np.arange(0, n)
    col_idx = np.arange(0, n)

    A = np.zeros((n, n), dtype=np.float64)
    A[row_idx, col_idx] = 1.
    return A

