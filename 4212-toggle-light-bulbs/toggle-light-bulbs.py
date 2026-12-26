class Solution(object):
    def toggleLightBulbs(self, bulbs):
        """
        :type bulbs: List[int]
        :rtype: List[int]
        """
        ans=[]
        for i in bulbs:
            if i not in ans:
                ans.append(i)
            else:
                ans.remove(i)
        return sorted(ans)