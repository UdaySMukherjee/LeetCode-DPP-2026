# I_A_W
import numpy as np


class Solution:
    def minLights(self, lights: list[int]) -> int:
        arr = np.asarray(lights, np.int64)
        n = arr.size

        pos_mask = arr > 0
        pos = np.flatnonzero(pos_mask)
        if pos.size == 0:
            return (n + 2) // 3

        v = arr[pos]
        j = np.maximum(0, pos - v)
        vals = pos + v + 1

        reach = np.zeros(n, np.int64)
        np.maximum.at(reach, j, vals)

        running_max = np.maximum.accumulate(reach)
        is_new_max = np.empty(n, bool)
        is_new_max[0] = running_max[0] > 0
        is_new_max[1:] = running_max[1:] > running_max[:-1]

        jump_indices = np.flatnonzero(is_new_max)
        prev_vals = np.empty(jump_indices.size, np.int64)
        prev_vals[0] = 0
        prev_vals[1:] = running_max[jump_indices[:-1]]

        step_counts = np.maximum(0, jump_indices - prev_vals + 2) // 3
        tail_count = max(0, n - int(running_max[-1]) + 2) // 3

        return int(step_counts.sum()) + tail_count
