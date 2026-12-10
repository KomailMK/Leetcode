class Solution {
public:
    bool isMatch(const string& s, const string& p) {
        const int m = s.size();
        const int n = p.size();

        // posMask[c] has bit i set iff s[i] == 'a' + c
        uint32_t posMask[26] = {};
        for (int i = 0; i < m; ++i) {
            posMask[s[i] - 'a'] |= (1u << i);
        }
        const uint32_t allMask = (1u << m) - 1;

        // Bit i in dp is 1 iff s[0..i-1] matches the processed prefix of p
        uint32_t dp = 1u;

        for (int j = 0; j < n && dp; ) {
            const uint32_t mask = (p[j] == '.') ? allMask : posMask[p[j] - 'a'];

            if (j + 1 < n && p[j + 1] == '*') {
                // Propagate matches across contiguous runs of matching characters
                dp |= ((dp & mask) + mask) ^ mask;
                j += 2;
            } else {
                // Advance every active state whose current character matches
                dp = (dp & mask) << 1;
                j += 1;
            }
        }

        return (dp >> m) & 1u;
    }
};
