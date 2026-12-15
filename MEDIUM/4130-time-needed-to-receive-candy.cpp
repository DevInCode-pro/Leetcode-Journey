class Solution {
public:
    int candyDistribution(int numAdults, int numChildren) {
        int c=numChildren+1,t=0;
        while(c>0){
            c-=12-min(numAdults,4);
            numAdults=max(0,numAdults-4);
            if (c>0) t+=5;
            
        }
        return t;
        
        
    }
};