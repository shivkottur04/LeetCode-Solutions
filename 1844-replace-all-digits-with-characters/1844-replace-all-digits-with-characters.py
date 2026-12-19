def shift(c,x):
        c=ord(c)
        c+=x
        return chr(c)
class Solution:
    
    def replaceDigits(self, s: str) -> str:
        s=list(s)
        i=0
        while i+1<len(s):
            s[i+1]=shift(s[i],int(s[i+1]))
            i+=2
        return "".join(s)
            