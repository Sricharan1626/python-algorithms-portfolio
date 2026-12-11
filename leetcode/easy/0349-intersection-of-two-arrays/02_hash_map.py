"""
Platform   : LeetCode
Problem    : 349. Intersection of Two Arrays
Link       : https://leetcode.com/problems/intersection-of-two-arrays/
Difficulty : Easy
Topics     : Array, Hash Table, Two Pointers, Binary Search, Sorting
Approach   : Hash Map
Time       : O(1)
Space      : O(1)
Runtime    : 0 ms (Beats 100.00%)
Memory     : 12.3 MB (Beats 60.92%)
Submission : #2214751542 (2026-12-11)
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
        intersection = list(nums1_set & nums2_set)
        return intersection
