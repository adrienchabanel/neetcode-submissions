class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        #Adrien - 25/12/2026
        return sorted(s) == sorted(t)
        
