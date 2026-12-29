_CHAR2BIT = {
    "1": 1,
    "2": 2,
    "3": 4,
    "4": 8,
    "5": 16,
    "6": 32,
    "7": 64,
    "8": 128,
    "9": 256,
}
_SHIFT2CHAR = {1 << (i + 9): str(i + 1) for i in range(9)}
_POPCNT = tuple(i.bit_count() for i in range(512))
_R81 = tuple(range(81))

_UNITS = (
    tuple(tuple(r * 9 + c for c in range(9)) for r in range(9))
    + tuple(tuple(r * 9 + c for r in range(9)) for c in range(9))
    + tuple(
        tuple((br + dr) * 9 + (bc + dc) for dr in range(3) for dc in range(3))
        for br in (0, 3, 6)
        for bc in (0, 3, 6)
    )
)

_PEERS = tuple(
    tuple(
        sorted(
            {
                q
                for q in range(81)
                if q != p
                and (
                    q // 9 == p // 9
                    or q % 9 == p % 9
                    or (q // 27 == p // 27 and (q % 9) // 3 == (p % 9) // 3)
                )
            }
        )
    )
    for p in range(81)
)


class Solution:
    def solveSudoku(
        self,
        board: list[list[str]],
        _c2b=_CHAR2BIT,
        _s2c=_SHIFT2CHAR,
        _popcnt=_POPCNT,
        _r81=_R81,
        _units=_UNITS,
        _peers=_PEERS,
        _map=map,
    ) -> None:
        cands = [511] * 81
        queue = []
        q_append = queue.append
        p = 0
        for row in board:
            for ch in row:
                if ch != ".":
                    cands[p] = _c2b[ch]
                    q_append(p)
                p += 1

        def solve(cands: list[int], rem: int, queue: list[int]) -> list[int] | None:
            q_pop = queue.pop
            q_append = queue.append

            while True:
                # 1. Incremental peer propagation (O(20) per placed cell, zero full-board scans)
                while queue:
                    p = q_pop()
                    bit = cands[p]
                    cands[p] = bit << 9
                    rem -= 1
                    for q in _peers[p]:
                        m = cands[q]
                        if m & bit:
                            m ^= bit
                            if not m:
                                return None
                            cands[q] = m
                            if not (m & (m - 1)):
                                q_append(q)

                if not rem:
                    return cands

                # 2. Unrolled 27-unit contradiction & hidden-single sweep (zero allocations)
                for unit in _units:
                    a, b, c, d, e, f, g, h, i = unit
                    m0 = cands[a]
                    m1 = cands[b]
                    t = m0 & m1
                    o = m0 | m1
                    m2 = cands[c]
                    t |= o & m2
                    o |= m2
                    m3 = cands[d]
                    t |= o & m3
                    o |= m3
                    m4 = cands[e]
                    t |= o & m4
                    o |= m4
                    m5 = cands[f]
                    t |= o & m5
                    o |= m5
                    m6 = cands[g]
                    t |= o & m6
                    o |= m6
                    m7 = cands[h]
                    t |= o & m7
                    o |= m7
                    m8 = cands[i]
                    t |= o & m8
                    o |= m8

                    u_rem = o & 511
                    if u_rem | (o >> 9) != 511:
                        return None
                    hs = u_rem ^ (t & 511)
                    if hs:
                        for p in unit:
                            m = cands[p]
                            v = m & hs
                            if v:
                                if v & (v - 1):
                                    return None
                                if m != v:
                                    cands[p] = v
                                    q_append(p)
                                hs ^= v
                                if not hs:
                                    break

                if queue:
                    continue

                # 3. MRV selection with immediate exit on bivalue cell (cnt == 2)
                best_cnt = 10
                best_p = -1
                for p in _r81:
                    m = cands[p]
                    if m < 512:
                        c = _popcnt[m]
                        if c == 2:
                            best_p = p
                            break
                        if c < best_cnt:
                            best_cnt = c
                            best_p = p

                # 4. Branch with C-level list.copy() & in-place tail reuse on last candidate
                m = cands[best_p]
                while True:
                    bit = m & -m
                    m ^= bit
                    if not m:
                        cands[best_p] = bit
                        q_append(best_p)
                        break
                    nxt = cands.copy()
                    nxt[best_p] = bit
                    res = solve(nxt, rem, [best_p])
                    if res is not None:
                        return res

        res = solve(cands, 81, queue)
        if res:
            get_ch = _s2c.__getitem__
            for r in range(9):
                base = r * 9
                board[r][:] = _map(get_ch, res[base : base + 9])