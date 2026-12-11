class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        window = ""
        max_len = 0

        for ch in s:
            if ch in window:
                if len(window) > max_len:
                    max_len = len(window)
                window = window[window.index(ch) + 1:] + ch
            else:
                window += ch

        return max(max_len, len(window))
