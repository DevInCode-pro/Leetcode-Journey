class Solution {
public:
    bool canRemoveAll(vector<int>& types, vector<int>& colors, vector<int>& groupSize) {
        int n = types.size();

        vector<int> type(n);
        vector<int> color(n);
        vector<int> count(n);

        int top = -1;

        for (int i = 0; i < n; i++) {
            int t = types[i];
            int c = colors[i];

            if (top >= 0 && type[top] == t && color[top] == c) {
                count[top]++;
            } else {
                top++;
                type[top] = t;
                color[top] = c;
                count[top] = 1;
            }

            if (count[top] == groupSize[t]) {
                top--;
            }
        }

        return top == -1;
        
    }
};