"""
Platform   : LeetCode
Problem    : 485. Max Consecutive Ones
Link       : https://leetcode.com/problems/max-consecutive-ones/
Difficulty : Easy
Topics     : Array
Approach   : array
Time       : O(n)
Space      : O(1)
Runtime    : 32 ms (Beats 46.86%)
Memory     : 13.2 MB (Beats 92.89%)
Submission : #2214776917 (2026-12-11)
"""


class Solution(object):
    def findMaxConsecutiveOnes(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        count =0
        max_count =0
        for val in nums:
            if val ==1:
                count +=1
                max_count = max(max_count, count)
            else:

                count =0
        return max_count
