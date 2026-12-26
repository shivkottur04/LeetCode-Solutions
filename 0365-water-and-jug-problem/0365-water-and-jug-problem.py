def gcd(a,b):
    while b!=0:
        a,b=b,a%b
    return abs(a)
class Solution:
    def canMeasureWater(self, x: int, y: int, target: int) -> bool:
        if target>x+y:
            return False
        if target % gcd(x,y)==0:
            return True
        else:
            return False
        