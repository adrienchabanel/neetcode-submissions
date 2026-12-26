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
            lenght_word = int(str(s[i:j]))
            res.append(s[start_word:start_word+lenght_word])
            i = start_word+lenght_word
        return res
            
            

                

