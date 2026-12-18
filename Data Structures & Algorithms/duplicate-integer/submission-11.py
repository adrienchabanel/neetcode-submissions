class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        if len(nums) < 2:
            return False
        if len(set(nums)) == len(nums):
            return False
        return True