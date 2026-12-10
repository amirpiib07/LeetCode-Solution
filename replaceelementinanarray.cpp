class Solution {
public:
    vector<int> arrayChange(vector<int>& nums, vector<vector<int>>& operations) {
        
        unordered_map<int, int> m;
        
        int idx = 0;
        
        for(auto& num : nums) m[num] = idx++;
        
        for(auto& x : operations) if(m.find(x[0]) != m.end()) {
            int index = m[x[0]];
            m.erase(x[0]);
            m[x[1]] = index;
        }
        
        for(auto& [u, v] : m) nums[v] = u;
        
        return nums;
    }
};