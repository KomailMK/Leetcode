class Solution:
    _MAP = tuple(
        41 if i == 40 else 93 if i == 91 else 125 if i == 123 else 0
        for i in range(126)
    )

    def isValid(self, s: str, _map=_MAP) -> bool:
        if len(s) & 1:
            return False

        b = s.encode()
        if not _map[b[0]] or _map[b[-1]]:
            return False

        stack = [0]
        push = stack.append
        pop = stack.pop

        for c in b:
            close = _map[c]
            if close:
                push(close)
            elif pop() != c:
                return False

        return len(stack) == 1
