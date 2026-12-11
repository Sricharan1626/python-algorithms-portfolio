# 217. Contains Duplicate

![Platform: LeetCode](https://img.shields.io/badge/Platform-LeetCode-ffa116?style=flat-square) ![Difficulty: Easy](https://img.shields.io/badge/Difficulty-Easy-22c55e?style=flat-square) ![Language: Python 3](https://img.shields.io/badge/Language-Python%203-3776ab?style=flat-square) ![Approaches: 2](https://img.shields.io/badge/Approaches-2-0ea5e9?style=flat-square)

**Problem Link:** [https://leetcode.com/problems/contains-duplicate/](https://leetcode.com/problems/contains-duplicate/)  
**Topics:** `Array` · `Hash Table` · `Sorting`

## Solutions

| # | Approach | Time | Space | Runtime | Memory | Code |
| :---: | :--- | :---: | :---: | :---: | :---: | :--- |
| 1 | **Union Find** | `O(1)` | `O(1)` | 23 ms (80.0%) | 25.6 MB (91.6%) | [`01_approach_1.py`](./01_approach_1.py) |
| 2 | **Union Find** | `O(1)` | `O(1)` | 21 ms (89.2%) | 25.8 MB (65.4%) | [`02_union_find.py`](./02_union_find.py) |

## Problem Statement

Given an integer array `nums`, return `true` if any value appears **at least twice** in the array, and return `false` if every element is distinct.

**Example 1:**

**Input:** nums = [1,2,3,1]

**Output:** true

**Explanation:**

The element 1 occurs at the indices 0 and 3.

**Example 2:**

**Input:** nums = [1,2,3,4]

**Output:** false

**Explanation:**

All elements are distinct.

**Example 3:**

**Input:** nums = [1,1,1,3,3,4,3,2,4,2]

**Output:** true

**Constraints:**

- `1 <= nums.length <= 10^(5)`

- `-10^(9) <= nums[i] <= 10^(9)`
