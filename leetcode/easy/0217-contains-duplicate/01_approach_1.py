"""
Platform   : LeetCode
Problem    : 217. Contains Duplicate
Link       : https://leetcode.com/problems/contains-duplicate/
Difficulty : Easy
Topics     : Array, Hash Table, Sorting
Approach   : Approach 1
Time       : O(1)
Space      : O(1)
Runtime    : 21 ms (Beats 89.16%)
Memory     : 25.8 MB (Beats 65.43%)
Submission : #2214496982 (2026-12-11)
"""


class Solution(object):
    def containsDuplicate(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """
        return not(len(set(nums)) == len(nums))
