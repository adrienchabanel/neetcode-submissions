class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ''
        for s in strs:
            res += str(len(s)) + '#' + s
        return res
   
    def decode(self, s: str) -> List[str]:
        res = []
        i = 0
        while i < len(s):
            j = i
            
            while s[j] != '#':
                j += 1
            
            start_word = j + 1
            end_word = start_word + int(s[i:j])

            word = s[start_word:end_word]
            res.append(word)

            i = end_word
        
        return res
