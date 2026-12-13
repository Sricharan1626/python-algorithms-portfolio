"""
Platform   : LeetCode
Problem    : 567. Permutation in String
Link       : https://leetcode.com/problems/permutation-in-string/
Difficulty : Medium
Topics     : Hash Table, Two Pointers, String, Sliding Window
Approach   : Sliding Window
Time       : O(n)
Space      : O(1)
Runtime    : 1184 ms (Beats 13.38%)
Memory     : 19.2 MB (Beats 47.47%)
Submission : #2216172613 (2026-12-13)
"""


class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        from collections import Counter
        length = len(s1)
        s1_count = Counter(s1)
        s1_set = set(s1)
        for i in range(len(s2)-length+1):
            if s1_set == set(s2[i:i+length]):
                if s1_count == Counter(s2[i:i+length]):
                    return True
        return False
