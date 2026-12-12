class Solution:
    def convert(self, s: str, numRows: int) -> str:
        n = len(s)
        if numRows == 1 or numRows >= n:
            return s
        if numRows == 2:
            return s[::2] + s[1::2]
        if numRows == 3:
            return s[::4] + s[1::2] + s[2::4]

        b = s.encode()
        out = bytearray(n)
        cycle = 2 * numRows - 2

        if cycle >= n:
            k = cycle - n + 1
            out[:k] = b[:k]
            out[k:n - 1:2] = b[k:numRows - 1]
            out[k + 1:n - 1:2] = b[:numRows - 1:-1]
            out[-1] = b[numRows - 1]
            return out.decode()

        top = b[::cycle]
        pos = len(top)
        out[:pos] = top

        for r in range(1, numRows - 1):
            down = b[r::cycle]
            up = b[cycle - r::cycle]
            end = pos + len(down) + len(up)
            out[pos:end:2] = down
            out[pos + 1:end:2] = up
            pos = end

        out[pos:] = b[numRows - 1::cycle]
        return out.decode()
