"""
Platform   : LeetCode
Problem    : 1480. Running Sum of 1d Array
Link       : https://leetcode.com/problems/running-sum-of-1d-array/
Difficulty : Easy
Topics     : Array, Prefix Sum
Approach   : Brute Force
Time       : O(n)
Space      : O(1)
Runtime    : 7 ms (Beats 5.80%)
Memory     : 12.5 MB (Beats 28.69%)
Submission : #2214018947 (2026-12-10)
"""


class Solution(object):
    def runningSum(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        lis = []
        lis.append(nums[0])
        for i in range(2, len(nums)+1):
            lis.append(sum(nums[:i]))
        return lis
