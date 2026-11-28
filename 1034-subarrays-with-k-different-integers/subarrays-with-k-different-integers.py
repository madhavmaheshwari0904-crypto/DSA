class Solution(object):
    def subarraysWithKDistinct(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        def solve(nums,k):
            maps={}
            l=0
            ans=0
            for r in range(len(nums)):
                maps[nums[r]]=maps.get(nums[r],0)+1
                while len(maps)>k:
                    maps[nums[l]]-=1
                    if maps[nums[l]]==0:
                        del maps[nums[l]]
                    l+=1
                ans+=r-l+1
            return ans
        return solve(nums,k)-solve(nums,k-1)