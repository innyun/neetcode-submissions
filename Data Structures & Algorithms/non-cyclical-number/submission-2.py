class Solution:
    def isHappy(self, n: int) -> bool:
        seen = set()
        while n != 1:
            seen.add(n)
            t = n
            ne = 0
            while t:
                ne += (t % 10) ** 2
                t //= 10
            n = ne
            if n in seen:
                return False
        return True