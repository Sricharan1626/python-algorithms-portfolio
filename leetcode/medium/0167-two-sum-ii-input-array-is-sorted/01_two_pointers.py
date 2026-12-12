"""
Platform   : LeetCode
Problem    : 167. Two Sum II - Input Array Is Sorted
Link       : https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/
Difficulty : Medium
Topics     : Array, Two Pointers, Binary Search
Approach   : Two Pointers
Space      : O(1)
Runtime    : 9 ms (Beats 85.43%)
Memory     : 14.1 MB (Beats 79.61%)
Submission : #2215384462 (2026-12-12)
"""


class Solution(object):
    def twoSum(self, numbers, target):
        """
        :type numbers: List[int]
        :type target: int
        :rtype: List[int]
        """
        left = 0
        right = len(numbers) -1
        while (left < right):
            sum_tar = numbers[left] + numbers[right]
            if sum_tar == target:
                lis = [left+1, right+1]
                return lis
            elif (sum_tar > target):
                right -=1
            else:
                left +=1
        return []
