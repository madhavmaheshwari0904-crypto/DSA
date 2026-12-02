class Solution(object):
    def change(self, amount, coins):
        """
        :type amount: int
        :type coins: List[int]
        :rtype: int
        """
        """def solve(n,amount):
            if amount==0:
                return 1
            if n==0:
                return 0
            if dp[n][amount]!=-1:
                return dp[n][amount]
            not_take=solve(n-1,amount)
            take= 0
            if  coins[n-1]<=amount:
                take=solve(n,amount-coins[n-1])
                    #take=1+solve(n,amount-coins[n-1])
            dp[n][amount]=(not_take+take)
            return dp[n][amount]"""
        dp=[[-1]*(amount+1)for _ in range(len(coins)+1)]
        for i in range(len(coins)+1):
            for j in range(amount+1):
                if j==0:
                    dp[i][j]=1
                elif i==0:
                    dp[i][j]=0
        for i in range(1,len(coins)+1):
            for j in range(1,amount+1):
                if coins[i-1]<=j:
                    dp[i][j]=dp[i][j-coins[i-1]]+dp[i-1][j]
                else:
                    dp[i][j]=dp[i-1][j]
        return dp[len(coins)][amount] if dp[len(coins)][amount] != float('inf') else 0
        """
        ans=solve(len(coins),amount)
        return ans if ans!=float('inf') else 0"""