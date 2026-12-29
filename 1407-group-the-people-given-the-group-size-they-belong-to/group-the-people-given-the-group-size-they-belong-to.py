class Solution(object):
    def groupThePeople(self, groupSizes):
        """
        :type groupSizes: List[int]
        :rtype: List[List[int]]
        """
        ans=[]
        group={}
        for i,s in enumerate(groupSizes):
            if s not in group:
                group[s]=[]
            group[s].append(i)
            if len(group[s])==s:
                ans.append(group[s])
                group[s]=[]
        return ans