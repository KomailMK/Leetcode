from itertools import islice


def _side_water(
    arr: list[int],
    end: int,
    _max=max,
    _sum=sum,
    _islice=islice,
    _len=len,
) -> int:
    water = 0
    budget = (end << 1) + (end >> 1)

    while end > 64:
        q = end >> 2
        if arr[0] < arr[q] < arr[q << 1] < arr[end - q] < arr[end - 1]:
            break

        m = _max(arr) if end == _len(arr) else _max(_islice(arr, end))
        if not m:
            return water

        idx = arr.index(m, 0, end)
        gap = end - idx - 1
        if gap > 1:
            water += m * gap - _sum(arr[idx + 1 : end])
        elif gap == 1:
            water += m - arr[idx + 1]

        budget -= end
        end = idx
        if budget <= 0:
            break

    if end > 1:
        cur = 0
        for h in arr if end == _len(arr) else arr[:end]:
            if h < cur:
                water += cur - h
            else:
                cur = h
    return water


class Solution:
    def trap(
        self,
        height: list[int],
        _max=max,
        _sum=sum,
        _len=len,
        _side=_side_water,
    ) -> int:
        n = _len(height)
        if n <= 64:
            if n < 3:
                return 0
            l = 1
            r = n - 2
            lm = height[0]
            rm = height[-1]
            water = 0
            while l <= r:
                if lm <= rm:
                    h = height[l]
                    l += 1
                    if h < lm:
                        water += lm - h
                    else:
                        lm = h
                else:
                    h = height[r]
                    r -= 1
                    if h < rm:
                        water += rm - h
                    else:
                        rm = h
            return water

        m = _max(height)
        if not m:
            return 0

        if height[0] == m:
            if height[-1] == m:
                return n * m - _sum(height)
            return _side(height[:0:-1], n - 1)

        p = height.index(m)
        if height[-1] == m:
            water = _side(height, p) if p > 1 else 0
            gap = n - 2 - p
            if gap > 1:
                water += m * gap - _sum(height[p + 1 : n - 1])
            elif gap == 1:
                water += m - height[p + 1]
            return water

        water = _side(height, p) if p > 1 else 0
        if p < n - 2:
            water += _side(height[:p:-1], n - 1 - p)
        return water
