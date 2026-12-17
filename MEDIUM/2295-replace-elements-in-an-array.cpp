class Solution {
public:
    vector<int> arrayChange(vector<int>& nums, vector<vector<int>>& operations) {
        unordered_map<int, int> mapping;
        for (int i = static_cast<int>(operations.size()) - 1; i >= 0; --i) {
            const auto& op = operations[i];
            auto it = mapping.find(op[1]);
            int end_val = (it == mapping.end()) ? op[1] : it->second;
            mapping[op[0]] = end_val;
        }
        for (int& x : nums) {
            if (auto it = mapping.find(x); it != mapping.end()) {
                x = it->second;
            }
        }
        return nums;
    }
};
