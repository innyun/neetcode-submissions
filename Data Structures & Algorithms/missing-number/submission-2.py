class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        t = 0
        for i in range(0, len(nums)):
            t ^= i
            t ^= nums[i]
        t ^= len(nums)
        return t