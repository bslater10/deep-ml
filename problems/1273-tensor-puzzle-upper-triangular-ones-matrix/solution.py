import numpy as np

def triu_ones(n: int) -> np.ndarray:
    """n x n upper-triangular matrix of ones (including diagonal)."""
    
    idxs = np.arange(n)
    return (idxs >= idxs[:, np.newaxis]).astype(np.float64)
