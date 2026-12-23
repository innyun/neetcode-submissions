class Solution:
    def reverseBits(self, n: int) -> int:
        r = 0
        for _ in range(32):
            r |= n & 1
            r <<= 1
            n >>= 1
        r >>= 1
        print(bin(r))
        return r