class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        #Adrien trying dict as key in dict - 25/12/2026

        res = defaultdict(list)

        for s in strs:
            count = {}
            for letter in s:
                count[letter] = count.get(letter, 0) + 1
            
            key = tuple(sorted(count.items()))
            res[key].append(s)
        
        return list(res.values())