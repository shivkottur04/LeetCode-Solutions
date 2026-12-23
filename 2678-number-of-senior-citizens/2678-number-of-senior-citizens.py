class Solution:
    def countSeniors(self, details: List[str]) -> int:
        count=0
        for i in details:
            num="".join(i[11:13])
            num=int(num)
            if num>60:
                count+=1
        return count
        