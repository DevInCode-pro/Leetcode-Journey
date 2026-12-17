class Solution:
    def maxPrimeSubset(self, n: int, s: int) -> list[int]:
        if n < 2 or s < 2:
            return []
        
        limit = min(n, s)
        is_prime = [True] * (limit + 1)
        is_prime[0] = is_prime[1] = False
        for i in range(2, int(limit**0.5) + 1):
            if is_prime[i]:
                for j in range(i * i, limit + 1, i):
                    is_prime[j] = False
        primes = [i for i, p in enumerate(is_prime) if p]
        
        dp = [None] * (s + 1)
        dp[0] = ()
        
        for p in primes:
            for curr_sum in range(s, p - 1, -1):
                if dp[curr_sum - p] is not None:
                    candidate = dp[curr_sum - p] + (p,)
                    if dp[curr_sum] is None or (len(candidate), candidate) < (len(dp[curr_sum]), dp[curr_sum]):
                        dp[curr_sum] = candidate
                        
        for target in range(s, 1, -1):
            if dp[target] is not None:
                return list(dp[target])
                
        return []
