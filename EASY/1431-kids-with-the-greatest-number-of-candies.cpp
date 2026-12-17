class Solution {
public:
    vector<bool> kidsWithCandies(vector<int>& candies, int extraCandies) {
        int i;
        int n = candies.size();
        vector <bool> result(n);
        int max_val = candies[0];
        for (i=0;i<candies.size();i++){
            if (candies[i]>max_val){
            max_val = candies[i]; }
        }
        for (i=0;i<candies.size();i++){
            candies[i]=candies[i] + extraCandies;
            if (candies[i] >= max_val){
                result[i]= true;
            }else{
                result[i]= false;
            }
            
        }
        return result;
        
    } 
       
};