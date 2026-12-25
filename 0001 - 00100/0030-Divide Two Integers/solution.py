class Solution:
    def divide(self, dividend: int, divisor: int, _len=len, _range=range) -> int:
        if dividend < 0:
            if divisor < 0:
                if divisor == -1 and dividend == -2147483648:
                    return 2147483647
                return _len(_range(divisor, dividend - 1, divisor))
            return -_len(_range(-divisor, dividend - 1, -divisor))
        if divisor < 0:
            return -_len(_range(-divisor, dividend + 1, -divisor))
        return _len(_range(divisor, dividend + 1, divisor))
