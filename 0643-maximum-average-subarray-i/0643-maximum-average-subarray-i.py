class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        total=sum(nums[:k])
        maximum=total
        for i in range(k,len(nums)):
            total+=nums[i]-nums[i-k]
            if total>maximum:
                maximum=total
        return maximum/k
        