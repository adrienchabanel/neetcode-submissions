class Solution:
    def isPalindrome(self, s: str) -> bool:
        #Adrien - 21/12/2026

        t = ''

        for char in s:
            if char.isalnum():
                t = t + char.lower()
        return t[::-1] == t