"""
Platform   : LeetCode
Problem    : 234. Palindrome Linked List
Link       : https://leetcode.com/problems/palindrome-linked-list/
Language   : Python3
Difficulty : Easy
Topics     : Linked List, Two Pointers, Stack, Recursion
Approach   : list
Time       : O(n)
Space      : O(n)
Runtime    : 16 ms (Beats 98.63%)
Memory     : 53.7 MB (Beats 7.12%)
Submission : #2221803246 (2026-12-21)
"""


# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head: ListNode | None) -> bool:
        curr = head
        lis =[]
        while curr is not None:
            lis.append(curr.val)
            curr = curr.next
        if lis == lis[::-1]:
            return True
        return False
