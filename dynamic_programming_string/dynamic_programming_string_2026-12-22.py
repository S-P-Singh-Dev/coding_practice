# Longest Palindromic Substring
# Difficulty: Medium
# Topic: Dynamic Programming, String
# Time: O(n^2) | Space: O(1)
#
# Approach:
# Use the center expansion technique to check for palindromes. Iterate through each character, expanding outwards to find the longest palindromic substring centered at each character and between each pair of characters.
#
# Solution:

def longestPalindrome(s: str) -> str:
    def expand_around_center(left: int, right: int) -> str:
        while left >= 0 and right < len(s) and s[left] == s[right]:
            left -= 1
            right += 1
        return s[left + 1:right]

    longest = ''
    for i in range(len(s)):
        odd_palindrome = expand_around_center(i, i)
        even_palindrome = expand_around_center(i, i + 1)
        longest = max(longest, odd_palindrome, even_palindrome, key=len)

    return longest
