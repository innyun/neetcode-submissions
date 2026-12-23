class Solution:
    def countBits(self, n: int) -> List[int]:
        if n == 0:
            return [0]
        if n == 1:
            return [0, 1]
        output = [0] * (n + 1)
        output[1] = 1
        c = 2

        while c <= n:
            for i in range(c):
                output[i + c] = output[i] + 1
                if i + c == n:
                    return output
            c *= 2
        
        return output
