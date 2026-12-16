# 35. Search Insert Position

![Platform: LeetCode](https://img.shields.io/badge/Platform-LeetCode-ffa116?style=flat-square) ![Difficulty: Easy](https://img.shields.io/badge/Difficulty-Easy-22c55e?style=flat-square) ![Language: C](https://img.shields.io/badge/Language-C-555555?style=flat-square) ![Approaches: 1](https://img.shields.io/badge/Approaches-1-0ea5e9?style=flat-square)

**Problem Link:** [https://leetcode.com/problems/search-insert-position/](https://leetcode.com/problems/search-insert-position/)  
**Topics:** `Array` · `Binary Search`

## Solutions

| # | Approach | Lang | Time | Space | Runtime | Memory | Code |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| 1 | **Binary Search** | `C` | `O(log n)` | `O(1)` | 0 ms (100.0%) | 8.9 MB (13.7%) | [`01_binary_search.c`](./01_binary_search.c) |

## Problem Statement

Given a sorted array of distinct integers and a target value, return the index if the target is found. If not, return the index where it would be if it were inserted in order.

You must write an algorithm with `O(log n)` runtime complexity.

**Example 1:**

```text
Input: nums = [1,3,5,6], target = 5
Output: 2
```

**Example 2:**

```text
Input: nums = [1,3,5,6], target = 2
Output: 1
```

**Example 3:**

```text
Input: nums = [1,3,5,6], target = 7
Output: 4
```

**Constraints:**

- `1 <= nums.length <= 10^(4)`

- `-10^(4) <= nums[i] <= 10^(4)`

- `nums` contains **distinct** values sorted in **ascending** order.

- `-10^(4) <= target <= 10^(4)`
