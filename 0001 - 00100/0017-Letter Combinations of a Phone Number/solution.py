from itertools import product

_KEYPAD = {
    "2": "abc",
    "3": "def",
    "4": "ghi",
    "5": "jkl",
    "6": "mno",
    "7": "pqrs",
    "8": "tuv",
    "9": "wxyz",
}


class Solution:
    def letterCombinations(
        self,
        digits: str,
        _get=_KEYPAD.__getitem__,
        _product=product,
        _join="".join,
        _map=map,
        _list=list,
    ) -> List[str]:
        if not digits:
            return []
        return _list(_map(_join, _product(*_map(_get, digits))))
