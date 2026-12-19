import numpy as np

def vector_sum(a: np.ndarray):
    """Sum elements of 1-D array a without np.sum / loops."""
    ones = np.arange(0, a.shape[0]) * 0. + 1.
    # print((ones).shape)
    return a @ ones
