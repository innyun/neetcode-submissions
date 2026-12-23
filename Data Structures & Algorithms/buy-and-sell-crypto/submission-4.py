class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit = 0
        c = float('inf')
        
        for p in prices:
            c = min(c, p)
            max_profit = max(max_profit, p - c)

        return max_profit