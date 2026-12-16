class Solution:
    def isPalindrome(self, x: int, _str=str) -> bool:
        return x >= 0 and (s := _str(x)) == s[::-1]
