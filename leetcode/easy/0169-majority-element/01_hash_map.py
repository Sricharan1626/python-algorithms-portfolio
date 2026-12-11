"""
Platform   : LeetCode
Problem    : 169. Majority Element
Link       : https://leetcode.com/problems/majority-element/
Difficulty : Easy
Topics     : Array, Hash Table, Divide and Conquer, Sorting, Counting, Boyer–Moore Majority Vote Algorithm
Approach   : Hash Map
Time       : O(1)
Space      : O(1)
Runtime    : 4 ms (Beats 99.20%)
Memory     : 13.1 MB (Beats 98.17%)
Submission : #2214739504 (2026-12-11)
"""


class Solution(object):
    def majorityElement(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        nums.sort()
        n = len(nums)
        return nums[n//2]
