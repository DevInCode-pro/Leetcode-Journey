class Solution:
    def countSuffix(self, nums: list[int], target: list[int]) -> list[int]:

        n = len(nums)
        m = len(target)
        if m < n:
            return []

        descending = [1] * m
        for j in range(1, m):
            if target[j - 1] >= target[j]:
                descending[j] = descending[j - 1] + 1

        # <--- REPLACED 'SAME' with Z-array to find matching prefix length in O(1)
        combined = nums + [-1] + target
        total = len(combined)
        z = [0] * total
        l = r = 0
        for idx in range(1, total):
            if idx <= r:
                z[idx] = min(r - idx + 1, z[idx - l])
            while idx + z[idx] < total and combined[z[idx]] == combined[idx + z[idx]]:
                z[idx] += 1
            if idx + z[idx] - 1 > r:
                l, r = idx, idx + z[idx] - 1

        frequent = [0] * 100001
        diffs = 0
        for x in nums:
            if frequent[x] == 0:
                diffs += 1
            frequent[x] += 1

        ans = [0] * (m - n + 1)
        for j in range(m):
            valueinput = target[j]
            if frequent[valueinput] == 0:
                diffs += 1
            frequent[valueinput] -= 1
            if frequent[valueinput] == 0:
                diffs -= 1

            if j >= n:
                valueoutput = target[j - n]
                if frequent[valueoutput] == 0:
                    diffs += 1
                frequent[valueoutput] += 1
                if frequent[valueoutput] == 0:
                    diffs -= 1

            if j >= n - 1 and diffs == 0:
                k = j - n + 1
                DIFFS = min(n - 1, z[n + 1 + k])       # <--- REPLACED inner 'for i' loop with O(1) lookup
                START = max(0, n - descending[j])
                if START <= DIFFS:
                    ans[k] = DIFFS - START + 1

        return ans
