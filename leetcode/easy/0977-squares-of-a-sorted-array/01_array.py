"""
Platform   : LeetCode
Problem    : 977. Squares of a Sorted Array
Link       : https://leetcode.com/problems/squares-of-a-sorted-array/
Difficulty : Easy
Topics     : Array, Two Pointers, Sorting
Approach   : Array
Time       : O(n)
Space      : O(1)
Runtime    : 10 ms (Beats 85.99%)
Memory     : 14 MB (Beats 82.82%)
Submission : #2215271023 (2026-12-12)
"""


class Solution(object):
    def sortedSquares(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        nums = [i**2 for i in nums]
        nums.sort()
        return nums
