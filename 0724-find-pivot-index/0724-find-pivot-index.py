class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        leftsum=0
        total=sum(nums)
        rightsum=0
        n=len(nums)

        for i in range(n):
           rightsum=total-leftsum-nums[i]
           if(leftsum==rightsum):
              return i
           leftsum+=nums[i]

        return -1