class Solution:
    def findNonMinOrMax(self, nums: List[int]) -> int:
        if len(nums)<3:
            return -1
        minimum=min(nums)
        maximum=max(nums)
        for i in nums:
            if i != minimum and i != maximum:
                return i
        