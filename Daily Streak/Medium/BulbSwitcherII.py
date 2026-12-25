# https://leetcode.com/problems/bulb-switcher-ii/description/?envType=daily-question&envId=2026-12-25


class Solution:
    def flipLights(self, n, m):
        n = min(n, 3)
        if m == 0:
            return 1
        if m == 1:
            return [2, 3, 4][n - 1]
        if m == 2:
            return [2, 4, 7][n - 1]
        return [2, 4, 8][n - 1]


print(Solution().flipLights(n=1, m=1))
print(Solution().flipLights(n=2, m=1))
print(Solution().flipLights(n=3, m=1))
