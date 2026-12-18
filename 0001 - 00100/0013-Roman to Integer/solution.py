_MC = {
    "": 0, "C": 100, "CC": 200, "CCC": 300, "CD": 400, "D": 500, "DC": 600, "DCC": 700, "DCCC": 800, "CM": 900,
    "M": 1000, "MC": 1100, "MCC": 1200, "MCCC": 1300, "MCD": 1400, "MD": 1500, "MDC": 1600, "MDCC": 1700, "MDCCC": 1800, "MCM": 1900,
    "MM": 2000, "MMC": 2100, "MMCC": 2200, "MMCCC": 2300, "MMCD": 2400, "MMD": 2500, "MMDC": 2600, "MMDCC": 2700, "MMDCCC": 2800, "MMCM": 2900,
    "MMM": 3000, "MMMC": 3100, "MMMCC": 3200, "MMMCCC": 3300, "MMMCD": 3400, "MMMD": 3500, "MMMDC": 3600, "MMMDCC": 3700, "MMMDCCC": 3800, "MMMCM": 3900,
}
_XI = {
    "I": 1, "II": 2, "III": 3, "IV": 4, "V": 5, "VI": 6, "VII": 7, "VIII": 8, "IX": 9,
    "X": 10, "XI": 11, "XII": 12, "XIII": 13, "XIV": 14, "XV": 15, "XVI": 16, "XVII": 17, "XVIII": 18, "XIX": 19,
    "XX": 20, "XXI": 21, "XXII": 22, "XXIII": 23, "XXIV": 24, "XXV": 25, "XXVI": 26, "XXVII": 27, "XXVIII": 28, "XXIX": 29,
    "XXX": 30, "XXXI": 31, "XXXII": 32, "XXXIII": 33, "XXXIV": 34, "XXXV": 35, "XXXVI": 36, "XXXVII": 37, "XXXVIII": 38, "XXXIX": 39,
    "XL": 40, "XLI": 41, "XLII": 42, "XLIII": 43, "XLIV": 44, "XLV": 45, "XLVI": 46, "XLVII": 47, "XLVIII": 48, "XLIX": 49,
    "L": 50, "LI": 51, "LII": 52, "LIII": 53, "LIV": 54, "LV": 55, "LVI": 56, "LVII": 57, "LVIII": 58, "LIX": 59,
    "LX": 60, "LXI": 61, "LXII": 62, "LXIII": 63, "LXIV": 64, "LXV": 65, "LXVI": 66, "LXVII": 67, "LXVIII": 68, "LXIX": 69,
    "LXX": 70, "LXXI": 71, "LXXII": 72, "LXXIII": 73, "LXXIV": 74, "LXXV": 75, "LXXVI": 76, "LXXVII": 77, "LXXVIII": 78, "LXXIX": 79,
    "LXXX": 80, "LXXXI": 81, "LXXXII": 82, "LXXXIII": 83, "LXXXIV": 84, "LXXXV": 85, "LXXXVI": 86, "LXXXVII": 87, "LXXXVIII": 88, "LXXXIX": 89,
    "XC": 90, "XCI": 91, "XCII": 92, "XCIII": 93, "XCIV": 94, "XCV": 95, "XCVI": 96, "XCVII": 97, "XCVIII": 98, "XCIX": 99,
}


class Solution:
    def romanToInt(self, s: str, _mc=_MC, _xi=_XI, _len=len) -> int:
        low = s.lstrip("MCD")
        return _mc[s[:-_len(low)]] + _xi[low] if low else _mc[s]
