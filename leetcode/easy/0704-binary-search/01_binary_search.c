/*
 * Platform   : LeetCode
 * Problem    : 704. Binary Search
 * Link       : https://leetcode.com/problems/binary-search/
 * Language   : C
 * Difficulty : Easy
 * Topics     : Array, Binary Search
 * Approach   : Binary Search
 * Time       : O(n)
 * Space      : O(1)
 * Runtime    : 0 ms (Beats 100.00%)
 * Memory     : 9.9 MB (Beats 49.36%)
 * Submission : #2218666604 (2026-12-16)
 */


int search(int* nums, int numsSize, int target) {
    int left = 0;
    int right = numsSize-1;
    int mid =0;
    while (left <= right){
        mid = (left + right)/ 2;
        if (nums[mid] == target){
            return mid;
        }else if (nums[mid] >target){
            right = mid -1;
        }else{
            left = mid +1;
        }

    }
    return -1;
}
