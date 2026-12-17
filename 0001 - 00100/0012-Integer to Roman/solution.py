# 0ms solution:
_MC = (
    "", "C", "CC", "CCC", "CD", "D", "DC", "DCC", "DCCC", "CM",
    "M", "MC", "MCC", "MCCC", "MCD", "MD", "MDC", "MDCC", "MDCCC", "MCM",
    "MM", "MMC", "MMCC", "MMCCC", "MMCD", "MMD", "MMDC", "MMDCC", "MMDCCC", "MMCM",
    "MMM", "MMMC", "MMMCC", "MMMCCC", "MMMCD", "MMMD", "MMMDC", "MMMDCC", "MMMDCCC", "MMMCM",
)
_XI = (
    "", "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX",
    "X", "XI", "XII", "XIII", "XIV", "XV", "XVI", "XVII", "XVIII", "XIX",
    "XX", "XXI", "XXII", "XXIII", "XXIV", "XXV", "XXVI", "XXVII", "XXVIII", "XXIX",
    "XXX", "XXXI", "XXXII", "XXXIII", "XXXIV", "XXXV", "XXXVI", "XXXVII", "XXXVIII", "XXXIX",
    "XL", "XLI", "XLII", "XLIII", "XLIV", "XLV", "XLVI", "XLVII", "XLVIII", "XLIX",
    "L", "LI", "LII", "LIII", "LIV", "LV", "LVI", "LVII", "LVIII", "LIX",
    "LX", "LXI", "LXII", "LXIII", "LXIV", "LXV", "LXVI", "LXVII", "LXVIII", "LXIX",
    "LXX", "LXXI", "LXXII", "LXXIII", "LXXIV", "LXXV", "LXXVI", "LXXVII", "LXXVIII", "LXXIX",
    "LXXX", "LXXXI", "LXXXII", "LXXXIII", "LXXXIV", "LXXXV", "LXXXVI", "LXXXVII", "LXXXVIII", "LXXXIX",
    "XC", "XCI", "XCII", "XCIII", "XCIV", "XCV", "XCVI", "XCVII", "XCVIII", "XCIX",
)


class Solution:
    def intToRoman(self, num: int, _mc=_MC, _xi=_XI) -> str:
        return _mc[num // 100] + _xi[num % 100]


# Efficient solution
# _MC = [
#     m + c
#     for m in ("", "M", "MM", "MMM")
#     for c in ("", "C", "CC", "CCC", "CD", "D", "DC", "DCC", "DCCC", "CM")
# ]
# _XI = [
#     x + i
#     for x in ("", "X", "XX", "XXX", "XL", "L", "LX", "LXX", "LXXX", "XC")
#     for i in ("", "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX")
# ]
# _ROMAN = [a + b for a in _MC for b in _XI]


# class Solution:
#     intToRoman = staticmethod(_ROMAN.__getitem__)
