# Longest Substring Without Repeating Characters
# Difficulty: Medium
# Topic: Strings
# Time: O(n) | Space: O(min(n, m)) where m is the size of the character set.
#
# Approach:
# Utilize a sliding window approach with two pointers to track the start and end of the substring. Use a hash set to keep track of the characters in the current substring and slide the window accordingly while checking for duplicates.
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
