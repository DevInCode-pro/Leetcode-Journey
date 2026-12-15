class Solution {
public:
    int minRotations(string s) {
        int pointer = 0;
        int counter = 0;
        
        for(int i=0;i<s.size();i++){
            int target = s[i]-'0';
            int normal=(target-pointer+10)%10;
            int anti_normal=(pointer-target+10)%10;
            pointer = target;
        if ( normal >  anti_normal)
            counter=counter+anti_normal;
            
            
        else 
            counter=counter+normal;
        }    
            
        return counter;  
        
            
            }
};
    
    
    
        
        
    