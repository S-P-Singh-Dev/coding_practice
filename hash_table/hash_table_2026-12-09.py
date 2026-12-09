# Valid Anagram
# Difficulty: Easy
# Topic: Hash Table
# Time: O(n) | Space: O(1)
#
# Approach:
# Count the frequency of each character in both strings and compare the counts.
#
# Solution:

def isAnagram(s: str, t: str) -> bool:
    if len(s) != len(t):
        return False
    count = [0] * 26
    for char in s:
        count[ord(char) - ord('a')] += 1
    for char in t:
        count[ord(char) - ord('a')] -= 1
        if count[ord(char) - ord('a')] < 0:
            return False
    return True
