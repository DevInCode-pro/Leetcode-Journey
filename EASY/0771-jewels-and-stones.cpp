class Solution {
public:
    int numJewelsInStones(string jewels, string stones) {
        int num = 0;
        for (size_t i = 0; i < jewels.size(); ++i) {
            num += static_cast<int>(count(stones.begin(), stones.end(), jewels[i]));
        }
        return num;
    }
};
