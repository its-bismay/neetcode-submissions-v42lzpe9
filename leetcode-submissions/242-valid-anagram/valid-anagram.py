class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        smap = {}
        tmap = {}

        for i in range(len(s)):
            s_char = s[i]
            t_char = t[i]
            smap[s_char] = 1 + smap.get(s_char, 0)
            tmap[t_char] = 1 + tmap.get(t_char, 0)
        
        return True if smap == tmap else False