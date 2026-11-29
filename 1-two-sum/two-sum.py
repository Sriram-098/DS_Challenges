class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        d={}
        ans=[]
        for i in range(len(nums)):
            if target-nums[i] in d:
                ans.append(d.get(target-nums[i]))
                ans.append(i)
            else:
                d[nums[i]]=i
        return ans
            

        