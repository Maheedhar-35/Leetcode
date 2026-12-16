class Solution(object):
    def canMeasureWater(self, x, y, target):
        """
        :type x: int
        :type y: int
        :type target: int
        :rtype: bool
        """
        def gcd(a,b):
            if b==0:
                return a
            return gcd(b, a % b)

        if x==target or y== target or x+y==target or abs(x-y)==target:
            return True
        elif x+y<target:
            return False
        elif target%gcd(x,y)==0:
            return True 
        else:
            return False