"""
Platform   : LeetCode
Problem    : 26. Remove Duplicates from Sorted Array
Link       : https://leetcode.com/problems/remove-duplicates-from-sorted-array/
Difficulty : Easy
Topics     : Array, Two Pointers
Approach   : Traversal
Time       : O(n)
Space      : O(1)
Runtime    : 2 ms (Beats 84.91%)
Memory     : 13.8 MB (Beats 10.70%)
Submission : #2215264027 (2026-12-12)
"""


class Solution(object):
    def removeDuplicates(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        least =-101
        index =0
        for i in range(len(nums)):
            if nums[i] > least:
                least = nums[i]
                nums[index] = least
                index +=1
        return index
