class Solution:
    def checkString(self, s: str) -> bool:
        if 'a' not in s:
            return True
        lst=list(s)
        if 'b' in lst:
            x=lst.index('b')
            if x>0 and 'a' not in lst[x:]:
                return True
            return False
        else:
            return True
        