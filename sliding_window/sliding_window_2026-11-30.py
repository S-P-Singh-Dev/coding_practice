# Longest Substring Without Repeating Characters
# Difficulty: Medium
# Topic: Sliding Window
# Time: O(n) | Space: O(min(n, m)) where n is the size of the input string and m is the character set size.
#
# Approach:
# Use a sliding window technique with a hash set to track characters. Expand the window by adding characters to the set and contract it when a repeat is found until all characters in the substring are unique.
#
# Solution:

def lengthOfLongestSubstring(s: str) -> int:
    char_set = set()
    left = max_length = 0
    for right in range(len(s)):
        while s[right] in char_set:
            char_set.remove(s[left])
            left += 1
        char_set.add(s[right])
        max_length = max(max_length, right - left + 1)
    return max_length
