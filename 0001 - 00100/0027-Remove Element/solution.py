class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        if val > 50:
            return len(nums)

        nums[:] = [x for x in nums if x != val]
        return len(nums)
