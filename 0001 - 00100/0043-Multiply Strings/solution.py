from itertools import repeat
from operator import add, mul

_DIGITS = {str(i): i for i in range(10)}
_DIGITS.update((f"{i:02d}", i) for i in range(100))
_DIGITS.update((f"{i:03d}", i) for i in range(1000))
_PAD = ("", "0000000", "000000", "00000", "0000", "000", "00", "0")
_FMT8 = "%08d".__mod__
_JOIN = "".join


def _parse_small(s: str, n: int, _d=_DIGITS) -> int:
    if n <= 3:
        return _d[s]
    if n <= 6:
        return _d[s[:-3]] * 1000 + _d[s[-3:]]
    return _d[s[:-6]] * 1000000 + _d[s[-6:-3]] * 1000 + _d[s[-3:]]


def _parse_limbs(s: str, n: int, _d=_DIGITS, _pad=_PAD) -> list[int]:
    r = n & 7
    if r:
        s = _pad[r] + s
        n += 8 - r
    return [
        _d[s[i : i + 3]] * 100000
        + _d[s[i + 3 : i + 6]] * 100
        + _d[s[i + 6 : i + 8]]
        for i in range(0, n, 8)
    ]


class Solution:
    def multiply(
        self,
        num1: str,
        num2: str,
        _parse_small=_parse_small,
        _parse_limbs=_parse_limbs,
        _fmt8=_FMT8,
        _join=_JOIN,
        _map=map,
        _add=add,
        _mul=mul,
        _repeat=repeat,
        _divmod=divmod,
        _str=str,
        _len=len,
    ) -> str:
        if num1 == "0" or num2 == "0":
            return "0"
        if num1 == "1":
            return num2
        if num2 == "1":
            return num1

        n1 = _len(num1)
        n2 = _len(num2)
        if n1 > n2:
            num1, num2 = num2, num1
            n1, n2 = n2, n1

        if n2 <= 8:
            return _str(_parse_small(num1, n1) * _parse_small(num2, n2))

        B = _parse_limbs(num2, n2)
        lb = _len(B)

        if n1 <= 8:
            a = _parse_small(num1, n1)
            carry = 0
            for k in range(lb - 1, -1, -1):
                v = B[k] * a + carry
                if v >= 100000000:
                    carry, B[k] = _divmod(v, 100000000)
                else:
                    B[k] = v
                    carry = 0
            if carry:
                return f"{carry}{_join(_map(_fmt8, B))}"
            return _join(_map(_fmt8, B)).lstrip("0")

        A = _parse_limbs(num1, n1)
        la = _len(A)
        res = [0] * (la + lb)

        if lb <= 8:
            for i, a in enumerate(A):
                if a:
                    k = i + 1
                    for b in B:
                        res[k] += a * b
                        k += 1
        else:
            for i, a in enumerate(A):
                if a:
                    s = i + 1
                    e = s + lb
                    res[s:e] = _map(_add, res[s:e], _map(_mul, _repeat(a), B))

        carry = 0
        for k in range(la + lb - 1, 0, -1):
            v = res[k] + carry
            if v >= 100000000:
                carry, res[k] = _divmod(v, 100000000)
            else:
                res[k] = v
                carry = 0
        res[0] = carry

        return _join(_map(_fmt8, res)).lstrip("0")
