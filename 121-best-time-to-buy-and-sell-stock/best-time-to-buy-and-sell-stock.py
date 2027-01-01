class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        start=prices[0]
        maxi=0
        
        n=len(prices)
        for i in range(1,n):
            if prices[i]-start>maxi:
                maxi=prices[i]-start
            elif start>prices[i]:
                start=prices[i]
        return maxi
            

        