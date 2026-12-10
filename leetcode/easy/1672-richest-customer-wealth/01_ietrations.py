"""
Platform   : LeetCode
Problem    : 1672. Richest Customer Wealth
Link       : https://leetcode.com/problems/richest-customer-wealth/
Difficulty : Easy
Topics     : Array, Matrix
Approach   : Ietrations
Time       : O(n)
Space      : O(1)
Runtime    : 0 ms (Beats 100.00%)
Memory     : 11.4 MB (Beats 100.00%)
Submission : #2214047370 (2026-12-10)
"""


class Solution(object):
    def maximumWealth(self, accounts):
        """
        :type accounts: List[List[int]]
        :rtype: int
        """
        max_sum =0
        for i in range(len(accounts)):
            max_sum = max(max_sum, sum(accounts[i]))
        return max_sum
