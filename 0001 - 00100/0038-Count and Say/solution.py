_TRANS = str.maketrans(
    {
        "1": "11",
        "2": "12",
        "3": "13",
        "a": "31",
        "b": "21",
        "d": "32",
        "e": "22",
        "h": "23",
    }
)


class Solution:
    def countAndSay(self, n: int, _trans=_TRANS) -> str:
        s = "1"
        for _ in range(n - 1):
            s = (
                s.replace("111", "a")
                .replace("11", "b")
                .replace("222", "d")
                .replace("22", "e")
                .replace("33", "h")
                .translate(_trans)
            )
        return s
