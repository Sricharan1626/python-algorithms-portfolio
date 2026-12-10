# Python If-Else

![Platform: HackerRank](https://img.shields.io/badge/Platform-HackerRank-00ea64?style=flat-square) ![Difficulty: Easy](https://img.shields.io/badge/Difficulty-Easy-22c55e?style=flat-square) ![Language: Python 3](https://img.shields.io/badge/Language-Python%203-3776ab?style=flat-square) ![Approaches: 1](https://img.shields.io/badge/Approaches-1-0ea5e9?style=flat-square)

**Problem Link:** [https://www.hackerrank.com/challenges/py-if-else/problem](https://www.hackerrank.com/challenges/py-if-else/problem)  
**Track:** `Introduction`  
**Topics:** `Introduction`

## Solutions

| # | Approach | Time | Space | Result | Runtime | Code |
| :---: | :--- | :---: | :---: | :---: | :---: | :--- |
| 1 | **Approach 1** | — | — | Score: 10.0 · Cases: 8/8 | — | [`01_approach_1.py`](./01_approach_1.py) |

## Problem Statement

_Check [Tutorial](https://www.hackerrank.com/challenges/py-if-else/tutorial) tab to know how to solve.

**Task**

Given an integer,
, perform the following conditional actions:

- If  is odd, print `Weird`

- If  is even and in the inclusive range of  to , print `Not Weird`

- If  is even and in the inclusive range of  to , print `Weird`

- If  is even and greater than , print `Not Weird`

**Input Format**

A single line containing a positive integer,
.

**Constraints**

-

**Output Format**

Print `Weird` if the number is weird.  Otherwise, print `Not Weird`.

**Sample Input 0**

```text
3
```

**Sample Output 0**

```text
Weird
```

**Explanation 0**

 is odd and odd numbers are weird, so print `Weird`.

**Sample Input 1**

```text
24
```

**Sample Output 1**

```text
Not Weird
```

**Explanation 1**

 and
 is even, so it is not weird.
