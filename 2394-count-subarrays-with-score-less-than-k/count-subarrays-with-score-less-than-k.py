class Solution(object):
    def countSubarrays(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        i=curr=maxi=0
        for j in range(len(nums)):
            curr+=nums[j]
            while curr*(j-i+1)>=k:
                curr-=nums[i]
                i+=1
            maxi+=j-i+1
        return maxi
