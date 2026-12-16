_GET = {
    '0': 0, '1': 1, '2': 2, '3': 3, '4': 4,
    '5': 5, '6': 6, '7': 7, '8': 8, '9': 9,
}.get


class Solution:
    def myAtoi(self, s: str) -> int:
        s = s.lstrip(' ')
        if not s:
            return 0

        neg = False
        first = s[0]
        if first == '-':
            neg = True
            s = s[1:]
        elif first == '+':
            s = s[1:]

        res = 0
        get = _GET
        for c in s.lstrip('0')[:11]:
            if (d := get(c)) is None:
                break
            res = res * 10 + d

        if neg:
            return -2147483648 if res > 2147483648 else -res
        return 2147483647 if res > 2147483647 else res
