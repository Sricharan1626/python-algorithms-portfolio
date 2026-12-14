"""
Platform   : LeetCode
Problem    : 155. Min Stack
Link       : https://leetcode.com/problems/min-stack/
Difficulty : Medium
Topics     : Stack, Design
Approach   : Stacks
Time       : O(1)
Space      : O(n)
Runtime    : 257 ms (Beats 84.59%)
Memory     : 32.1 MB (Beats 43.50%)
Submission : #2216920592 (2026-12-14)
"""


class MinStack:

    def __init__(self):
        self.stack =[]
        self.min =[]

    def push(self, value: int) -> None:
        self.stack.append(value)
        if self.min:
            if self.min[-1] >= value:
                self.min.append(value)
                return
        else:
            self.min.append(value)
        return

    def pop(self) -> None:
        value = self.stack[-1]
        self.stack.pop()
        if self.min:
            if self.min[-1] == value:
                self.min.pop()
        return

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        if self.min:
            return self.min[-1]
        return 0

# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(value)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()
