class Solution {
public:
    string longestPalindrome(string s) {
        const int n = s.size();
        if (n <= 1) return s;

        // Sentinel-padded buffer on the stack: "^#a#b#...#$"
        char t[2005];
        int p[2005];
        t[0] = '^';
        t[1] = '#';
        for (int i = 0; i < n; ++i) {
            t[2 * i + 2] = s[i];
            t[2 * i + 3] = '#';
        }
        const int m = 2 * n + 3;
        t[m - 1] = '$';

        int center = 0, right = 0;
        int bestCenter = 2, bestRadius = 1;

        for (int i = 1; i < m - 1; ++i) {
            int r = (i < right) ? min(right - i, p[2 * center - i]) : 0;
            while (t[i + 1 + r] == t[i - 1 - r]) {
                ++r;
            }
            p[i] = r;

            if (i + r > right) {
                center = i;
                right = i + r;
            }
            if (r > bestRadius) {
                bestRadius = r;
                bestCenter = i;
            }
        }

        return s.substr((bestCenter - bestRadius - 1) / 2, bestRadius);
    }
};
