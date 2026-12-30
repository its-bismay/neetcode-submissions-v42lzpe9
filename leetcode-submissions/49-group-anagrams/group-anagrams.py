from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        hashmap = defaultdict(list)
        for wrd in strs:
            key = "".join(sorted(wrd))
            hashmap[key].append(wrd)
        
        return list(hashmap.values())