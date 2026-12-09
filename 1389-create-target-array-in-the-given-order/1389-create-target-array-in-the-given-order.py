class Solution:
    def createTargetArray(self, nums: list[int], index: list[int]) -> list[int]:
        l1=[]
        for i in range(len(nums)):
            l1.insert(index[i],nums[i])
        return l1