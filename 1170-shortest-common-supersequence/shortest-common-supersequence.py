class Solution(object):
    def shortestCommonSupersequence(self, str1, str2):
        """
        :type str1: str
        :type str2: str
        :rtype: str
        """
        def solve(n1,n2,dp,str1,str2):
            if n1==0 or n2==0:
                return 0
            if dp[n1][n2]!=-1:
                return dp[n1][n2]
            if str1[n1-1]==str2[n2-1]:
                dp[n1][n2]=1+solve(n1-1,n2-1,dp,str1,str2)
                return dp[n1][n2]
            else:
                dp[n1][n2]=max(solve(n1-1,n2,dp,str1,str2),solve(n1,n2-1,dp,str1,str2))
                return dp[n1][n2]
        dp=[[-1]*(len(str2)+1)for _ in range(len(str1)+1)]
        solve(len(str1),len(str2),dp,str1,str2)
        #print(dp)
        i=len(str1)
        j=len(str2)
        ans=""
        while i>0 and j>0:
            if str1[i-1]==str2[j-1]:
                ans+=str1[i-1]
                i-=1
                j-=1
            elif dp[i-1][j]>dp[i][j-1]:
                ans+=str1[i-1]
                i-=1
            else:
                ans+=str2[j-1]
                j-=1
        while i>0:
            ans+=str1[i-1]
            i-=1
        while j>0:
            ans+=str2[j-1]
            j-=1
        return ans[::-1]