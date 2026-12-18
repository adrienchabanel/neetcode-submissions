class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        num_of_char_in_s = {} # char : number
        num_of_char_in_t = {} # char : number
        for char in s:
            num_of_char_in_s[char] = num_of_char_in_s.get(char, 0) + 1
        for char in t:
            num_of_char_in_t[char] = num_of_char_in_t.get(char, 0) + 1
        if num_of_char_in_s == num_of_char_in_t:
            return True
        return False