from re import compile as _re_compile


def _match_at(s: str, seg: str, start: int, _len=len) -> bool:
    stripped = seg.lstrip("?")
    if not stripped:
        return True
    pos = start + _len(seg) - _len(stripped)
    core = stripped.rstrip("?")
    if "?" not in core:
        return s.startswith(core, pos)
    lc = _len(core)
    if s[pos] != core[0] or s[pos + lc - 1] != core[-1]:
        return False
    if lc == 3:
        return True
    for ch in core.split("?"):
        if ch:
            if not s.startswith(ch, pos):
                return False
            pos += _len(ch) + 1
        else:
            pos += 1
    return True


def _find_q(
    s: str,
    seg: str,
    lo: int,
    hi: int,
    _len=len,
    _re_compile=_re_compile,
) -> int:
    ls = _len(seg)
    if lo + ls > hi:
        return -1
    stripped = seg.lstrip("?")
    if not stripped:
        return lo + ls
    lead = ls - _len(stripped)
    core = stripped.rstrip("?")
    lc = _len(core)
    trail = _len(stripped) - lc
    min_pos = lo + lead
    max_end = hi - trail

    if "?" not in core:
        pos = s.find(core, min_pos, max_end)
        return -1 if pos < 0 else pos + lc + trail

    max_pos = max_end - lc
    a, _, rest = core.partition("?")
    rest2 = rest.lstrip("?")
    if "?" not in rest2:
        la = _len(a)
        lb = _len(rest2)
        off_b = lc - lb
        if la >= lb:
            end_a = max_pos + la
            pos = s.find(a, min_pos, end_a)
            while pos >= 0:
                if s.startswith(rest2, pos + off_b):
                    return pos + lc + trail
                pos = s.find(a, pos + 1, end_a)
            return -1
        pos = s.find(rest2, min_pos + off_b, max_end)
        while pos >= 0:
            if s.startswith(a, pos - off_b):
                return pos + lb + trail
            pos = s.find(rest2, pos + 1, max_end)
        return -1

    chunks = []
    chunks_append = chunks.append
    off = 0
    best_i = 0
    best_l = 0
    for ch in core.split("?"):
        if ch:
            lch = _len(ch)
            if lch > best_l:
                best_l = lch
                best_i = _len(chunks)
            chunks_append((off, ch, off + lch))
            off += lch + 1
        else:
            off += 1

    if best_i:
        chunks[0], chunks[best_i] = chunks[best_i], chunks[0]

    off0, ch0, pad0 = chunks[0]
    nxt = s.find(ch0, min_pos + off0, max_pos + pad0)
    if nxt < 0:
        return -1
    pos = nxt - off0
    k = _len(chunks)
    misses = 0

    while True:
        for idx in range(1, k):
            off, ch, pad = chunks[idx]
            if not s.startswith(ch, pos + off):
                nxt = s.find(ch, pos + off + 1, max_pos + pad)
                if nxt < 0:
                    return -1
                pos = nxt - off
                misses += 1
                if misses == 16 and max_pos - pos > 32:
                    m = _re_compile(core.replace("?", ".")).search(
                        s, pos, max_end
                    )
                    return -1 if m is None else m.end() + trail
                chunks[0], chunks[idx] = chunks[idx], chunks[0]
                break
        else:
            return pos + lc + trail


class Solution:
    def isMatch(
        self,
        s: str,
        p: str,
        _match_at=_match_at,
        _find_q=_find_q,
        _len=len,
    ) -> bool:
        first = p.find("*")
        if first < 0:
            if _len(s) != _len(p):
                return False
            if "?" not in p:
                return s == p
            return _match_at(s, p, 0)

        ls = _len(s)
        lp = _len(p)
        last = p.rfind("*")
        lt = lp - 1 - last
        hi = ls - lt
        if first > hi:
            return False

        if first:
            if first == 1:
                h0 = p[0]
                if h0 != "?" and s[0] != h0:
                    return False
            else:
                head = p[:first]
                if "?" in head:
                    if not _match_at(s, head, 0):
                        return False
                elif not s.startswith(head):
                    return False

        if lt:
            if lt == 1:
                t0 = p[-1]
                if t0 != "?" and s[-1] != t0:
                    return False
            else:
                tail = p[last + 1 :]
                if "?" in tail:
                    if not _match_at(s, tail, hi):
                        return False
                elif not s.endswith(tail):
                    return False

        if first == last:
            return True

        mid = p[first + 1 : last].strip("*")
        if not mid:
            return True

        if "*" not in mid:
            if "?" not in mid:
                return s.find(mid, first, hi) >= 0
            return _find_q(s, mid, first, hi) >= 0

        lo = first
        if _len(mid) > hi - lo and _len(mid) - mid.count("*") > hi - lo:
            return False

        if "?" not in mid:
            for seg in mid.split("*"):
                if seg:
                    pos = s.find(seg, lo, hi)
                    if pos < 0:
                        return False
                    lo = pos + _len(seg)
            return True

        for seg in mid.split("*"):
            if seg:
                if seg == "?":
                    lo += 1
                    if lo > hi:
                        return False
                elif "?" not in seg:
                    pos = s.find(seg, lo, hi)
                    if pos < 0:
                        return False
                    lo = pos + _len(seg)
                else:
                    lo = _find_q(s, seg, lo, hi)
                    if lo < 0:
                        return False
        return True
