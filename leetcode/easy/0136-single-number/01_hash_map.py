"""
Platform   : LeetCode
Problem    : 136. Single Number
Link       : https://leetcode.com/problems/single-number/
Difficulty : Easy
Topics     : Array, Bit Manipulation
Approach   : Hash Map
Time       : O(n)
Space      : O(1)
Runtime    : 10 ms (Beats 33.13%)
Memory     : 13.5 MB (Beats 94.54%)
Submission : #2214746046 (2026-12-11)
"""


class Solution(object):
    def singleNumber(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        nums.sort()
        length = len(nums)
        for i in range(0, len(nums)-1, 2):
            if nums[i] != nums[i+1]:
                return nums[i]
        return nums[length-1]
