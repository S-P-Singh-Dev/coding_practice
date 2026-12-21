# Longest Increasing Subsequence
# Difficulty: Medium
# Topic: Dynamic Programming
# Time: O(n^2) | Space: O(n)
#
# Approach:
# Use a dynamic programming array to keep track of the longest increasing subsequence length at each index. For each element, check all previous elements to find the one that is smaller and can extend the subsequence.
#
# Solution:

def lengthOfLIS(nums):\n    if not nums: return 0\n    dp = [1] * len(nums)\n    for i in range(1, len(nums)):\n        for j in range(i):\n            if nums[i] > nums[j]:\n                dp[i] = max(dp[i], dp[j] + 1)\n    return max(dp)
