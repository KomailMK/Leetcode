class Solution:
    def longestCommonPrefix(
        self, strs: List[str], _min=min, _max=max, _enumerate=enumerate
    ) -> str:
        s1 = _min(strs)
        s2 = _max(strs)
        if s2.startswith(s1):
            return s1
        for i, c in _enumerate(s1):
            if c != s2[i]:
                return s1[:i]
        return s1
