class Solution {
public:
    int maxLevel(int x, int fastRate, int slowRate, int t) {
        
        while (x < 100) {
            int req = (x < 70) ? fastRate : slowRate;
            if (t < req) break;
            t -= req;
            x++;
        }
        return x;
   
    }
};
