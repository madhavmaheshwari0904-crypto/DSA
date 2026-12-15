class Solution(object):
    def simulateArray(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: List[int]
        """
        n = len(nums)
        if n == 0 or k <= 0:
            return nums
        while k>0:
            prev = nums
            ans=[]
            for i in range(n):
                val=prev[i]
                if i>0 and prev[i]>prev[i-1]:
                    val+=1
                if i<n-1 and prev[i]<=prev[i+1]:
                    val-=1
                ans.append(val)
            nums=ans
            k-=1
        return nums