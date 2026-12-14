"""
Platform   : LeetCode
Problem    : 1047. Remove All Adjacent Duplicates In String
Link       : https://leetcode.com/problems/remove-all-adjacent-duplicates-in-string/
Difficulty : Easy
Topics     : String, Stack
Approach   : Stacks
Time       : O(n)
Space      : O(n)
Runtime    : 60 ms (Beats 18.09%)
Memory     : 16.1 MB (Beats 5.35%)
Submission : #2216840907 (2026-12-14)
"""


class Solution(object):
    def removeDuplicates(self, s):
        """
        :type s: str
        :rtype: str
        """
        lis = []
        for i in range(0,len(s)):
            if len(lis) !=0:
                if lis[-1] == s[i]:
                    lis.pop()
                else:
                    lis.append(s[i])
            else:
                lis.append(s[i])

        return "".join(lis)
