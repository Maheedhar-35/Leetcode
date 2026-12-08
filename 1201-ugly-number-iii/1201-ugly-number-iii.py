class Solution(object):
    def nthUglyNumber(self, n, a, b, c):
        """
        :type n: int
        :type a: int
        :type b: int
        :type c: int
        :rtype: int
        """
        def gcd(a, b):
            while b != 0:
                a, b = b, a % b
            return abs(a)


        def lcm(x, y):
              return (x * y) // gcd(x, y)

        ab = lcm(a, b)
        bc = lcm(b, c)
        ac = lcm(a, c)
        abc = lcm(ab, c)

        def count(x):
            return (
                (x // a)
                + (x // b)
                + (x // c)
                - (x // ab)
                - (x // bc)
                - (x // ac)
                + (x // abc)
            )

        low, high = 1, 2 * (10**9)

        while low < high:
            mid = low + (high - low) // 2
            if count(mid) < n:
                low = mid + 1
            else:
                high = mid

        return low