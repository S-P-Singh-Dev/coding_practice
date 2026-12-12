# Group Anagrams
# Difficulty: Medium
# Topic: Hash Table, String
# Time: O(n * k log k), where n is the number of words and k is the maximum length of a word. | Space: O(n * k), space for the hash table.
#
# Approach:
# Use a hash table to group words by their sorted character sequences. For each word, sort its characters to form a key, and append the word to the corresponding list in the hash table. Finally, return the values from the table as the result.
#
# Solution:

from collections import defaultdict

def groupAnagrams(strs):
    anagrams = defaultdict(list)
    for word in strs:
        key = ''.join(sorted(word))
        anagrams[key].append(word)
    return list(anagrams.values())
