class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        
        for i in range(len(prices)):
            m = max(prices[i:])
            if prices[i] < m:
                profit = max(profit, m - prices[i])
        return profit