from bisect import bisect_left, bisect_right


class Solution:
    def searchRange(
        self,
        nums: list[int],
        target: int,
        _bisect_left=bisect_left,
        _bisect_right=bisect_right,
    ) -> list[int]:
        if not nums:
            return [-1, -1]

        first = nums[0]
        if target < first:
            return [-1, -1]
        last = nums[-1]
        if target > last:
            return [-1, -1]

        if first == last:
            return [0, len(nums) - 1]

        if target == first:
            if nums[1] != target:
                return [0, 0]
            return [0, _bisect_right(nums, target, 2) - 1]

        if target == last:
            n1 = len(nums) - 1
            if nums[n1 - 1] != target:
                return [n1, n1]
            return [_bisect_left(nums, target, 1, n1 - 1), n1]

        lo = _bisect_left(nums, target)
        if nums[lo] != target:
            return [-1, -1]
        if nums[lo + 1] != target:
            return [lo, lo]
        return [lo, _bisect_right(nums, target, lo + 2) - 1]
