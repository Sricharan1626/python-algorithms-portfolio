# 169. Majority Element

![Platform: LeetCode](https://img.shields.io/badge/Platform-LeetCode-ffa116?style=flat-square) ![Difficulty: Easy](https://img.shields.io/badge/Difficulty-Easy-22c55e?style=flat-square) ![Language: Python 3](https://img.shields.io/badge/Language-Python%203-3776ab?style=flat-square) ![Approaches: 1](https://img.shields.io/badge/Approaches-1-0ea5e9?style=flat-square)

**Problem Link:** [https://leetcode.com/problems/majority-element/](https://leetcode.com/problems/majority-element/)  
**Topics:** `Array` · `Hash Table` · `Divide and Conquer` · `Sorting` · `Counting` · `Boyer–Moore Majority Vote Algorithm`

## Solutions

| # | Approach | Time | Space | Runtime | Memory | Code |
| :---: | :--- | :---: | :---: | :---: | :---: | :--- |
| 1 | **Hash Map** | `O(1)` | `O(1)` | 4 ms (99.2%) | 13.1 MB (98.2%) | [`01_hash_map.py`](./01_hash_map.py) |

## Problem Statement

Given an array `nums` of size `n`, return *the majority element*.

The majority element is the element that appears more than `&lfloor;n / 2&rfloor;` times. You may assume that the majority element always exists in the array.

**Example 1:**

```text
Input: nums = [3,2,3]
Output: 3
```

**Example 2:**

```text
Input: nums = [2,2,1,1,1,2,2]
Output: 2
```

**Constraints:**

- `n == nums.length`

- `1 <= n <= 5 * 10^(4)`

- `-10^(9) <= nums[i] <= 10^(9)`

- The input is generated such that a majority element will exist in the array.

**Follow-up:** Could you solve the problem in linear time and in `O(1)` space?
