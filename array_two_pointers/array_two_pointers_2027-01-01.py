# Two Sum II - Input Array is Sorted
# Difficulty: Medium
# Topic: Array, Two Pointers
# Time: O(n) | Space: O(1)
#
# Approach:
# Utilize two pointers, one starting at the beginning and the other at the end of the array. Adjust the pointers based on the sum, which is compared to the target value.
#
# Solution:

def two_sum(numbers, target):
    left, right = 0, len(numbers) - 1
    while left < right:
        current_sum = numbers[left] + numbers[right]
        if current_sum == target:
            return [left + 1, right + 1]
        elif current_sum < target:
            left += 1
        else:
            right -= 1
    return []
