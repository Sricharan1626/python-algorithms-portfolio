# 136. Single Number

![Platform: LeetCode](https://img.shields.io/badge/Platform-LeetCode-ffa116?style=flat-square) ![Difficulty: Easy](https://img.shields.io/badge/Difficulty-Easy-22c55e?style=flat-square) ![Language: Python 3](https://img.shields.io/badge/Language-Python%203-3776ab?style=flat-square) ![Approaches: 1](https://img.shields.io/badge/Approaches-1-0ea5e9?style=flat-square)

**Problem Link:** [https://leetcode.com/problems/single-number/](https://leetcode.com/problems/single-number/)  
**Topics:** `Array` · `Bit Manipulation`

## Solutions

| # | Approach | Time | Space | Runtime | Memory | Code |
| :---: | :--- | :---: | :---: | :---: | :---: | :--- |
| 1 | **Hash Map** | `O(n)` | `O(1)` | 10 ms (33.1%) | 13.5 MB (94.5%) | [`01_hash_map.py`](./01_hash_map.py) |

## Problem Statement

Given a **non-empty** array of integers `nums`, every element appears *twice* except for one. Find that single one.

You must implement a solution with a linear runtime complexity and use only constant extra space.

**Example 1:**

**Input:** nums = [2,2,1]

**Output:** 1

**Example 2:**

**Input:** nums = [4,1,2,1,2]

**Output:** 4

**Example 3:**

**Input:** nums = [1]

**Output:** 1

**Constraints:**

- `1 <= nums.length <= 3 * 10^(4)`

- `-3 * 10^(4) <= nums[i] <= 3 * 10^(4)`

- Each element in the array appears twice except for one element which appears only once.
