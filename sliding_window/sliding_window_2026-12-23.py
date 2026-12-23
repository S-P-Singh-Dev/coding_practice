# Longest Substring Without Repeating Characters
# Difficulty: Medium
# Topic: Sliding Window
# Time: O(n) | Space: O(min(n, m)) where n is the string length and m is the charset size.
#
# Approach:
# Use a sliding window approach with two pointers to expand and contract the window as you traverse the string. Maintain a hashmap to track the last index of each character. If a character repeats, contract the window from the left until all characters are unique.
#
# Solution:

def lengthOfLongestSubstring(s: str) -> int:
    char_index_map = {}
    left = max_length = 0
    for right in range(len(s)):
        if s[right] in char_index_map:
            left = max(left, char_index_map[s[right]] + 1)
        char_index_map[s[right]] = right
        max_length = max(max_length, right - left + 1)
    return max_length
