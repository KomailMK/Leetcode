from bisect import bisect_right

_BITS = tuple(1 << i for i in range(41))
_FULL = tuple((1 << (i + 1)) - 1 for i in range(41))


def _dfs(
    i: int,
    rem: int,
    nums: list[int],
    r2: list[int],
    cand_mask: int,
    path: list[int],
    path_append,
    path_pop,
    ans_append,
    _bits=_BITS,
) -> None:
    b_rem = _bits[rem]
    while (m := r2[i]) & b_rem:
        c = nums[i]
        nxt = rem - c
        b_nxt = _bits[nxt]
        if cand_mask & b_nxt:
            ans_append(path + [c, nxt])
        if m & b_nxt:
            path_append(c)
            _dfs(
                i,
                nxt,
                nums,
                r2,
                cand_mask,
                path,
                path_append,
                path_pop,
                ans_append,
            )
            path_pop()
        i += 1


class Solution:
    def combinationSum(
        self,
        candidates: list[int],
        target: int,
        _bits=_BITS,
        _full=_FULL,
        _bisect_right=bisect_right,
        _dfs=_dfs,
    ) -> list[list[int]]:
        ans = []
        ans_append = ans.append

        nums = [c for c in candidates if c < target]
        if len(nums) != len(candidates) and target in candidates:
            ans_append([target])
        if not nums:
            return ans

        nums.sort()
        c0 = nums[0]
        if c0 + c0 > target:
            return ans

        limit = target - c0
        if nums[-1] > limit:
            del nums[_bisect_right(nums, limit) :]

        n = len(nums)
        if n == 1:
            if not target % c0:
                ans_append([c0] * (target // c0))
            return ans

        if n == 2:
            if not target % c0:
                ans_append([c0] * (target // c0))
            c1 = nums[1]
            rem = target - c1
            k1 = 1
            while rem > 0:
                if not rem % c0:
                    ans_append([c0] * (rem // c0) + [c1] * k1)
                rem -= c1
                k1 += 1
            if not rem:
                ans_append([c1] * k1)
            return ans

        # Suffix reachability: r2[i] = sums formable by >= 2 elements from nums[i:]
        half_t = target >> 1
        r1 = 1
        cand_mask = 0
        i = n - 1
        while nums[i] > half_t:
            b = _bits[nums[i]]
            cand_mask |= b
            r1 |= b
            i -= 1

        full = _full[target]
        r2 = [0] * (i + 2)
        r2_mask = 0
        while i >= 0:
            c = nums[i]
            cand_mask |= _bits[c]
            s = c
            while s <= target:
                r1 |= (r1 << s) & full
                s <<= 1
            r2_mask |= ((r1 ^ 1) << c) & full
            r2[i] = r2_mask
            i -= 1

        b_t = _bits[target]
        i = 0
        while (m := r2[i]) & b_t:
            c = nums[i]
            nxt = target - c
            b_nxt = _bits[nxt]
            if cand_mask & b_nxt:
                ans_append([c, nxt])
            if m & b_nxt:
                path = [c]
                _dfs(
                    i,
                    nxt,
                    nums,
                    r2,
                    cand_mask,
                    path,
                    path.append,
                    path.pop,
                    ans_append,
                )
            i += 1

        return ans
