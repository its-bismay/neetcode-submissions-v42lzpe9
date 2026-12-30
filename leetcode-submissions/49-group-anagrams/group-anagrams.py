from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        hashmap = defaultdict(list)
        for wrd in strs:
            count = [0] * 26
            for ch in wrd:
                count[ord(ch) - ord("a")] += 1
            
            key = tuple(count)
            hashmap[key].append(wrd)
        
        return list(hashmap.values())