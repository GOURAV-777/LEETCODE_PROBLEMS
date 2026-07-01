class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        res=[]
        n=len(nums)
        i=0
        for i in range(0,n-2):
            sum=-1*nums[i]
            left=i+1
            right=n-1
            # Skip duplicate
            if i>0 and nums[i]==nums[i-1]:
                continue
            # Early exit: smallest possible sum already > 0
            if nums[i] > 0:
                break
            while(left<right):
                if nums[left]+nums[right]==sum:
                    res.append([nums[i],nums[left],nums[right]])
                    left+=1
                    right-=1
                    # Skip duplicate
                    while(left<n and nums[left]==nums[left-1]):
                        left+=1
                    while(right>=0 and nums[right]==nums[right+1]):
                        right-=1
                elif (nums[left]+nums[right]<sum):
                    left+=1
                else:
                    right-=1
                
        return res
                


        