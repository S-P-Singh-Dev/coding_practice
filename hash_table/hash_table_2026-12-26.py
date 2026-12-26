# Subarray Sum Equals K
# Difficulty: Medium
# Topic: Hash Table
# Time: O(n) | Space: O(n)
#
# Approach:
# Use a hash map to store the cumulative sum of elements as we iterate through the array. For each element, check if the difference between the current cumulative sum and the target 'k' is already in the map. If it is, it means there is a subarray that sums to 'k'.
#
# Solution:

def subarraySum(nums, k):
    count = 0
    cumulative_sum = 0
    sum_map = {0: 1}
    for num in nums:
        cumulative_sum += num
        if cumulative_sum - k in sum_map:
            count += sum_map[cumulative_sum - k]
        sum_map[cumulative_sum] = sum_map.get(cumulative_sum, 0) + 1
    return count
