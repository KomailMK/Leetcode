class Solution:
    def jump(
        self,
        nums: list[int],
        _max=max,
        _len=len,
        _range=range,
    ) -> int:
        end = _len(nums) - 1
        if not end:
            return 0

        r = nums[0]
        if r >= end:
            return 1

        if end <= 64:
            jumps = 1
            l = 1
            while True:
                best = r + nums[r]
                if best >= end:
                    return jumps + 1
                if l < r:
                    for i in _range(l, r):
                        reach = i + nums[i]
                        if reach > best:
                            best = reach
                            if best >= end:
                                return jumps + 1
                l = r + 1
                r = best
                jumps += 1

        last = nums.pop()
        M = _max(nums)
        nums.append(last)
        if M == 1:
            return end

        M1 = M - 1
        jumps = 1
        l = 1
        while True:
            v = nums[r]
            best = r + v
            if best >= end:
                return jumps + 1
            if l < r and v < M1:
                stop = best - M
                if stop < l:
                    stop = l - 1
                i = r - 1
                need = v + 1
                while i > stop:
                    if nums[i] > need:
                        need = nums[i]
                        best = i + need
                        if best >= end:
                            return jumps + 1
                        ns = best - M
                        if ns > stop:
                            stop = ns
                    i -= 1
                    need += 1
            l = r + 1
            r = best
            jumps += 1
