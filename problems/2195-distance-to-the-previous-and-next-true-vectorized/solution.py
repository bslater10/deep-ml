import numpy as np

def true_distances(mask):
    """Distance to the previous and next True along the last axis, -1 where none exists."""
    
    def _prev(_mask):
        pos = np.arange(_mask.shape[-1]) + np.zeros(_mask.shape)
        pos[_mask == False] = -1
        
        running_max = np.maximum.accumulate(pos, axis=-1)
        temp = np.arange(_mask.shape[-1]) - running_max
        temp[running_max == -1] = -1
        return temp

    mask = np.array(mask).astype(np.int32)
    return {
        "prev": _prev(mask).tolist(),
        "next": _prev(mask[..., ::-1])[..., ::-1].tolist()
    }
