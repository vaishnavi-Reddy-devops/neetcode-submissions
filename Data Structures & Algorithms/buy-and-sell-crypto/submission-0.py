class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        left = 0
        right = len(prices)
        maxProfit = 0
        for right in range(1,len(prices)):
            if prices[right] > prices[left]:
                profit = prices[right] - prices[left]                
                maxProfit = max(maxProfit,profit)
            else:
                left = right
        return maxProfit
obj = Solution()
prices = [10,1,5,6,7,1]
maxProfit = obj.maxProfit(prices) 