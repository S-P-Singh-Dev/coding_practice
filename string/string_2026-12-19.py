# Group Anagrams
# Difficulty: Medium
# Topic: String
# Time: O(NK log K), where N is the number of words and K is the maximum length of a word (for sorting). | Space: O(NK), for storing the output result.
#
# Approach:
# To group anagrams together, we can use a hash map (dictionary) where the key is a sorted tuple of characters, and the value is a list of words that correspond to that sorted character sequence. For each word, sort its letters to form the key, and append it to the list in the dictionary. Finally, return the values of the dictionary.
#
# Solution:

from collections import defaultdict

def groupAnagrams(strs):
    anagrams = defaultdict(list)
    for word in strs:
        key = tuple(sorted(word))
        anagrams[key].append(word)
    return list(anagrams.values())
