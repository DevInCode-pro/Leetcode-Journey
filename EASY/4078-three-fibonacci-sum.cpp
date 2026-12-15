class Solution {
public:
    bool threeFibonacciSum(int n) {
        vector <long long int> F={0,1};
        while (F.back()<1000000000){
            long long next_term = (long long) F[F.size()-1]+F[F.size()-2];
            F.push_back(next_term);
        }
        int t;
        bool answer;
        
        for (t=0;t+2<F.size();++t){
            if(n==0 || n==1){
                answer= false;
            }
            if (F[t]+F[t+1]+F[t+2]==n){
                answer = true;
                break;
                }
            else{
                answer = false;
            }
            
        }return answer;
        
    }
};