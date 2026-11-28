class Solution(object):
    def nearestPalindromic(self, n):
        """
        :type n: str
        :rtype: str
        """
        
        num = int(n)
        def convert(x):
            s = list(str(x))
            l, r = 0, len(s) - 1
            while l < r:
                s[r] = s[l]
                l += 1
                r -= 1
            return int("".join(s))
        low_pal = 0
        left, right = 0, num - 1
        while left <= right:
            mid = (left + right) // 2
            pal = convert(mid)
            if pal < num:
                low_pal = pal
                left = mid + 1
            else:
                right = mid - 1
        high_pal=10**18+1
        left, right = num + 1, 10**18 + 1
        while left<=right:
            mid=(left + right)//2
            pal=convert(mid)
            if pal>num:
                high_pal = pal
                right = mid - 1
            else:
                left = mid + 1
        if num-low_pal<=high_pal-num:
            return str(low_pal)
        return str(high_pal)