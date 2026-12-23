class Solution {
public:
    vector<vector<TreeNode*>> memo;

    vector<TreeNode*> backTrack(int n){
        vector<TreeNode*> result;

        if(n%2 == 0){
            return result;
        }
        else if(n == 1){
            TreeNode* root = new TreeNode();
            result.push_back(root);
            return result;
        }
        else if(memo[n].size() != 0){
            return memo[n];
        }
        else{
            for(int i=1;i<n;i++){
                vector<TreeNode*> l = backTrack(i);
                vector<TreeNode*> r = backTrack(n-i-1);

                for(int j=0;j<l.size();j++){
                    
                    for(int k=0;k<r.size();k++){

                        TreeNode* root = new TreeNode();
                        root->left = l[j];
                        root->right = r[k];

                        result.push_back(root);
                    }
                }

            }
            memo[n] = (result);
            return result;
        }
    }

    vector<TreeNode*> allPossibleFBT(int n) {
        memo.resize(n+1);

        return backTrack(n);
    }
};
