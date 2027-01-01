# https://leetcode.com/problems/first-bad-version/description/?envType=daily-question&envId=2027-01-01

# The isBadVersion API is already defined for you.
def isBadVersion(version: int) -> bool:
    pass

class Solution:
    def firstBadVersion(self, n: int) -> int:
        def firstBadVersionUtil(lb, ub):
            if lb > ub:
                return float("+inf")
            
            mid = lb + (ub - lb) // 2
            if isBadVersion(mid):
                return min(mid, firstBadVersionUtil(lb, mid - 1))
            else:
                return firstBadVersionUtil(mid + 1, ub)

        return firstBadVersionUtil(1, n)