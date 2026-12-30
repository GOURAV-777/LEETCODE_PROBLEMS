class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        ans = [1] * len(nums)
        p = s = 1
        for i in range(len(nums)):
            ans[i] *= p
            ans[~i] *= s
            p *= nums[i]
            s *= nums[~i]
        return ans