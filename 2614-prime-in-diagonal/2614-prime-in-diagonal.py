from math import sqrt
def isprime(num):
    if num < 2:
        return False
    for i in range(2,int(sqrt(num))+1):
        if num%i==0:
            return False
    return True
class Solution:
    def diagonalPrime(self, nums: List[List[int]]) -> int:
        largest=0
        for i in range(len(nums)):
            if isprime(nums[i][i]):
                if nums[i][i]>largest:
                    largest=nums[i][i]
            if isprime(nums[i][len(nums)-1-i]):
                if nums[i][len(nums)-1-i]>largest:
                    largest=nums[i][len(nums)-i-1]
        return largest    

        