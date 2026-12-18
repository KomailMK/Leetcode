from bisect import bisect_left, bisect_right
from collections import Counter


class Solution:
    def threeSum(
        self,
        nums: List[int],
        _Counter=Counter,
        _bisect_left=bisect_left,
        _bisect_right=bisect_right,
        _from_bytes=int.from_bytes,
        _bytearray=bytearray,
    ) -> List[List[int]]:
        counts = _Counter(nums)
        res = []
        append = res.append

        neg = []  # stores positive magnitudes of negative values
        pos = []
        neg_append = neg.append
        pos_append = pos.append

        for x, c in counts.items():
            if x < 0:
                ax = -x
                neg_append(ax)
                if c >= 2 and (ax << 1) in counts:
                    append([x, x, ax << 1])
            elif x > 0:
                pos_append(x)
                if c >= 2 and -(x << 1) in counts:
                    append([-(x << 1), x, x])
            elif c >= 3:
                append([0, 0, 0])

        if not neg or not pos:
            return res

        neg.sort()
        pos.sort()

        # [-x, 0, x] via C-level set intersection
        if 0 in counts:
            common = (
                set(neg).intersection(pos)
                if len(neg) <= len(pos)
                else set(pos).intersection(neg)
            )
            for x in common:
                append([-x, 0, x])

        # 1 negative + 2 distinct positives: -t + a + b == 0 (a < b)
        if len(pos) >= 2:
            t_lo = _bisect_left(neg, pos[0] + pos[1])
            t_hi = _bisect_right(neg, pos[-2] + pos[-1])
            if t_lo < t_hi:
                p_end = _bisect_right(pos, neg[t_hi - 1] - pos[0])
                t_hi = _bisect_right(neg, pos[p_end - 2] + pos[p_end - 1], t_lo, t_hi)
                if t_lo < t_hi:
                    M = pos[p_end - 1]
                    if t_hi - t_lo >= 16 and p_end >= 32 and M <= p_end * 400:
                        size = (M >> 3) + 1
                        ba = _bytearray(size)
                        rba = _bytearray(size)
                        for x in pos[:p_end]:
                            ba[x >> 3] |= 1 << (x & 7)
                            rx = M - x
                            rba[rx >> 3] |= 1 << (rx & 7)
                        mask = _from_bytes(ba, "little")
                        rev_mask = _from_bytes(rba, "little")
                        for t in neg[t_lo:t_hi]:
                            base = (t >> 1) + 1
                            m = (mask >> base) & (rev_mask >> (M - t + base))
                            if m:
                                b_off = base - 1
                                nt = -t
                                while m:
                                    lsb = m & -m
                                    b = b_off + lsb.bit_length()
                                    append([nt, t - b, b])
                                    m -= lsb
                    else:
                        pos_set = set(pos[:p_end])
                        for t in neg[t_lo:t_hi]:
                            lo = _bisect_left(pos, t - M, 0, p_end)
                            hi = _bisect_left(pos, (t + 1) >> 1, lo, p_end)
                            nt = -t
                            for p1 in pos[lo:hi]:
                                if t - p1 in pos_set:
                                    append([nt, p1, t - p1])

        # 2 distinct negatives + 1 positive: -b + (b - t) + t == 0 (t - b < b)
        if len(neg) >= 2:
            t_lo = _bisect_left(pos, neg[0] + neg[1])
            t_hi = _bisect_right(pos, neg[-2] + neg[-1])
            if t_lo < t_hi:
                n_end = _bisect_right(neg, pos[t_hi - 1] - neg[0])
                t_hi = _bisect_right(pos, neg[n_end - 2] + neg[n_end - 1], t_lo, t_hi)
                if t_lo < t_hi:
                    M = neg[n_end - 1]
                    if t_hi - t_lo >= 16 and n_end >= 32 and M <= n_end * 400:
                        size = (M >> 3) + 1
                        ba = _bytearray(size)
                        rba = _bytearray(size)
                        for x in neg[:n_end]:
                            ba[x >> 3] |= 1 << (x & 7)
                            rx = M - x
                            rba[rx >> 3] |= 1 << (rx & 7)
                        mask = _from_bytes(ba, "little")
                        rev_mask = _from_bytes(rba, "little")
                        for t in pos[t_lo:t_hi]:
                            base = (t >> 1) + 1
                            m = (mask >> base) & (rev_mask >> (M - t + base))
                            if m:
                                b_off = base - 1
                                while m:
                                    lsb = m & -m
                                    b = b_off + lsb.bit_length()
                                    append([-b, b - t, t])
                                    m -= lsb
                    else:
                        neg_set = set(neg[:n_end])
                        for t in pos[t_lo:t_hi]:
                            lo = _bisect_left(neg, t - M, 0, n_end)
                            hi = _bisect_left(neg, (t + 1) >> 1, lo, n_end)
                            for n1 in neg[lo:hi]:
                                if t - n1 in neg_set:
                                    append([n1 - t, -n1, t])

        return res
