class Solution {
public:
    int calculateScore(string word, string chars, vector<int>& limits) {
        int ans=0;
        for(int i=0; i<chars.size();i++){
            int cnt=0;
            for(int j=0; j<word.size();j++){
                if(word[j]==chars[i]){
                    cnt++;
                }
            }
            ans+=min(cnt,limits[i]);
        }
        return ans;
        
    }
};
