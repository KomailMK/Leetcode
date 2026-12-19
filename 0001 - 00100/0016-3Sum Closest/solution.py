from bisect import bisect_left, bisect_right


class Solution:
    def threeSumClosest(
        self,
        nums: List[int],
        target: int,
        _bisect_left=bisect_left,
        _bisect_right=bisect_right,
    ) -> int:
        nums.sort()
        n = len(nums)

        s_min = nums[0] + nums[1] + nums[2]
        if target <= s_min:
            return s_min
        s_max = nums[-3] + nums[-2] + nums[-1]
        if target >= s_max:
            return s_max

        # Trim elements that can never beat the boundary triplets
        lo_idx = _bisect_right(nums, target - nums[-2] - nums[-1], 0, n - 2)
        lo = lo_idx - 1 if lo_idx > 1 else 0
        if lo and nums[lo] + nums[-2] + nums[-1] == target:
            return target

        hi_idx = _bisect_left(nums, target - nums[lo] - nums[lo + 1], lo + 2, n)
        if hi_idx < n:
            if nums[lo] + nums[lo + 1] + nums[hi_idx] == target:
                return target
            hi = hi_idx + 1
        else:
            hi = n

        # Bitset DP over shifted values: b_k tracks all achievable k-element sums
        mn = nums[lo]
        t = target - 3 * mn
        b1 = b2 = b3 = 0
        prev = mn - 1
        cnt = 0

        for v in (nums[lo:hi] if lo or hi < n else nums):
            if v == prev:
                cnt += 1
                if cnt > 3:
                    continue
            else:
                prev = v
                cnt = 1
            x = v - mn
            b3 |= b2 << x
            b2 |= b1 << x
            b1 |= 1 << x

        # O(1) C-level bit extraction for nearest sum above and below target
        above = b3 >> t
        if above & 1:
            return target
        d_up = (above & -above).bit_length() - 1
        d_down = t - (b3 & ((1 << t) - 1)).bit_length() + 1
        return target + d_up if d_up < d_down else target - d_down
