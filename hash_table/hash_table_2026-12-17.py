# Group Anagrams
# Difficulty: Medium
# Topic: Hash Table
# Time: O(NK log K), where N is the number of words and K is the average length of the words. | Space: O(NK), for storing the words in the hash table.
#
# Approach:
# Use a hash table to group words by their sorted character tuple. Each word can be transformed into a tuple of its sorted characters to serve as a unique key for anagrams.
#
# Solution:

from collections import defaultdict

def groupAnagrams(strs):
    anagram_dict = defaultdict(list)
    for s in strs:
        key = tuple(sorted(s))
        anagram_dict[key].append(s)
    return list(anagram_dict.values())
