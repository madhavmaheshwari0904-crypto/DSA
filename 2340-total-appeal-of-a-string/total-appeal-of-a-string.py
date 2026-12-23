class Solution(object):
    def appealSum(self, s):
        """
        :type s: str
        :rtype: int
        """
        fre=[0]*26
        ans=curr=0
        for i ,ch in enumerate(s):
            c=ord(ch)-97
            #print(c)
            curr+=i-fre[c]+1
            #print(curr)
            ans+=curr
            #print(ans)
            fre[c]=i+1
            #print(fre)
        return ans