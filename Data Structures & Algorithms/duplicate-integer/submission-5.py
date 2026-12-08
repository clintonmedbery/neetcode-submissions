class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        return len({n for n in nums}) != len(nums)
