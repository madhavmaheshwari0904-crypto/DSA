class Solution(object):
    def superEggDrop(self, k, n):
        """
        :type k: int
        :type n: int
        :rtype: int
        """
        def solve(egg,floors,dp):
            if egg==1:
                return floors
            if floors == 0:
                return 0
            if (egg,floors) in dp:
                return dp[(egg,floors)]
            low, high = 1, floors
            best = floors
            while low<=high:
                mid=(low+high)//2
                egg_break=solve(egg-1,mid-1,dp)
                dp[(egg-1,mid-1)]=egg_break
                not_break=solve(egg,floors-mid,dp)
                dp[(egg,floors-mid)]=not_break
                worst=1+max(egg_break,not_break)
                best=min(best,worst)
                if egg_break > not_break:
                    high=mid-1
                else:
                    low=mid+1
            return best
        dp={}
        return solve(k,n,dp)