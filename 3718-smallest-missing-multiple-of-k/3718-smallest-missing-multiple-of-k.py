class Solution:
    def missingMultiple(self, nums: List[int], k: int) -> int:
        largest=0
        for i in nums:
            if i%k==0 and i>largest:
                largest=i
        for i in range(k,largest+1,k):
            if i not in nums:
                return i
        return largest+k
        