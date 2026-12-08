class Solution {
public:
    int minimumAverageDifference(vector<int>& a) {
        int n = a.size();

        vector<long long> pre(n);
        pre[0] = a[0];

        for(int idx = 1; idx < n; ++idx)
            pre[idx] = pre[idx - 1] + a[idx];

        long long minAvg = LLONG_MAX;
        int out = -1;

        for(int idx = 0; idx < n; ++idx) {
            long long leftAvg = pre[idx] / (idx + 1);

            long long rightAvg = idx == n - 1 ? 0 :
                (pre[n - 1] - pre[idx]) / (n - idx - 1);

            long long diff = abs(leftAvg - rightAvg);

            if(minAvg > diff) {
                out = idx;
                minAvg = diff;
            }
        }

        return out;
    }
};