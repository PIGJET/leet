class Solution(object):
    def maxProfit(self, prices):
        left = 0
        right = 0 
        ans = float('-inf')
        for i in range(len(prices)):
            if prices[i] < prices[left]:
                left = i
            right += 1 
            profit = prices[i] - prices[left]
            ans = max(ans, profit)
        return ans

