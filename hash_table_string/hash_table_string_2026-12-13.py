# Group Anagrams
# Difficulty: Medium
# Topic: Hash Table, String
# Time: O(n * k log k) where n is the number of strings and k is the maximum length of a string. | Space: O(n * k), for storing the output and the hashmap.
#
# Approach:
# Sort each string and use it as a key in a hash table to group anagrams together. Combine all groups into a list as the result.
#
# Solution:

from collections import defaultdict

def groupAnagrams(strs):
    anagrams = defaultdict(list)
    for s in strs:
        key = ''.join(sorted(s))
        anagrams[key].append(s)
    return list(anagrams.values())
