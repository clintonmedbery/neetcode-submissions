class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        print(len({n for n in nums}))
        return len({n for n in nums}) != len(nums)
