# Container With Most Water
# Difficulty: Medium
# Topic: Array, Two Pointers
# Time: O(n) | Space: O(1)
#
# Approach:
# Use two pointers, one at each end of the array, calculate water capacity and move the pointers inward. The goal is to maximize the area, which is defined by the minimum height of the lines pointed to and the distance between them.
#
# Solution:

def maxArea(height):
    left, right = 0, len(height) - 1
    max_area = 0
    while left < right:
        width = right - left
        area = min(height[left], height[right]) * width
        max_area = max(max_area, area)
        if height[left] < height[right]:
            left += 1
        else:
            right -= 1
    return max_area
