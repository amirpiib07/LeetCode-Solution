class Solution {
public:
    bool matchReplacement(string s, string sub, vector<vector<char>>& mappings) {
        unordered_map<char, unordered_set<char>> mpp;

        for(auto& x : mappings) {
            mpp[x[0]].insert(x[1]);
        }

        int i = 0, j = sub.size() - 1;

        while(j < s.size()) {
            int k = i, idx = 0;
            bool flag = true;

            while(k <= j) {
                if(s[k] == sub[idx]) {
                    idx++;
                    k++;
                } 
                else if(mpp[sub[idx]].count(s[k])) {
                    k++;
                    idx++;
                } 
                else {
                    flag = false;
                    break;
                }
            }

            if(flag) return true;

            i++;
            j++;
        }

        return false;
    }
};