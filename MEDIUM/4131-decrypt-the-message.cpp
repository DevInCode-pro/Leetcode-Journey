class Solution {
public:
    string decryptMessage(string s) {
        stringstream ss(s);
        string tok,ans="";
        while(ss>>tok){
            int pos=tok.find('#');
            int k=stoi(tok.substr(pos+1))%26;
            for (int i=0; i<pos; i++){
                ans+='a'+(tok[i]-'a'-k+26)%26;
                
            }
            ans+=' ';
            
        }
        ans.pop_back();
        return ans;
        
    }
};