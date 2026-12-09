class Solution(object):
    def matchReplacement(self, s, sub, mappings):
        """
        :type s: str
        :type sub: str
        :type mappings: List[List[str]]
        :rtype: bool
        """
        n = len(s)
        m = len(sub)
        mp = [[False] * 128 for _ in range(128)]
        for oldChar, newChar in mappings:
            mp[ord(newChar)][ord(oldChar)] = True
        for i in range(n - m + 1):
            match = True
            for j in range(m):
                a = ord(s[i + j])
                b = ord(sub[j])
                if a != b and not mp[a][b]:
                    match = False
                    break
            if match:
                return True
        return False