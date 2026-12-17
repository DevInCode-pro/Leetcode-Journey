class Solution {
public:
    bool threeFibonacciSum(int n) {
        vector<long long> fib = {0, 1};
        while (fib.back() < 1000000000) {
            long long next_term = fib[fib.size() - 1] + fib[fib.size() - 2];
            fib.push_back(next_term);
        }
        bool answer = false;
        for (size_t t = 0; t + 2 < fib.size(); ++t) {
            if (n == 0 || n == 1) {
                answer = false;
            }
            if (fib[t] + fib[t + 1] + fib[t + 2] == n) {
                answer = true;
                break;
            } else {
                answer = false;
            }
        }
        return answer;
    }
};
