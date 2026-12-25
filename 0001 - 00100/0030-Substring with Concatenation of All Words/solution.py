try:
    from _collections import _count_elements
except ImportError:
    def _count_elements(mapping, iterable):
        get = mapping.get
        for elem in iterable:
            mapping[elem] = get(elem, 0) + 1


class Solution:
    def findSubstring(
        self, s: str, words: list[str], _count=_count_elements
    ) -> list[int]:
        n = len(s)
        num_words = len(words)
        w_len = len(words[0])
        total_len = num_words * w_len
        if n < total_len:
            return []

        need = {}
        _count(need, words)
        max_start = n - total_len
        last_off = total_len - w_len

        # Fast path 1: exact length match
        if not max_start:
            got = {}
            if w_len == 1:
                _count(got, s)
            else:
                _count(got, [s[i : i + w_len] for i in range(0, n, w_len)])
            return [0] if got == need else []

        # Fast path 2: uniform single-character words (e.g. "a" * 10000, ["aa"] * 2500)
        if len(need) == 1:
            w = words[0]
            c = w[0]
            if w == c * w_len:
                cnt = s.count(c)
                if cnt < total_len:
                    return []
                if cnt == n:
                    return list(range(max_start + 1))
                target = w * num_words
                ans = []
                extend = ans.extend
                pos = s.find(target)
                while pos != -1:
                    end = pos + total_len
                    while end < n and s[end] == c:
                        end += 1
                    extend(range(pos, end - total_len + 1))
                    pos = s.find(target, end + 1)
                return ans

        # Fast path 3: periodic string collapse (s[k] == s[k + total_len])
        if (
            s[0] == s[total_len]
            and s[-1] == s[n - 1 - total_len]
            and s.startswith(s[total_len:])
        ):
            if w_len == 1:
                got = {}
                _count(got, s[:total_len])
                return list(range(max_start + 1)) if got == need else []
            ans = []
            extend = ans.extend
            for i in range(min(w_len, max_start + 1)):
                got = {}
                _count(got, [s[j : j + w_len] for j in range(i, i + total_len, w_len)])
                if got == need:
                    extend(range(i, max_start + 1, w_len))
            return ans

        # Fast path 4: single distinct multi-character word
        if len(need) == 1:
            w = words[0]
            target = w * num_words
            first = s.find(target)
            if first == -1:
                return []
            second = s.find(target, first + 1)
            if second == -1:
                return [first]
            if num_words == 1:
                ans = [first]
                append = ans.append
                pos = second
                while pos != -1:
                    append(pos)
                    pos = s.find(target, pos + 1)
                return ans

            last = s.rfind(target)
            max_r = last + last_off
            ans = []
            append = ans.append
            for i in range(w_len):
                r = first + (i - first) % w_len
                if r > last:
                    continue
                count = 0
                while r <= max_r:
                    if s[r : r + w_len] == w:
                        count += 1
                        if count >= num_words:
                            append(r - last_off)
                    else:
                        count = 0
                        if r + w_len > last:
                            break
                    r += w_len
            return ans

        # Fast path 5: single-character words (C-narrowed byte sliding window)
        if w_len == 1:
            min_start = 0
            for ch, cnt in need.items():
                if s.count(ch) < cnt:
                    return []
                lo = s.find(ch)
                if lo - last_off > min_start:
                    min_start = lo - last_off
                hi = s.rfind(ch)
                if hi < max_start:
                    max_start = hi
            if min_start > max_start:
                return []

            diff = [0] * 128
            non_zero = len(need)
            for ch, cnt in need.items():
                diff[ord(ch)] = cnt

            b = s[min_start : max_start + total_len].encode()
            for c in b[:num_words]:
                d = diff[c]
                if d == 1:
                    non_zero -= 1
                elif d == 0:
                    non_zero += 1
                diff[c] = d - 1

            ans = [min_start] if not non_zero else []
            append = ans.append
            i = min_start
            for out_c, in_c in zip(b, b[num_words:]):
                i += 1
                if out_c != in_c:
                    d = diff[in_c]
                    if d == 1:
                        non_zero -= 1
                    elif d == 0:
                        non_zero += 1
                    diff[in_c] = d - 1

                    d = diff[out_c]
                    if d == -1:
                        non_zero -= 1
                    elif d == 0:
                        non_zero += 1
                    diff[out_c] = d + 1
                if not non_zero:
                    append(i)
            return ans

        # General case: find/rfind bound narrowing + alignment lock + integer-ID window
        min_start = 0
        fixed_rem = -1
        u = len(need)
        if u <= 32:
            for w, cnt in need.items():
                lo = s.find(w)
                if lo == -1:
                    return []
                hi = s.rfind(w)
                if lo == hi:
                    if cnt > 1:
                        return []
                    rem = lo % w_len
                    if fixed_rem == -1:
                        fixed_rem = rem
                    elif fixed_rem != rem:
                        return []
                if lo - last_off > min_start:
                    min_start = lo - last_off
                if hi < max_start:
                    max_start = hi
            if min_start > max_start:
                return []

        wid_map = {}
        need_cnt = [0] * u
        for idx, (w, cnt) in enumerate(need.items()):
            wid_map[w] = idx
            need_cnt[idx] = cnt

        if fixed_rem != -1:
            l0 = min_start + (fixed_rem - min_start) % w_len
            starts = (l0,) if l0 <= max_start else ()
        else:
            starts = range(min_start, min(min_start + w_len, max_start + 1))

        max_r = max_start + last_off
        ans = []
        append = ans.append
        wid_get = wid_map.get
        seen = [0] * u
        q = []
        q_append = q.append

        for l in starts:
            while l <= max_start and s[l + last_off : l + total_len] not in wid_map:
                l += total_len
            if l > max_start:
                continue

            r = l
            l_idx = 0
            q.clear()
            while r <= max_r:
                wid = wid_get(s[r : r + w_len])
                if wid is None:
                    if l_idx < len(q):
                        for x in q[l_idx:]:
                            seen[x] = 0
                        q.clear()
                        l_idx = 0
                    l = r + w_len
                    while (
                        l <= max_start
                        and s[l + last_off : l + total_len] not in wid_map
                    ):
                        l += total_len
                    if l > max_start:
                        break
                    r = l
                else:
                    r += w_len
                    q_append(wid)
                    c = seen[wid] + 1
                    seen[wid] = c
                    if c > need_cnt[wid]:
                        old_l_idx = l_idx
                        while True:
                            lwid = q[l_idx]
                            l_idx += 1
                            if lwid == wid:
                                seen[wid] = c - 1
                                break
                            seen[lwid] -= 1
                        l += (l_idx - old_l_idx) * w_len
                        if l > max_start:
                            break
                    elif r - l == total_len:
                        append(l)
                        seen[q[l_idx]] -= 1
                        l_idx += 1
                        l += w_len
                        if l > max_start:
                            break
            if l_idx < len(q):
                for x in q[l_idx:]:
                    seen[x] = 0

        return ans
