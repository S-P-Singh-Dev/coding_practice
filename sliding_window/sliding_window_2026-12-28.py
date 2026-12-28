# Longest Substring Without Repeating Characters
# Difficulty: Medium
# Topic: Sliding Window
# Time: O(n) | Space: O(min(n,m)) where n is the length of the string and m is the character set size.
#
# Approach:
# Use two pointers to create a sliding window, expanding the right pointer to include characters until a duplicate is found. Then move the left pointer to eliminate the duplicate and shrink the window. Track the maximum length throughout.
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
