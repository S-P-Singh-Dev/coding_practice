# Longest Substring Without Repeating Characters
# Difficulty: Medium
# Topic: String, Hash Table, Sliding Window
# Time: O(n) | Space: O(min(n, m)) where n is the length of the string and m is the character set size.
#
# Approach:
# Use a sliding window to track the longest substring without repeating characters. Maintain a set to determine if the character is in the current window. Expand the window by moving the right pointer, and if a duplicate is found, shrink the window from the left until the duplicate is removed.
#
# Solution:

def length_of_longest_substring(s: str) -> int:
    char_set = set()
    left = max_length = 0
    for right in range(len(s)):
        while s[right] in char_set:
            char_set.remove(s[left])
            left += 1
        char_set.add(s[right])
        max_length = max(max_length, right - left + 1)
    return max_length
