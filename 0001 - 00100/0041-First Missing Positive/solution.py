from itertools import count, filterfalse


class Solution:
    def firstMissingPositive(
        self,
        nums: list[int],
        _set=set,
        _min=min,
        _max=max,
        _sum=sum,
        _count=count,
        _filterfalse=filterfalse,
        _next=next,
    ) -> int:
        if 1 not in nums:
            return 1
        if 2 not in nums:
            return 2

        s = _set(nums)
        m = len(s)
        if m == 2:
            return 3

        if m <= 64:
            i = 3
            while i in s:
                i += 1
            return i

        if (m in s or (m + 1) in s) and _min(nums) == 1:
            hi = _max(nums)
            if hi == m:
                return m + 1
            if hi == m + 1:
                total = _sum(nums) if m == len(nums) else _sum(s)
                return ((hi * (hi + 1)) >> 1) - total

        return _next(_filterfalse(s.__contains__, _count(3)))
