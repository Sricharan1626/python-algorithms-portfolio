# 704. Binary Search

![Platform: LeetCode](https://img.shields.io/badge/Platform-LeetCode-ffa116?style=flat-square) ![Difficulty: Easy](https://img.shields.io/badge/Difficulty-Easy-22c55e?style=flat-square) ![Language: C](https://img.shields.io/badge/Language-C-555555?style=flat-square) ![Approaches: 1](https://img.shields.io/badge/Approaches-1-0ea5e9?style=flat-square)

**Problem Link:** [https://leetcode.com/problems/binary-search/](https://leetcode.com/problems/binary-search/)  
**Topics:** `Array` · `Binary Search`

## Solutions

| # | Approach | Lang | Time | Space | Runtime | Memory | Code |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| 1 | **Binary Search** | `C` | `O(n)` | `O(1)` | 0 ms (100.0%) | 9.9 MB (49.4%) | [`01_binary_search.c`](./01_binary_search.c) |

## Problem Statement

Given an array of integers `nums` which is sorted in ascending order, and an integer `target`, write a function to search `target` in `nums`. If `target` exists, then return its index. Otherwise, return `-1`.

You must write an algorithm with `O(log n)` runtime complexity.

**Example 1:**

```text
Input: nums = [-1,0,3,5,9,12], target = 9
Output: 4
Explanation: 9 exists in nums and its index is 4
```

**Example 2:**

```text
Input: nums = [-1,0,3,5,9,12], target = 2
Output: -1
Explanation: 2 does not exist in nums so return -1
```

**Constraints:**

- `1 <= nums.length <= 10^(4)`

- `-10^(4) < nums[i], target < 10^(4)`

- All the integers in `nums` are **unique**.

- `nums` is sorted in ascending order.
