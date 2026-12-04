class Solution {
public:
    int firstMatchingIndex(string s) {
        
       int n = s.size();
       for(int idx = 0; idx <= n / 2; ++idx) if(s[idx] == s[n - idx - 1]) return idx;
       
       return -1;
    }
};