class Solution:
    def generate(self, numRows: int) -> list[list[int]]:
        if numRows == 0:
            return []
        if numRows == 1:
            return [[1]]
        ans=[[1]]
        for i in range(1,numRows):
            pr=ans[i-1]
            cr=[1]
            for j in range(1,i):
                cr.append(pr[j-1]+pr[j])
            cr.append(1)
            ans.append(cr)
        return ans


        