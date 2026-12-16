class Solution:
    def reverse(self, x: int) -> int:
        if x < 0:
            s = str(x)[:0:-1]
            if x <= -1000000000 and s > "2147483647":
                return 0
            return -int(s)
        s = str(x)[::-1]
        if x >= 1000000000 and s > "2147483647":
            return 0
        return int(s)
