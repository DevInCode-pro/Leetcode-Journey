class Solution {
public:
    long long countValidSubstrings(string s) {
        long long count = 0;
        int left = 0;
        int n = s.length();
        for (int right = 0; right<n;right++){
            if(right - left >=2 && s[right - 2] == 'a' && s[right - 1] == 'b' && s[right] == 'c'){
                left = right-1;
            }
            count+=(right-left+1);
        }
        return count;
        
    }
};