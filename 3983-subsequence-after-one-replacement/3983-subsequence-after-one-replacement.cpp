class Solution {
public:
    bool canMakeSubsequence(string s, string t) {
        int n = s.size(), m = t.size();

        if (n > m + 1) return false;

        vector<int> pre(n), suf(n);

        int j = 0;
        for (int i = 0; i < n; i++) {
            while (j < m && t[j] != s[i]) j++;
            pre[i] = (j == m ? m : j);
            if (j < m) j++;
        }

        if (pre[n - 1] != m) return true;

        j = m - 1;
        for (int i = n - 1; i >= 0; i--) {
            while (j >= 0 && t[j] != s[i]) j--;
            suf[i] = (j == -1 ? -1 : j);
            if (j >= 0) j--;
        }

        for (int i = 0; i < n; i++) {
            int L = (i == 0 ? -1 : pre[i - 1]);
            int R = (i == n - 1 ? m : suf[i + 1]);

            if (L != m && R != -1 && L + 1 < R)
                return true;
        }

        return false;
    }
};