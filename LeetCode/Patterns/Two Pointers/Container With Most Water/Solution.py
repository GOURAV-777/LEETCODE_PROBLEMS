class Solution:
    def maxArea(self, H: list[int]) -> int:
        max=0
        right=len(H)-1
        left=0
        while(left!=right):
            if(H[left]>=H[right]):
                amt=H[right]*(right-left)
                right=right-1
            else:
                amt=H[left]*(right-left)
                left=left+1
            if(amt>max):
                max=amt
        return max

        