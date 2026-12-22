class Solution:
    _DP = [[""], ["()"]]

    def generateParenthesis(self, n: int, _dp=_DP) -> list[str]:
        for i in range(len(_dp), n + 1):
            prev = _dp[-1]
            cur = [f"({a})" for a in prev]
            extend = cur.extend
            extend(map("()".__add__, prev))

            if i > 2:
                dp2 = _dp[-2]
                extend(map("(())".__add__, dp2))
                if i > 3:
                    extend([f"({a})()" for a in dp2])

            for j in range(2, i - 2):
                y = _dp[~j]
                if len(y) > 4:
                    for a in _dp[j]:
                        extend(map(f"({a})".__add__, y))
                else:
                    extend([f"({a}){b}" for a in _dp[j] for b in y])

            _dp.append(cur)

        return _dp[n][:]
