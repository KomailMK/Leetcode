class Solution:
    def nextPermutation(self, nums: list[int]) -> None:
        n = len(nums)
        if n < 2:
            return

        prev = nums[-2]
        last = nums[-1]
        if prev < last:
            nums[-2] = last
            nums[-1] = prev
            return

        i = n - 3
        while i >= 0:
            cur = nums[i]
            if cur < prev:
                j = n - 1
                while (v := nums[j]) <= cur:
                    j -= 1
                nums[i] = v
                nums[j] = cur
                nums[i + 1 :] = nums[:i:-1]
                return
            prev = cur
            i -= 1

        nums.reverse()
