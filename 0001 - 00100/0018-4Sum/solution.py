from bisect import bisect_left, bisect_right
from collections import Counter


class Solution:
    def fourSum(
        self,
        nums: List[int],
        target: int,
        _Counter=Counter,
        _bisect_left=bisect_left,
        _bisect_right=bisect_right,
        _list=list,
        _type=type,
    ) -> List[List[int]]:
        n = len(nums)
        if n < 4:
            return []

        counts = _Counter(nums)
        m = len(counts)
        if m == 1:
            x = nums[0]
            return [[x, x, x, x]] if (x << 2) == target else []

        u = sorted(counts)
        u_first = u[0]
        u_last = u[-1]

        min_left = (u_first << 1) if counts[u_first] >= 2 else u_first + u[1]
        max_right = (u_last << 1) if counts[u_last] >= 2 else u[-2] + u_last
        if (min_left << 1) > target or (max_right << 1) < target:
            return []

        u_set = set(u) if m < n else None
        res = []
        append = res.append

        # Maps sum (a + b) -> single int `a` (common case) or list of `a`s (collisions)
        lp = {}
        lp_setdefault = lp.setdefault
        min_ls = 1 << 60
        max_ls = -min_ls

        for i, c in enumerate(u):
            if min_left + (c << 1) > target:
                break

            c_i = counts[c]

            # Partition 1: a <= b < c <= d (left and right pairs are strictly disjoint)
            if lp:
                if c_i >= 2:
                    need = target - (c << 1)
                    if need in lp:
                        val = lp[need]
                        if _type(val) is _list:
                            for a in val:
                                append([a, need - a, c, c])
                        else:
                            append([val, need - val, c, c])

                if i + 1 < m:
                    t_c = target - c
                    d_min = t_c - max_ls
                    d_max = t_c - min_ls
                    if d_min <= u_last and d_max >= u[i + 1]:
                        lo = _bisect_left(u, d_min, i + 1, m)
                        hi = _bisect_right(u, d_max, lo, m)
                        for d in u[lo:hi]:
                            need = t_c - d
                            if need in lp:
                                val = lp[need]
                                if _type(val) is _list:
                                    for a in val:
                                        append([a, need - a, c, d])
                                else:
                                    append([val, need - val, c, d])

            # Partition 2: a <= b == c <= d (middle pair uses two copies of c)
            if c_i >= 2:
                rem = target - (c << 1)
                if c_i >= 4 and rem == (c << 1):
                    append([c, c, c, c])
                if c_i >= 3:
                    other = rem - c
                    if other < c and other in u_set:
                        append([other, c, c, c])
                    elif other > c and other in u_set:
                        append([c, c, c, other])
                if 0 < i < m - 1 and u_first + u[i + 1] <= rem <= u[i - 1] + u_last:
                    lo_a = _bisect_left(u, rem - u_last, 0, i)
                    hi_a = _bisect_right(u, rem - u[i + 1], lo_a, i)
                    lo_d = _bisect_left(u, rem - u[i - 1], i + 1, m)
                    hi_d = _bisect_right(u, rem - u_first, lo_d, m)
                    if hi_a - lo_a <= hi_d - lo_d:
                        for a in u[lo_a:hi_a]:
                            if rem - a in u_set:
                                append([a, c, c, rem - a])
                    else:
                        for d in u[lo_d:hi_d]:
                            if rem - d in u_set:
                                append([rem - d, c, c, d])

            # Insert left pairs (a, b) with b = c that can match a future (c', d')
            if i < m - 2:
                nxt = u[i + 1]
                min_right = (nxt << 1) if counts[nxt] >= 2 else nxt + u[i + 2]
            elif i == m - 2 and counts[u_last] >= 2:
                min_right = u_last << 1
            else:
                continue

            a_min = target - c - max_right
            a_max = target - c - min_right
            if a_min <= c and a_max >= u_first:
                lo = _bisect_left(u, a_min, 0, i)
                hi = _bisect_right(u, a_max, lo, i)
                if lo < hi:
                    s_lo = u[lo] + c
                    if s_lo < min_ls:
                        min_ls = s_lo
                    s_hi = u[hi - 1] + c
                    if s_hi > max_ls:
                        max_ls = s_hi
                    for a in u[lo:hi]:
                        s = a + c
                        prev = lp_setdefault(s, a)
                        if prev is not a:
                            if _type(prev) is _list:
                                prev.append(a)
                            else:
                                lp[s] = [prev, a]
                if c_i >= 2 and a_min <= c <= a_max:
                    s = c << 1
                    if s < min_ls:
                        min_ls = s
                    if s > max_ls:
                        max_ls = s
                    prev = lp_setdefault(s, c)
                    if prev is not c:
                        if _type(prev) is _list:
                            prev.append(c)
                        else:
                            lp[s] = [prev, c]

        return res
