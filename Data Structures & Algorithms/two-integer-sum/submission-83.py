class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # Adrien - 16/12/2026

        for i in range(len(nums)):
            solution = target - nums[i]
            for j in range(i+1,len(nums)):
                if nums[j] == solution:
                    return [i, j]
            
            