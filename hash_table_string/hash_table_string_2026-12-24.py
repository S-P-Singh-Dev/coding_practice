# Group Anagrams
# Difficulty: Medium
# Topic: Hash Table, String
# Time: O(N * K log K), where N is the number of strings and K is the maximum length of a string. | Space: O(NK), for the storage of the hash map.
#
# Approach:
# Sort each string and use it as a key in a hash map. Append original strings to the corresponding key. Finally, return the list of values from the hash map.
#
# Solution:

def groupAnagrams(strs):
    from collections import defaultdict
    anagrams = defaultdict(list)
    for s in strs:
        key = ''.join(sorted(s))
        anagrams[key].append(s)
    return list(anagrams.values())
