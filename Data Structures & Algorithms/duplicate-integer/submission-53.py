class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        #Adrien - 18/12/2026

        count = {}

        for n in nums:
            count[n] = count.get(n,0) + 1
            if count[n] > 1:
                return True
        return False