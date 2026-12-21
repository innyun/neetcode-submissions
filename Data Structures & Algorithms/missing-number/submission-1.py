class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        t = 0
        for i in range(1, len(nums) + 1):
            t ^= i
        for n in nums:
            t ^= n
        return t