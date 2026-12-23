class Solution:
    def buyChoco(self, prices: List[int], money: int) -> int:
        i=0
        j=len(prices)-1
        x=float('inf')
        while i != j:
            if(prices[i]+prices[j]<=money):
                if prices[i]+prices[j]<x:
                    x=prices[i]+prices[j]
            if prices[i]<prices[j]:
                j-=1
            else:
                i+=1
        return money-x if x!=float('inf') else money

        