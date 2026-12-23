class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # Adrien - 21/12/2026 (Two pass)

        indices = {}
        for i, n in enumerate(nums):
            indices[n] = i
        
        for i, n in enumerate(nums):
            diff = target - n
            if diff in indices and indices[diff] != i:
                return [i,indices[diff]]
        return False