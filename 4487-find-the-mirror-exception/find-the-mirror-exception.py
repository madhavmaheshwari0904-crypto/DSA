class Solution(object):
    def findMirrorException(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        p=[]
        for i in nums:
            s=str(i)
            m=s[::-1]
            if int(m) in nums:
                continue
            else:
                p.append(i)
        if len(p)>0:
            return p[0]
        else:
            return -1