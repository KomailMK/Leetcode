class Solution(object):
    def findMedianSortedArrays(self, nums1, nums2):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: float
        """
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1

        m, n = len(nums1), len(nums2)
        total = m + n
        half = (total + 1) >> 1
        half_m1 = half - 1

        lo, hi = 0, m
        while lo < hi:
            i = (lo + hi) >> 1
            if nums1[i] < nums2[half_m1 - i]:
                lo = i + 1
            else:
                hi = i

        i = lo
        j = half - i

        if i == 0:
            max_left = nums2[j - 1]
        elif j == 0:
            max_left = nums1[i - 1]
        else:
            a, b = nums1[i - 1], nums2[j - 1]
            max_left = a if a > b else b

        if total & 1:
            return float(max_left)

        if i == m:
            min_right = nums2[j]
        elif j == n:
            min_right = nums1[i]
        else:
            a, b = nums1[i], nums2[j]
            min_right = a if a < b else b

        return (max_left + min_right) * 0.5