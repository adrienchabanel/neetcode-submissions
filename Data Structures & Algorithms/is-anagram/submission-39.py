class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        #Adrien - 25/12/2026
        if len(s) != len(t): return False

        count_s = {}
        count_t = {}

        for l_s, l_t in zip(s, t):
            count_s[l_s] = count_s.get(l_s, 0) + 1
            count_t[l_t] = count_t.get(l_t, 0) + 1
        
        return count_s == count_t