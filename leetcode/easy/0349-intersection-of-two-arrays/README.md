# 349. Intersection of Two Arrays

![Platform: LeetCode](https://img.shields.io/badge/Platform-LeetCode-ffa116?style=flat-square) ![Difficulty: Easy](https://img.shields.io/badge/Difficulty-Easy-22c55e?style=flat-square) ![Language: Python 3](https://img.shields.io/badge/Language-Python%203-3776ab?style=flat-square) ![Approaches: 2](https://img.shields.io/badge/Approaches-2-0ea5e9?style=flat-square)

**Problem Link:** [https://leetcode.com/problems/intersection-of-two-arrays/](https://leetcode.com/problems/intersection-of-two-arrays/)  
**Topics:** `Array` · `Hash Table` · `Two Pointers` · `Binary Search` · `Sorting`

## Solutions

| # | Approach | Time | Space | Runtime | Memory | Code |
| :---: | :--- | :---: | :---: | :---: | :---: | :--- |
| 1 | **Hash Map** | `O(n)` | `O(1)` | 1 ms (58.8%) | 12.1 MB (85.9%) | [`01_hash_map.py`](./01_hash_map.py) |
| 2 | **Hash Map** | `O(1)` | `O(1)` | 0 ms (100.0%) | 12.3 MB (60.9%) | [`02_hash_map.py`](./02_hash_map.py) |

## Problem Statement

Given two integer arrays `nums1` and `nums2`, return *an array of their intersection*. Each element in the result must be **unique** and you may return the result in **any order**.

**Example 1:**

```text
Input: nums1 = [1,2,2,1], nums2 = [2,2]
Output: [2]
```

**Example 2:**

```text
Input: nums1 = [4,9,5], nums2 = [9,4,9,8,4]
Output: [9,4]
Explanation: [4,9] is also accepted.
```

**Constraints:**

- `1 <= nums1.length, nums2.length <= 1000`

- `0 <= nums1[i], nums2[i] <= 1000`
