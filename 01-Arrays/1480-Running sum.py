class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        # total=0
        # res=[]
        # for num in nums:
        #     total+=num
        #     res.append(total)
        # return res

        for i in range(1,len(nums)):
            nums[i]=nums[i]+nums[i-1]
        return nums
