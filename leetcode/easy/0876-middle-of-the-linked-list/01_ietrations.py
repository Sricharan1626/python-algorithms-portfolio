"""
Platform   : LeetCode
Problem    : 876. Middle of the Linked List
Link       : https://leetcode.com/problems/middle-of-the-linked-list/
Language   : Python3
Difficulty : Easy
Topics     : Linked List, Two Pointers
Approach   : Ietrations
Time       : O(n)
Space      : O(n)
Runtime    : 0 ms (Beats 100.00%)
Memory     : 19.3 MB (Beats 22.84%)
Submission : #2221045875 (2026-12-20)
"""


# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
import math
class Solution:
    def middleNode(self, head: ListNode | None) -> ListNode | None:
        curr = head
        nodes = []

        while curr is not None:
            nodes.append(curr)
            curr = curr.next
        length = len(nodes)
        if length %2 == 0:
            return nodes[(length+1)//2]
        return nodes[length//2]
