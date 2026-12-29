_BITS = tuple(1 << i for i in range(31))
_FULL = tuple((1 << (i + 1)) - 1 for i in range(31))


def _dfs(
    i: int,
    rem: int,
    vals: list[int],
    cnts: list[int],
    r1: list[int],
    r2: list[int],
    path: list[int],
    path_append,
    path_pop,
    ans_append,
    _bits=_BITS,
) -> None:
    b_rem = _bits[rem]
    base = len(path)
    while r2[i] & b_rem:
        v = vals[i]
        k = cnts[i]
        i += 1
        r1_nxt = r1[i]
        if not r1_nxt:
            ans_append(path + [v] * (rem // v))
            break

        r2_nxt = r2[i]
        rem_t = rem - v
        b_nxt = _bits[rem_t]
        has_r1 = r1_nxt & b_nxt
        has_r2 = r2_nxt & b_nxt

        if k == 1 or rem_t < v:
            if has_r1:
                ans_append(path + [v, rem_t])
            if has_r2:
                path_append(v)
                _dfs(
                    i,
                    rem_t,
                    vals,
                    cnts,
                    r1,
                    r2,
                    path,
                    path_append,
                    path_pop,
                    ans_append,
                )
                path_pop()
        else:
            path_append(v)
            if has_r1:
                ans_append(path + [rem_t])
            if has_r2:
                _dfs(
                    i,
                    rem_t,
                    vals,
                    cnts,
                    r1,
                    r2,
                    path,
                    path_append,
                    path_pop,
                    ans_append,
                )

            t_rem = k - 1
            while True:
                path_append(v)
                rem_t -= v
                if not rem_t:
                    ans_append(path.copy())
                    break
                b_nxt = _bits[rem_t]
                if r1_nxt & b_nxt:
                    ans_append(path + [rem_t])
                if r2_nxt & b_nxt:
                    _dfs(
                        i,
                        rem_t,
                        vals,
                        cnts,
                        r1,
                        r2,
                        path,
                        path_append,
                        path_pop,
                        ans_append,
                    )
                t_rem -= 1
                if not t_rem or rem_t < v:
                    break
            del path[base:]


class Solution:
    def combinationSum2(
        self,
        candidates: list[int],
        target: int,
        _bits=_BITS,
        _full=_FULL,
        _dfs=_dfs,
    ) -> list[list[int]]:
        counts = [0] * 51
        for c in candidates:
            counts[c] += 1

        ans = []
        ans_append = ans.append
        if counts[target]:
            ans_append([target])

        half = target >> 1
        vals = []
        cnts = []
        vals_append = vals.append
        cnts_append = cnts.append
        total_s = 0
        t1 = target - 1

        for v in range(1, half + 1):
            cnt = counts[v]
            if cnt:
                max_c = t1 // v
                if cnt > max_c:
                    if not target % v:
                        ans_append([v] * (max_c + 1))
                    cnt = max_c
                vals_append(v)
                cnts_append(cnt)
                total_s += v * cnt

        if not vals:
            return ans

        v0 = vals[0]
        limit = target - v0
        large = [v for v in range(half + 1, limit + 1) if counts[v]]

        if total_s < target and not large:
            return ans

        do_small = total_s > target
        if total_s == target:
            combo = []
            combo_extend = combo.extend
            for v, k in zip(vals, cnts):
                combo_extend([v] * k)
            ans_append(combo)
            if not large:
                return ans

        m = len(vals)
        if m == 1:
            if large:
                max0 = v0 * cnts[0]
                for lv in large:
                    rem = target - lv
                    if rem <= max0 and not rem % v0:
                        ans_append([v0] * (rem // v0) + [lv])
            return ans

        if m == 2 and not large:
            v1 = vals[1]
            k0, k1 = cnts
            max0 = v0 * k0
            rem = target - v1
            for t1_cnt in range(1, k1 + 1):
                if rem <= max0 and not rem % v0:
                    ans_append([v0] * (rem // v0) + [v1] * t1_cnt)
                rem -= v1
            return ans

        max_bit = target if do_small else target - large[0]
        if v0 + v0 > max_bit:
            for lv in large:
                rem = target - lv
                if counts[rem]:
                    ans_append([rem, lv])
            return ans

        full = _full[max_bit]
        full_ge2 = full - _full[v0 + v0 - 1]
        r1 = [0] * (m + 1)
        r2 = [0] * (m + 1)
        r1_m = 0
        r2_m = 0

        for i in range(m - 1, -1, -1):
            v = vals[i]
            if v <= max_bit:
                if r2_m != full_ge2:
                    k = cnts[i]
                    r_ge1 = r1_m | r2_m
                    r2_m |= (r_ge1 << v) & full
                    if k > 1:
                        x = ((r_ge1 | 1) << (v << 1)) & full
                        rem_k = k - 2
                        p = 1
                        while rem_k and x:
                            take = p if p < rem_k else rem_k
                            x |= (x << (v * take)) & full
                            rem_k -= take
                            p <<= 1
                        r2_m |= x
                r1_m |= _bits[v]
            r1[i] = r1_m
            r2[i] = r2_m

        path = []
        path_append = path.append
        path_pop = path.pop

        if large:
            for lv in large:
                rem = target - lv
                b_rem = _bits[rem]
                if r1_m & b_rem:
                    ans_append([rem, lv])
                if r2_m & b_rem:
                    base = len(ans)
                    _dfs(
                        0,
                        rem,
                        vals,
                        cnts,
                        r1,
                        r2,
                        path,
                        path_append,
                        path_pop,
                        ans_append,
                    )
                    for j in range(base, len(ans)):
                        ans[j].append(lv)

        if do_small and (r2_m & _bits[target]):
            _dfs(
                0,
                target,
                vals,
                cnts,
                r1,
                r2,
                path,
                path_append,
                path_pop,
                ans_append,
            )

        return ans
