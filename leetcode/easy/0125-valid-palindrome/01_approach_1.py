"""
Platform   : LeetCode
Problem    : 125. Valid Palindrome
Link       : https://leetcode.com/problems/valid-palindrome/
Difficulty : Easy
Topics     : Two Pointers, String
Approach   : Approach 1
Runtime    : 11 ms (Beats 94.26%)
Memory     : 13.9 MB (Beats 27.38%)
Submission : #2214660727 (2026-12-11)
"""


class Solution(object):
    def isPalindrome(self, s):
        """
        :type s: str
        :rtype: bool
        """
        pal = "".join(i.lower() for i in s if i.isalnum())
        return pal == pal[::-1]
