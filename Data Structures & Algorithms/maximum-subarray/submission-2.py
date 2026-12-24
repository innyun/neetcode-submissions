class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        m = float('-inf')
        a, b = 0, 0
        cur = 0
        while b < len(nums):
            if nums[b] > cur and cur < 0:
                cur = nums[b]
            else:
                cur += nums[b]
            m = max(cur, m)
            b += 1
        return m