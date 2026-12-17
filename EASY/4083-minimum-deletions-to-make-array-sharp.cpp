class Solution {
public:
    int minDeletions(vector<int>& nums) {
        int deletions = 0;
        for (size_t i = 1; i < nums.size(); ++i) {
            if ((nums[i - 1] ^ nums[i]) == 0) {
                nums.erase(nums.begin() + static_cast<ptrdiff_t>(i));
                deletions++;
                i--;
            }
        }
        return deletions;
    }
};
