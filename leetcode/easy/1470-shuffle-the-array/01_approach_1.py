"""
Platform   : LeetCode
Problem    : 1470. Shuffle the Array
Link       : https://leetcode.com/problems/shuffle-the-array/
Difficulty : Easy
Topics     : Array
Approach   : Approach 1
Time       : O(n)
Space      : O(1)
Runtime    : 41 ms (Beats 66.53%)
Memory     : 12.4 MB (Beats 37.88%)
Submission : #2214772310 (2026-12-11)
"""


class Solution(object):
    def shuffle(self, nums, n):
        """
        :type nums: List[int]
        :type n: int
        :rtype: List[int]
        """
        for i in range(0, len(nums)-1, 2):
            nums.insert(i+1, nums[n+i])
        return nums[:-n]
