class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        count_nums={}
        for n in nums:
            count_nums[n] = 1 + count_nums.get(n, 0)
            if count_nums[n] > 1:
                return True
        return False
            