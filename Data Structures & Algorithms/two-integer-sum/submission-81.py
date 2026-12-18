class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # Solution
        death_note = {}

        for i, n in enumerate(nums):
            solution = target - n
            if solution in death_note:
                return [death_note[solution],i]
            death_note[n] = i