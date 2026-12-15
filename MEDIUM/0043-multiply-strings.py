class Solution:
    
    def multiply(self, a: str, b: str) -> str:
        if a == "0" or b == "0":
            return "0"
        n, m = len(a), len(b)
        res = [0] * (n + m)
        for i in range(n - 1, -1, -1):
            for j in range(m - 1, -1, -1):
                s = (ord(a[i]) - 48) * (ord(b[j]) - 48) + res[i + j + 1]
                res[i + j + 1] = s % 10
                res[i + j] += s // 10
        return "".join(map(str, res[res[0] == 0:]))
        