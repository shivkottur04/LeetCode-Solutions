class Solution:
    def maximumSubarraySum(self, nums: list[int], k: int) -> int:
        total=sum(nums[:k])
        maximum=0
        freq={}
        for key in nums[:k]:
            freq[key]=freq.get(key,0)+1
        if len(freq)==k:
            if total>maximum:
                maximum=total
        for i in range(k,len(nums)):
            total+=nums[i]-nums[i-k]
            freq[nums[i]]=freq.get(nums[i],0)+1
            freq[nums[i-k]]-=1
            if freq[nums[i-k]]==0:
                del freq[nums[i-k]]
            if len(freq)==k:
                if total>maximum:
                    maximum=total
        return maximum
                
            
        