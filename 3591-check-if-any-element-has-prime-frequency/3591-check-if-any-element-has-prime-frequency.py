def isprime(num):
    if num < 2:
        return False
    for i in range(2, int(sqrt(num))+1):
        if num % i == 0:
            return False
    return True
class Solution:
    def checkPrimeFrequency(self, nums: List[int]) -> bool:
        d={}
        for i in nums:
            if i in d:
                d[i]+=1
            else:
                d[i]=1
        for key in d.keys():
            if isprime(d[key]):
                return True
        return False
        