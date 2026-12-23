class Solution:
    def maximumNumberOfStringPairs(self, words: List[str]) -> int:
        d={}
        for i in words:
            if "".join(sorted(i)) in d:
                d["".join(sorted(i))]+=1
            else:
                d["".join(sorted(i))]=1
        count=0
        for key in d.keys():
            if d[key]==2:
                count+=1
        return count

        