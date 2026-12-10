# Longest Substring Without Repeating Characters
# Difficulty: Medium
# Topic: Sliding Window
# Time: O(n) | Space: O(min(n, m)) where n is the length of the string and m is the character set size.
#
# Approach:
# Use a sliding window approach with two pointers to track the starting and ending indices of the current substring. Use a dictionary to store the last seen index of each character. Update the pointers as needed to ensure no characters repeat in the current window.
#
# Solution:

def length_of_longest_substring(s: str) -> int:
    char_index = {}
    max_length = 0
    start = 0
    for i, char in enumerate(s):
        if char in char_index:
            start = max(start, char_index[char] + 1)
        char_index[char] = i
        max_length = max(max_length, i - start + 1)
    return max_length
