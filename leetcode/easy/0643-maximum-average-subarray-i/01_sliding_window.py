"""
Platform   : LeetCode
Problem    : 643. Maximum Average Subarray I
Link       : https://leetcode.com/problems/maximum-average-subarray-i/
Difficulty : Easy
Topics     : Array, Sliding Window
Approach   : Sliding Window
Time       : O(n)
Space      : O(1)
Runtime    : 83 ms (Beats 24.50%)
Memory     : 29.4 MB (Beats 12.70%)
Submission : #2215914535 (2026-12-13)
"""


class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        current = sum(nums[:k])
        max_avg = current/k
        for i in range(1, len(nums)-k+1):
            current += nums[i+k-1] - nums[i-1]
            current_avg = current/k
            max_avg =  max(current_avg, max_avg)

        return max_avg
