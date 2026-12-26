class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #Adrien with solution - 26/12/2026

        # Dictionnaire pour compter les frequences des éléments
        # keys = num , values = freq
        count = {}
        for num in nums:
            count[num] = count.get(num,0) + 1

        # Liste de chaque liste d'élément ayant la même fréquence. 
        # Chaque liste à son indice qui correspond à sa fréquence 
        freq = []
        for i in range(len(nums)+ 1):
            freq.append([])
        for num, cnt in count.items():
            freq[cnt].append(num)

        # Resultat : les k
        res = []
        for i in range(len(freq) - 1, 0, -1):
            for num in freq[i]:
                res.append(num)
                if len(res) == k:
                    return res

