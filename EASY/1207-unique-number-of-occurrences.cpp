class Solution {
public:
    bool uniqueOccurrences(vector<int>& arr) {
        sort(arr.begin(), arr.end());
        vector<int> counts;
        for (size_t i = 0; i < arr.size(); ++i) {
            int cnt = 1;
            while (i + 1 < arr.size() && arr[i] == arr[i + 1]) {
                cnt++;
                i++;
            }
            counts.push_back(cnt);
        }
        sort(counts.begin(), counts.end());
        for (size_t i = 1; i < counts.size(); ++i) {
            if (counts[i] == counts[i - 1]) {
                return false;
            }
        }
        return true;
    }
};
