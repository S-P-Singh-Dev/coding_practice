# Kth Largest Element in an Array
# Difficulty: Medium
# Topic: Sorting, Quickselect
# Time: O(n) on average, O(n^2) in the worst case | Space: O(1)
#
# Approach:
# Use Quickselect to find the kth largest element in an unsorted array. This algorithm reduces the average time complexity to O(n) and efficiently partitions the array.
#
# Solution:

def findKthLargest(nums, k):
    def partition(left, right, pivot_index):
        pivot = nums[pivot_index]
        nums[pivot_index], nums[right] = nums[right], nums[pivot_index]
        store_index = left
        for i in range(left, right):
            if nums[i] > pivot:
                nums[store_index], nums[i] = nums[i], nums[store_index]
                store_index += 1
        nums[right], nums[store_index] = nums[store_index], nums[right]
        return store_index

    left, right = 0, len(nums) - 1
    while left <= right:
        pivot_index = partition(left, right, right)
        if pivot_index == k - 1:
            return nums[pivot_index]
        elif pivot_index < k - 1:
            left = pivot_index + 1
        else:
            right = pivot_index - 1
