class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        h = []
        for stone in stones:
            heapq.heappush(h, -stone)
        while len(h) > 1:
            x = heapq.heappop(h)
            y = heapq.heappop(h)
            if x > y:
                heapq.heappush(h, y - x)
            elif y > x:
                heapq.heappush(h, x - y)

        return 0 if not h else -h[0]