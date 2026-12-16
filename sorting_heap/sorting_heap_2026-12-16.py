# Kth Largest Element in an Array
# Difficulty: Medium
# Topic: Sorting, Heap
# Time: O(n log k), where n is the number of elements in the array. | Space: O(k) for the min-heap.
#
# Approach:
# Use a min-heap to keep track of the top k largest elements in the array. Iterate through each element, adding it to the heap. If the heap exceeds size k, remove the smallest element. The root of the min-heap will be the kth largest element.
#
# Solution:

import heapq

def findKthLargest(nums, k):
    heap = []
    for num in nums:
        heapq.heappush(heap, num)
        if len(heap) > k:
            heapq.heappop(heap)
    return heap[0]
