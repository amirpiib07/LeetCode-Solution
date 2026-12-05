class Solution {
public:
    string resultingString(string s) {
        int n = s.size();
        stack<int> stk;

        for(int idx = 0; idx < n; ++idx) {
            if(stk.empty()) stk.push(idx);
            else {
                int j = stk.top();
                char ch = s[j];
                bool flag = false;

                if(((ch - 'a' + 1) % 26 == s[idx] - 'a') ||
                   ((s[idx] - 'a' + 1) % 26 == ch - 'a')) {
                    flag = true;
                    stk.pop();
                }

                if(!flag) stk.push(idx);
            }
        }

        string ans = "";

        while(!stk.empty()) {
            ans += s[stk.top()];
            stk.pop();
        }

        reverse(ans.begin(), ans.end());
        return ans;
    }
};