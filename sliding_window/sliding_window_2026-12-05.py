# Longest Substring Without Repeating Characters
# Difficulty: Medium
# Topic: Sliding Window
# Time: O(n) | Space: O(min(n, m)) where n is the length of the string and m is the character set size.
#
# Approach:
# Utilize a sliding window technique using two pointers to track the start and end of the current substring. Use a set to maintain the unique characters. Expand the end pointer to include characters and contract the start pointer when a duplicate is found, ensuring uniqueness.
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
