"""
Platform   : LeetCode
Problem    : 141. Linked List Cycle
Link       : https://leetcode.com/problems/linked-list-cycle/
Language   : Python3
Difficulty : Easy
Topics     : Hash Table, Linked List, Two Pointers, Floyd's Cycle Finding Algorithm
Approach   : Two Pointers
Time       : O(n)
Space      : O(1)
Runtime    : 55 ms (Beats 64.61%)
Memory     : 23.1 MB (Beats 5.74%)
Submission : #2220919731 (2026-12-20)
"""


# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        curr = head
        seen = set()
        while curr is not None:
            if curr not in seen:
                seen.add(curr)
            else:
                return True
            curr = curr.next
        return False
