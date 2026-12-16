/*
 * Platform   : LeetCode
 * Problem    : 35. Search Insert Position
 * Link       : https://leetcode.com/problems/search-insert-position/
 * Language   : C
 * Difficulty : Easy
 * Topics     : Array, Binary Search
 * Approach   : Binary Search
 * Time       : O(log n)
 * Space      : O(1)
 * Runtime    : 0 ms (Beats 100.00%)
 * Memory     : 8.9 MB (Beats 13.67%)
 * Submission : #2218676567 (2026-12-16)
 */


int searchInsert(int* nums, int numsSize, int target) {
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
    if(target < nums[mid]){
        return mid;
    }
    return mid+1;

}
