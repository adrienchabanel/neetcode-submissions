class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        #Adrien - 23/12/2026

        count = {}

        for num in nums:
            count[num] = count.get(num,0) + 1
            if count[num] > 1:
                return True
        return False