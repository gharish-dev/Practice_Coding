class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)
        ans = 0

        for i in range(n):
            maximum = float('-inf')
            minimum = float('inf')

            for j in range(i, n):
                minimum = min(minimum, nums[j])
                maximum = max(maximum, nums[j])

                diff = maximum - minimum
                ans += diff

        return ans