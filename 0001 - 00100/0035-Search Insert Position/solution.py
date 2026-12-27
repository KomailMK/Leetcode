from bisect import bisect_left


class Solution:
    def searchInsert(
        self, nums: list[int], target: int, _bisect_left=bisect_left
    ) -> int:
        return _bisect_left(nums, target)
