# 567. Permutation in String

![Platform: LeetCode](https://img.shields.io/badge/Platform-LeetCode-ffa116?style=flat-square) ![Difficulty: Medium](https://img.shields.io/badge/Difficulty-Medium-f59e0b?style=flat-square) ![Language: Python 3](https://img.shields.io/badge/Language-Python%203-3776ab?style=flat-square) ![Approaches: 1](https://img.shields.io/badge/Approaches-1-0ea5e9?style=flat-square)

**Problem Link:** [https://leetcode.com/problems/permutation-in-string/](https://leetcode.com/problems/permutation-in-string/)  
**Topics:** `Hash Table` · `Two Pointers` · `String` · `Sliding Window`

## Solutions

| # | Approach | Time | Space | Runtime | Memory | Code |
| :---: | :--- | :---: | :---: | :---: | :---: | :--- |
| 1 | **Sliding Window** | `O(n)` | `O(1)` | 1184 ms (13.4%) | 19.2 MB (47.5%) | [`01_sliding_window.py`](./01_sliding_window.py) |

## Problem Statement

Given two strings `s1` and `s2`, return `true` if `s2` contains a permutation of `s1`, or `false` otherwise.

In other words, return `true` if one of `s1`'s permutations is the substring of `s2`.

**Example 1:**

```text
Input: s1 = "ab", s2 = "eidbaooo"
Output: true
Explanation: s2 contains one permutation of s1 ("ba").
```

**Example 2:**

```text
Input: s1 = "ab", s2 = "eidboaoo"
Output: false
```

**Constraints:**

- `1 <= s1.length, s2.length <= 10^(4)`

- `s1` and `s2` consist of lowercase English letters.
