import math
class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        dp=[math.inf]*(amount+1)
        dp[0]=0
        for i in range(1,len(dp)):
            for c in range(len(coins)):
                ex_amt=i-coins[c]
                if ex_amt>=0:
                    counter=dp[ex_amt]+1
                    dp[i]=min(counter,dp[i])

        if dp[amount]==math.inf:
            return-1
        else:
            return dp[amount]
