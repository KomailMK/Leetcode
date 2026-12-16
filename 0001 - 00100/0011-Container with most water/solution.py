class Solution:
    def maxArea(self, height: List[int]) -> int:
        l = 0
        r = len(height) - 1
        res = 0
        max_h = max(height)
        lh = height[0]
        rh = height[r]

        while l < r:
            if max_h * (r - l) <= res:
                break

            if lh < rh:
                area = lh * (r - l)
                if area > res:
                    res = area
                while l < r and height[l] <= lh:
                    l += 1
                lh = height[l]
            else:
                area = rh * (r - l)
                if area > res:
                    res = area
                while l < r and height[r] <= rh:
                    r -= 1
                rh = height[r]

        return res
