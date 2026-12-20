from itertools import permutations
class Solution:
    def totalNumbers(self, digits: List[int]) -> int:
        num=""
        for i in digits:
            x=str(i)
            num+=x
        lst=list(permutations(num,3))
        count=0
        lst=list(set(lst))
        for i in lst:
            if i[0]=='0':
                continue
            i=int(i[-1])
            
            if i%2==0:
                count+=1
        return count
        