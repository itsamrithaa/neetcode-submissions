class Solution:
    def maxProfit(self, prices: List[int]) -> int:
       l, r  = 0, 1
       max_profit = 0

       while r < len(prices):
        # profitable find
        if prices[l] < prices[r]: 
            # calculate profit
            profit = prices[r] - prices[l]
            max_profit = max(max_profit, profit)
        else:
            l = r # move slider all the way to the right 
        r += 1 # move right pointer by one
       return max_profit