class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        #Adrien with solution - 25/12/2026

        if len(s) != len(t): return False

        count = {}

        for c in "abcdefghijklmnopqrstuvwxyz":
            count[ord(c)] = 0

        for i in range(len(s)):
            count[ord(s[i])] += 1
            count[ord(t[i])] -= 1
        
        for ascii_c in count.values():
            if ascii_c != 0:
                return False
        return True
            
        