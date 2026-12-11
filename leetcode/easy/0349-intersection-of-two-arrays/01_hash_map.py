"""
Platform   : LeetCode
Problem    : 349. Intersection of Two Arrays
Link       : https://leetcode.com/problems/intersection-of-two-arrays/
Difficulty : Easy
Topics     : Array, Hash Table, Two Pointers, Binary Search, Sorting
Approach   : Hash Map
Time       : O(n)
Space      : O(1)
Runtime    : 1 ms (Beats 58.77%)
Memory     : 12.1 MB (Beats 85.93%)
Submission : #2214749807 (2026-12-11)
"""


class Solution(object):
    def intersection(self, nums1, nums2):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: List[int]
        """
        nums1_set = set(nums1)
        nums2_set = set(nums2)
        intersection = [num for num in nums1_set if num in nums2_set]
        return intersection
