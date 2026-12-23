class Solution:
    def sumDivisibleByK(self, nums: List[int], k: int) -> int:
        d={}
        for i in nums:
            if i not in d:
                d[i]=1
            else:
                d[i]+=1
        value=0
        for key in d.keys():
            if d[key]%k==0:
                value+=key*d[key]
        return value
        