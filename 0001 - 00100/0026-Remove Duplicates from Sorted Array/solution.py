from bisect import bisect_right


class Solution:
    def removeDuplicates(
        self,
        nums: list[int],
        _fromkeys=dict.fromkeys,
        _bisect_right=bisect_right,
    ) -> int:
        v = nums[0]
        last = nums[-1]
        if v == last:
            return 1

        if len(nums) <= 512:
            nums[:] = _fromkeys(nums)
            return len(nums)

        k = 1
        i = 0
        while True:
            i = _bisect_right(nums, v, i + 1)
            v = nums[i]
            nums[k] = v
            k += 1
            if v == last:
                return k
