class Solution {
public:
    vector<string> assignUmbrella(vector<int>& rain) {
        int n=rain.size();
        int alice=0;
        int bob=0;
        vector<string>answer;
        for(int i=0;i<n;i++){
            bool alicen=(i<n-1 && rain[i]==1 &&rain[i+1]==1);
            bool bobn=(rain[i]==1);
            if(alicen && bobn){
                if(alice<=bob){
                    answer.push_back("Alice");
                    alice++;
                }else{
                    answer.push_back("Bob");
                    bob++;
                }
            }else if(alicen){
                answer.push_back("Alice");
                alice++;
            }else if (bobn){
                answer.push_back("Bob");
                bob++;
                
            }else{
                answer.push_back("None");
            }
            
        }
        return answer;
        
    }
};