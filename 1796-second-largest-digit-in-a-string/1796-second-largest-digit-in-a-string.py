class Solution:
    def secondHighest(self, s: str) -> int:
        lst=[]
        for i in s:
            if i.isdigit():
                lst.append(int(i))
        lst=list(set(lst))
        lst.sort()
        if len(lst)>1:
            return lst[-2]
        else:
            return -1

        
    