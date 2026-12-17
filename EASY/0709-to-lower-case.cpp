class Solution {
public:
    string toLowerCase(string s) {
        for (size_t i = 0; i < s.length(); ++i) {
            if (s[i] >= 'A' && s[i] <= 'Z') {
                s[i] = static_cast<char>(s[i] + 32);
            }
        }
        return s;
    }
};
