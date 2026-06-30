class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        n=len(nums)
        neg=[]
        pos=[]
        for i in nums:
            if i<0:
                neg.append(i)
            else:
                pos.append(i)
        
        if(len(pos)==0):
            res=[x*x for x in neg]
            res.reverse()
            return res
        if(len(neg)==0):
            res=[x*x for x in pos]
            return res
        
        neg=[x*x for x in neg][::-1]
        pos=[x*x for x in pos]
        res=[]

        m,o=len(neg),len(pos)
        j=i=0

        while(i<m and j<o):
            if neg[i]<pos[j]:
                res.append(neg[i])
                i+=1
            else:
                res.append(pos[j])
                j+=1
        while(i<m):
            res.append(neg[i])
            i+=1
        while(j<o):
            res.append(pos[j])
            j+=1        
        return res