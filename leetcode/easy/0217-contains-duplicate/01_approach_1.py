"""
Platform   : LeetCode
Problem    : 217. Contains Duplicate
Link       : https://leetcode.com/problems/contains-duplicate/
Difficulty : Easy
Topics     : Array, Hash Table, Sorting
Approach   : Union Find
Time       : O(1)
Space      : O(1)
Runtime    : 23 ms (Beats 79.98%)
Memory     : 25.6 MB (Beats 91.63%)
Submission : #2214496147 (2026-12-11)
"""


class Solution(object):
    def containsDuplicate(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """
        if len(set(nums)) == len(nums):
            return False
        return True
