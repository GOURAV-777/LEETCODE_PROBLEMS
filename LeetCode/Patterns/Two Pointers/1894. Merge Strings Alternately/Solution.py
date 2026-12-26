class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        n1=len(word1)
        n2=len(word2)
        p1=0
        p2=0
        ans=""
        while(n1 or n2):
            if n1:
               ans=ans+ word1[p1]
               p1=p1+1
               n1=n1-1
            if n2:
               ans=ans+ word2[p2]
               p2=p2+1
               n2=n2-1
        return ans

