"""
Platform   : LeetCode
Problem    : 1929. Concatenation of Array
Link       : https://leetcode.com/problems/concatenation-of-array/
Difficulty : Easy
Topics     : Array, Simulation
Approach   : Concat of array
Time       : O(1)
Space      : O(1)
Runtime    : 0 ms (Beats 100.00%)
Memory     : 12.4 MB (Beats 91.58%)
Submission : #2214493007 (2026-12-11)
"""


class Solution(object):
    def getConcatenation(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        nums = nums + nums
        return nums
