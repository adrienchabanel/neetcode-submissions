class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #Adrien - 26/12/2026

        count = {}
        for n in nums:
            count[n] = count.get(n,0) + 1
        
        res = []

        ordered = sorted(count, key=count.get, reverse=True)

        return ordered[:k]