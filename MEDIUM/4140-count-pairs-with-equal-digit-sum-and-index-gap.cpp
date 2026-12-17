class Solution {
public:
    long long countPairs(vector<int>& nums, int d) {
        long long ans = 0;
        int cnt[85] = {};
        auto sum = [](int x) {
            int s = 0;
            for (; x; x /= 10) {
                s += x % 10;
            }
            return s;
        };
        for (size_t j = static_cast<size_t>(d); j < nums.size(); ++j) {
            cnt[sum(nums[j - d])]++;
            ans += cnt[sum(nums[j])];
        }
        return ans;
    }
};
