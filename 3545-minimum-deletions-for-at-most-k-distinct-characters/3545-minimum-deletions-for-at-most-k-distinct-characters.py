class Solution:
    def minDeletion(self, s: str, k: int) -> int:

        freq = {}

        for i in s:
            freq[i] = freq.get(i, 0) + 1

        n = len(freq)

        if n <= k:
            return 0

        arr = sorted(freq.values())

        ans = 0

        for i in range(n-k):
            ans += arr[i]

        return ans