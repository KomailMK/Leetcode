class Solution:
    def isValidSudoku(
        self,
        board: list[list[str]],
        _len=len,
        _zip=zip,
        _need=(9, 9, 8, 7, 6, 5, 4, 3),
    ) -> bool:
        r0, r1, r2, r3, r4, r5, r6, r7, r8 = board

        k0 = r0.count(".")
        if k0 < 8 and _len({*r0}) != _need[k0]:
            return False
        k1 = r1.count(".")
        if k1 < 8 and _len({*r1}) != _need[k1]:
            return False
        k2 = r2.count(".")
        if k2 < 8 and _len({*r2}) != _need[k2]:
            return False
        k3 = r3.count(".")
        if k3 < 8 and _len({*r3}) != _need[k3]:
            return False
        k4 = r4.count(".")
        if k4 < 8 and _len({*r4}) != _need[k4]:
            return False
        k5 = r5.count(".")
        if k5 < 8 and _len({*r5}) != _need[k5]:
            return False
        k6 = r6.count(".")
        if k6 < 8 and _len({*r6}) != _need[k6]:
            return False
        k7 = r7.count(".")
        if k7 < 8 and _len({*r7}) != _need[k7]:
            return False
        k8 = r8.count(".")
        if k8 < 8 and _len({*r8}) != _need[k8]:
            return False

        n0 = (k0 < 9) + (k1 < 9) + (k2 < 9)
        n1 = (k3 < 9) + (k4 < 9) + (k5 < 9)
        n2 = (k6 < 9) + (k7 < 9) + (k8 < 9)
        if n0 + n1 + n2 < 2:
            return True

        for c in _zip(r0, r1, r2, r3, r4, r5, r6, r7, r8):
            k = c.count(".")
            if k < 8 and _len({*c}) != _need[k]:
                return False

        if n0 > 1:
            a0, a1, a2, a3, a4, a5, a6, a7, a8 = r0
            b0, b1, b2, b3, b4, b5, b6, b7, b8 = r1
            c0, c1, c2, c3, c4, c5, c6, c7, c8 = r2
            g = (a0, a1, a2, b0, b1, b2, c0, c1, c2)
            k = g.count(".")
            if k < 8 and _len({*g}) != _need[k]:
                return False
            g = (a3, a4, a5, b3, b4, b5, c3, c4, c5)
            k = g.count(".")
            if k < 8 and _len({*g}) != _need[k]:
                return False
            g = (a6, a7, a8, b6, b7, b8, c6, c7, c8)
            k = g.count(".")
            if k < 8 and _len({*g}) != _need[k]:
                return False

        if n1 > 1:
            a0, a1, a2, a3, a4, a5, a6, a7, a8 = r3
            b0, b1, b2, b3, b4, b5, b6, b7, b8 = r4
            c0, c1, c2, c3, c4, c5, c6, c7, c8 = r5
            g = (a0, a1, a2, b0, b1, b2, c0, c1, c2)
            k = g.count(".")
            if k < 8 and _len({*g}) != _need[k]:
                return False
            g = (a3, a4, a5, b3, b4, b5, c3, c4, c5)
            k = g.count(".")
            if k < 8 and _len({*g}) != _need[k]:
                return False
            g = (a6, a7, a8, b6, b7, b8, c6, c7, c8)
            k = g.count(".")
            if k < 8 and _len({*g}) != _need[k]:
                return False

        if n2 > 1:
            a0, a1, a2, a3, a4, a5, a6, a7, a8 = r6
            b0, b1, b2, b3, b4, b5, b6, b7, b8 = r7
            c0, c1, c2, c3, c4, c5, c6, c7, c8 = r8
            g = (a0, a1, a2, b0, b1, b2, c0, c1, c2)
            k = g.count(".")
            if k < 8 and _len({*g}) != _need[k]:
                return False
            g = (a3, a4, a5, b3, b4, b5, c3, c4, c5)
            k = g.count(".")
            if k < 8 and _len({*g}) != _need[k]:
                return False
            g = (a6, a7, a8, b6, b7, b8, c6, c7, c8)
            k = g.count(".")
            if k < 8 and _len({*g}) != _need[k]:
                return False
        return True