class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # essentially two pointers but we have 2 dynamic pointers pointing 
        # to current min and max
        # we can iterate throughout the array to keep track
        # of the array's largest current profit and the smallest price as of
        # the latest
        # Note: since we're iterating from front to back we won't have the issue
        # with maximizing profit by choosing a larger number from a smaller index
        # and a smaller number with a greater index.
        min_price = 10000000000
        max_profit = 0

        for price in prices: 
            if price < min_price:
                min_price = price
            profit = price - min_price
            if profit > max_profit:
                max_profit = profit
        
        return max_profit