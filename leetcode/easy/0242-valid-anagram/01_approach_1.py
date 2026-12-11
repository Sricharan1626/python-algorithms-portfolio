"""
Platform   : LeetCode
Problem    : 242. Valid Anagram
Link       : https://leetcode.com/problems/valid-anagram/
Difficulty : Easy
Topics     : Hash Table, String, Sorting
Approach   : Approach 1
Runtime    : 27 ms (Beats 18.76%)
Memory     : 13.2 MB (Beats 33.86%)
Submission : #2214516163 (2026-12-11)
"""


class Solution(object):
    def isAnagram(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        from collections import Counter
        s_lis = list(s)
        t_lis = list(t)
        return Counter(s_lis) == Counter(t_lis)
