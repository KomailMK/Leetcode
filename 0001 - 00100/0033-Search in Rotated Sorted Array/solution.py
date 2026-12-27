from bisect import bisect_left


class Solution:
    def search(
        self,
        nums: list[int],
        target: int,
        _bisect_left=bisect_left,
    ) -> int:
        first = nums[0]
        if target == first:
            return 0

        n = len(nums)
        last = nums[-1]
        if target == last:
            return n - 1
        if n <= 2:
            return -1

        if first < last:
            if target < first or target > last:
                return -1
            i = _bisect_left(nums, target, 1, n - 1)
            return i if nums[i] == target else -1

        if last < target < first:
            return -1

        lo, hi = 1, n - 1
        while lo < hi:
            mid = (lo + hi) >> 1
            if nums[mid] > last:
                lo = mid + 1
            else:
                hi = mid

        i = (
            _bisect_left(nums, target, 1, lo)
            if target > first
            else _bisect_left(nums, target, lo, n - 1)
        )
        return i if nums[i] == target else -1
