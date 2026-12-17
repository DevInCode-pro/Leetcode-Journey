class Solution:
    def kthFactor(self, n: int, k: int) -> int:
        factors = []
        sqrt_n = int(n**0.5)
        for i in range(1, sqrt_n + 1):
            if n % i == 0:
                factors.append(i)
                if n // i != i:
                    factors.append(n // i)
        factors.sort()
        if len(factors) >= k:
            return factors[k - 1]
        return -1
