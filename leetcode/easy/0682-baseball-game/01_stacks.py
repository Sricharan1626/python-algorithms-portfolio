"""
Platform   : LeetCode
Problem    : 682. Baseball Game
Link       : https://leetcode.com/problems/baseball-game/
Difficulty : Easy
Topics     : Array, Stack, Simulation
Approach   : Stacks
Time       : O(n)
Space      : O(1)
Runtime    : 0 ms (Beats 100.00%)
Memory     : 19.3 MB (Beats 71.55%)
Submission : #2216350861 (2026-12-13)
"""


class Solution:
    def calPoints(self, operations: list[str]) -> int:
        records = []
        for oper in operations:

            if oper =="D":
                records.append(records[-1]*2)
            elif oper == "C":
                records.pop(-1)
            elif oper == "+":
                records.append(records[-1] + records[-2])
            else:
                records.append(int(oper))
        return sum(records)
