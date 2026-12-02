from math import lcm
class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        lcm_ab = lcm(a, b)
        lcm_ac = lcm(a, c)
        lcm_bc = lcm(b, c)
        lcm_abc = lcm(lcm_ab, c)
        def count_ugly(x: int) -> int:
            return (
                x // a
                + x // b
                + x // c
                - x // lcm_ab
                - x // lcm_ac
                - x // lcm_bc
                + x // lcm_abc
            )
        lo = 1
        hi = min(a, b, c) * n
        while lo < hi:
            mid = lo + (hi - lo) // 2
            if count_ugly(mid) >= n:
                hi = mid
            else:
                lo = mid + 1
        return lo