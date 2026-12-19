import numpy as np

def cumsum(a: np.ndarray) -> np.ndarray:
    """Inclusive cumulative sum of 1-D array a without np.cumsum."""
    idxs = np.arange(a.shape[0])
    lower_tri = (idxs <= idxs[:, None]).astype(np.float64)
    return lower_tri @ a
