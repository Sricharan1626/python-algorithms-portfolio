"""
Platform   : LeetCode
Problem    : 2295. Replace Elements in an Array
Link       : https://leetcode.com/problems/replace-elements-in-an-array/
Difficulty : Medium
Topics     : Array, Hash Table, Simulation
Approach   : Ietrations
Time       : O(n)
Space      : O(1)
Runtime    : 89 ms (Beats 36.36%)
Memory     : 62.6 MB (Beats 22.73%)
Submission : #2214486581 (2026-12-11)
"""


class Solution(object):
    def arrayChange(self, nums, operations):
        """
        :type nums: List[int]
        :type operations: List[List[int]]
        :rtype: List[int]
        """
        position = {value : i for i, value in enumerate(nums)}
        for oper in operations:
            index = position[oper[0]]
            nums[index]= oper[1]
            position[oper[1]] = index
        return nums
