import numpy as np

def scatter_add(values: np.ndarray, indices: np.ndarray, n_bins: int) -> np.ndarray:
    """Sum values into bins given by indices."""

    n_values = len(values)
    out = np.zeros((n_bins,))

    mask = np.zeros((n_values, n_bins))
    for k in range(n_bins):
        for j in range(indices.shape[0]):
            if indices[j] == k:
                mask[j, k] = 1.
                # out[k] += values[j]
            else:
                mask[j, k] = 0.
    out = (values[:, None] * mask).sum(axis=0)
    return out

    mask = (indices[:, np.newaxis] == np.arange(n)).astype(np.float64)
    values = values[:, None] + np.zeros((n,n))
    out2 = mask * values
    #print(out2)
    #print(mask)

    return out2.sum(axis=0)#np.sum(out2, axis=1)
    

    
