# 485. Max Consecutive Ones

![Platform: LeetCode](https://img.shields.io/badge/Platform-LeetCode-ffa116?style=flat-square) ![Difficulty: Easy](https://img.shields.io/badge/Difficulty-Easy-22c55e?style=flat-square) ![Language: Python 3](https://img.shields.io/badge/Language-Python%203-3776ab?style=flat-square) ![Approaches: 1](https://img.shields.io/badge/Approaches-1-0ea5e9?style=flat-square)

**Problem Link:** [https://leetcode.com/problems/max-consecutive-ones/](https://leetcode.com/problems/max-consecutive-ones/)  
**Topics:** `Array`

## Solutions

| # | Approach | Time | Space | Runtime | Memory | Code |
| :---: | :--- | :---: | :---: | :---: | :---: | :--- |
| 1 | **array** | `O(n)` | `O(1)` | 32 ms (46.9%) | 13.2 MB (92.9%) | [`01_array.py`](./01_array.py) |

## Problem Statement

Given a binary array `nums`, return *the maximum number of consecutive*`1`*'s in the array*.

**Example 1:**

```text
Input: nums = [1,1,0,1,1,1]
Output: 3
Explanation: The first two digits or the last three digits are consecutive 1s. The maximum number of consecutive 1s is 3.
```

**Example 2:**

```text
Input: nums = [1,0,1,1,0,1]
Output: 2
```

**Constraints:**

- `1 <= nums.length <= 10^(5)`

- `nums[i]` is either `0` or `1`.
