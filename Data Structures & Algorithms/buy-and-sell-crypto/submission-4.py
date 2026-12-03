class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        best = 0
        cheapest = float('inf')

        for i in range(len(prices)):
            cheapest = min(prices[i], cheapest)
            profit = prices[i] - cheapest
            best = max(best, profit)
        
        return best
            

        