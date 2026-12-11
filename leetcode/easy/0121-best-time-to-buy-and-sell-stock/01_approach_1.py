"""
Platform   : LeetCode
Problem    : 121. Best Time to Buy and Sell Stock
Link       : https://leetcode.com/problems/best-time-to-buy-and-sell-stock/
Difficulty : Easy
Topics     : Array, Dynamic Programming
Approach   : Approach 1
Runtime    : 32 ms (Beats 88.24%)
Memory     : 19.1 MB (Beats 39.37%)
Submission : #2214526425 (2026-12-11)
"""


class Solution(object):
    def maxProfit(self, prices):
        """
        :type prices: List[int]
        :rtype: int
        """
        buy = 10000
        sell =0
        profit = 0
        for i, val in enumerate(prices):
            if buy > val:
                buy = val
                sell =0
            if sell < val:
                sell = val
                profit = max(profit, sell-buy)
        return profit
