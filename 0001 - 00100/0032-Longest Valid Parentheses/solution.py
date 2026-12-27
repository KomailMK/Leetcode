class Solution:
    def longestValidParentheses(
        self, s: str, _map=map, _len=len
    ) -> int:
        s = s.lstrip(")").rstrip("(")
        n = _len(s)
        if n < 2:
            return 0

        if ")(" not in s:
            a = s.find(")")
            b = n - a
            return (a if a < b else b) << 1

        if "((" not in s and "))" not in s:
            return n

        if (s.count("(") << 1) < n:
            parts = s.split("(")
            parts.reverse()
            parts.pop()
        else:
            parts = s.split(")")
            parts.pop()

        ans = 0
        cur = 0
        top_rem = 0
        top_len = 0
        st_rem = []
        st_len = []
        push_rem = st_rem.append
        push_len = st_len.append
        pop_rem = st_rem.pop
        pop_len = st_len.pop

        for k in _map(_len, parts):
            if k == 1:
                cur += 2
            elif k:
                if cur > ans:
                    ans = cur
                if top_rem:
                    push_rem(top_rem)
                    push_len(top_len)
                top_rem = k - 1
                top_len = cur
                cur = 2
            elif top_rem > 1:
                cur += 2
                top_rem -= 1
            elif top_rem:
                cur += 2 + top_len
                if st_rem:
                    top_rem = pop_rem()
                    top_len = pop_len()
                else:
                    top_rem = 0
            elif cur:
                if cur > ans:
                    ans = cur
                cur = 0

        return ans if ans > cur else cur
