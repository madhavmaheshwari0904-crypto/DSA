from collections import Counter
class Solution(object):
    def isScramble(self, s1, s2):
        """
        :type s1: str
        :type s2: str
        :rtype: bool
        """
        def solve(x,y,dp):
            if x==y:
                return True
            elif len(x)!=len(y)  or Counter(x) != Counter(y):
                return False 
            key=(x,y)
            if key in dp:
                return dp[key]
            n=len(x)
            for k in range(1,n):
                if solve(x[:k],y[:k],dp) and solve(x[k:],y[k:],dp):
                    dp[(x,y)]=True
                    return dp[(x,y)]
                if solve(x[:k],y[n-k:],dp) and solve(x[k:],y[:n-k],dp):
                    dp[(x,y)]=True
                    return dp[(x,y)]
            dp[(x,y)]=False
            return False
        dp={}
        return solve(s1,s2,dp)
