class Solution(object):
    def canMakeSubsequence(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        i = j = 0
        n = len(s)
        for c in t:
            j = max(j + (j < n and c == s[j]), i + 1)
            i += (i < n and c == s[i])
        return j >= n