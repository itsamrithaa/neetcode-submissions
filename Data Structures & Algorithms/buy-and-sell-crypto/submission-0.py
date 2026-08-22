class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l, r = 0, 1 # l: Buy, r: sell
        max_profit = 0

        while r < len(prices):
            # if profitable
            if prices[l] < prices[r]:
                profit = prices[r] - prices[l] # calculate profit
                max_profit = max(profit, max_profit)
            else:
                l = r
            r += 1
        return max_profit
